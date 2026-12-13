"""L3 request-signature equivalence classes.

A test case's request signature keeps everything that can change what the request means:
the declared intent (dimensions, legs, links, test type, polarity, negative class and target, merchant
context) and, per step, the message type, segment order and every field. Literal values are kept as
they are. Only identifiers (Sequence Number), stand-ins and runtime-linked values are replaced by a
format descriptor (kind, charset, length, Luhn, EMV TLV tag structure) plus their relation to the
same field in earlier steps (equal / different). Test cases with identical signatures are provably
the same request apart from identifiers and stand-in values, so one AI review covers every member.
"""

import hashlib
import json
import random
import re

from .jsonio import emv_tags

IDENTIFIER_FIELDS = {"SequenceNumber"}
ABSTRACT_KINDS = {"stand_in", "runtime_link", "carried"}


def charclass(s: str) -> str:
    if s == "":
        return "EMPTY"
    if s.strip() == "":
        return "SPACES"
    if s.isdigit():
        return "N"
    if re.fullmatch(r"[0-9A-F]+", s):
        return "HEX"
    if s.isalnum():
        return "AN"
    return "X"


def luhn_ok(digits: str) -> bool:
    total = 0
    for i, ch in enumerate(reversed(digits)):
        d = int(ch)
        if i % 2:
            d = d * 2 - 9 if d > 4 else d * 2
        total += d
    return total % 10 == 0


def descriptor(kind: str, value, field: str) -> str:
    if value is None:
        return f"<{kind}:null>"
    s = str(value)
    cls = charclass(s)
    extra = ""
    if cls == "N" and len(s) >= 12 and field in ("AccountNumber",):
        extra = ":luhn-ok" if luhn_ok(s) else ":luhn-fail"
    if field == "EMVChipData" and cls in ("N", "HEX"):
        try:
            extra = ":tlv=" + ",".join(f"{t}/{len(v) // 2}" for t, v in emv_tags(s).items())
        except (ValueError, TypeError):
            extra = ":tlv-invalid"
    return f"<{kind}:{cls}{len(s) if cls not in ('EMPTY',) else ''}{extra}>"


def _flatten_step(step):
    """[(path, field_name, concrete_value, kind)] for one step's TD message, in file order."""
    td = step.td
    out = []
    if td is None or td.error:
        return out
    for key, value in td.header().items():
        out.append((("H", key), key, value, "literal"))
    for seg_key, seg in td.segments():
        for f, v in seg.items():
            if isinstance(v, list):
                for i, item in enumerate(v):
                    for sf, sv in (item or {}).items():
                        out.append(((seg_key, f, i, sf), sf, sv, step.value_kind(seg_key, f, i, sf)))
            elif isinstance(v, dict):
                for sf, sv in v.items():
                    out.append(((seg_key, f, sf), sf, sv, step.value_kind(seg_key, f, None, sf)))
            else:
                out.append(((seg_key, f), f, v, step.value_kind(seg_key, f)))
    return out


def _abstracted(field, kind):
    return field in IDENTIFIER_FIELDS or kind in ABSTRACT_KINDS


def signature(tc) -> dict:
    raw = tc.raw
    legs = []
    for leg in raw.get("tx_legs") or []:
        legs.append({
            "step": leg.get("step"), "role": leg.get("role"), "code": leg.get("code"),
            "entry_code": leg.get("entry_code"), "message": leg.get("message"), "follow_on": leg.get("follow_on"),
            "requires_prior_outcome": leg.get("requires_prior_outcome"), "amount": leg.get("amount"),
            "links": sorted([ld.get("type"), ld.get("element_name"), ld.get("from_step"), ld.get("relation")]
                            for ld in leg.get("link_defs") or []),
        })
    merchant = raw.get("merchant") or {}
    intent = {
        "dimensions": {k: (raw.get("dimensions") or {}).get(k) for k in
                       ("platform", "spec", "network", "program", "txn_category", "entry_mode")},
        "test_type": raw.get("test_type"), "polarity": raw.get("polarity"),
        "negative_class": raw.get("negative_class"), "violated_element_name": raw.get("violated_element_name"),
        "acceptance_context": raw.get("acceptance_context"),
        "merchant": {"terminal_type": merchant.get("terminal_type"), "mcc": merchant.get("mcc"),
                     "capabilities": merchant.get("capabilities")},
        "legs": legs,
    }
    steps = []
    history = []
    for step in tc.steps:
        flat = _flatten_step(step)
        fields = []
        for path, field, value, kind in flat:
            if _abstracted(field, kind):
                rel = ""
                for k, prev in enumerate(history, 1):
                    if path in prev:
                        rel = f"={'s'}{k}" if prev[path] == value else f"!=s{k}"
                        break
                fields.append(["/".join(map(str, path)), descriptor("id" if field in IDENTIFIER_FIELDS else kind,
                                                                   value, field) + rel])
            else:
                fields.append(["/".join(map(str, path)), value, kind])
        history.append({p: v for p, _, v, _ in flat})
        td = step.td
        steps.append({
            "step": step.index, "role": step.role, "td_message": td.message_name if td and not td.error else None,
            "td_error": (td.error if td else "no test data file"),
            "negative_targets": sorted("/".join(t) for t in step.negative_target_elements()),
            "negative_target_segments": sorted(step.negative_target_segments()),
            "fields": fields,
        })
    return {"intent": intent, "steps": steps}


def signature_id(sig: dict) -> str:
    canon = json.dumps(sig, sort_keys=True, ensure_ascii=False, separators=(",", ":"))
    return "C-" + hashlib.sha1(canon.encode("utf-8")).hexdigest()[:10]


class ClassBuilder:
    """Collects signatures while the engine streams test cases (use .hook as an engine tc_hook)."""

    def __init__(self, br: str):
        self.br = br
        self.classes = {}
        self.member_class = {}
        self.concrete = {}

    def hook(self, tc, summary):
        sig = signature(tc)
        cid = signature_id(sig)
        entry = self.classes.setdefault(cid, {"class_id": cid, "br": self.br, "signature": sig, "members": []})
        entry["members"].append(tc.id)
        self.member_class[tc.id] = cid
        summary["class_id"] = cid
        self.concrete[tc.id] = [{"/".join(map(str, p)): (v, k) for p, _, v, k in _flatten_step(s)} for s in tc.steps]

    def prove(self) -> dict:
        """For each class, list the field paths whose values differ among members and assert each one is an
        identifier, stand-in, runtime-linked or carried value. Returns {class_id: proof}."""
        proofs = {}
        for cid, entry in self.classes.items():
            members = entry["members"]
            varying, violations = set(), []
            base = self.concrete[members[0]]
            for other in members[1:]:
                for si, (a, b) in enumerate(zip(base, self.concrete[other])):
                    for path in set(a) | set(b):
                        va, vb = a.get(path), b.get(path)
                        if (va and va[0]) != (vb and vb[0]):
                            field = path.split("/")[-1]
                            kinds = {x[1] for x in (va, vb) if x}
                            varying.add(f"step{si + 1}:{path}")
                            if not (field in IDENTIFIER_FIELDS or kinds <= ABSTRACT_KINDS):
                                violations.append(f"{other} step{si + 1}:{path}")
            proofs[cid] = {"members": len(members), "identical_apart_from": sorted(varying),
                           "violations": violations, "proven": not violations}
        return proofs

    def pick_reviewed(self, seed: int = 20261213) -> dict:
        """Representative = first member in file order; second member = seeded random pick when the class has >1."""
        rng = random.Random(seed)
        picks = {}
        for cid in sorted(self.classes):
            members = self.classes[cid]["members"]
            second = rng.choice(members[1:]) if len(members) > 1 else None
            picks[cid] = {"representative": members[0], "second_member": second}
        return picks
