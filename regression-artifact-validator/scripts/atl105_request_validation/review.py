"""AI review packs (L2 clusters, L3 class families) and code-verified import of AI verdicts.

AI reviewers only CONFIRM/REJECT clusters or raise CANDIDATE defects. Nothing an AI writes reaches a
report unless code re-verifies it: quotes are re-checked on the cited 2026-5 page and every value an
AI cites is re-read from the file at its JSON pointer.
"""

import collections
import json
import re
from pathlib import Path

from . import rulebook, spec_text
from .jsonio import load_json, resolve_pointer
from .model import Step, TestCase
from .paths import RULEBOOK_DIR
from .pipeline import read_json, read_jsonl, write_json, write_jsonl

L2_BATCH = 12
L3_BATCH_CLASSES = 60


def _td_json(delivery_root: Path, rel: str):
    if not rel or not rel.startswith("test_data/"):
        return None
    value, _, error = load_json(delivery_root.joinpath(*rel.split("/")))
    return value if error is None else {"_error": error}


def _tc_lines(delivery_root: Path, wanted: set) -> dict:
    out = {}
    path = delivery_root / "test_cases" / "test_cases.jsonl"
    with open(path, encoding="utf-8-sig") as stream:
        for line in stream:
            if not wanted - set(out):
                break
            if any(f'"{t}"' in line for t in wanted - set(out)):
                tc = json.loads(line)
                if tc.get("id") in wanted:
                    out[tc["id"]] = tc
    return out


def _tc_element_context(tc: dict, f: dict):
    """The test case request element behind a finding (method, flags, value basis) for the reviewer."""
    if not tc or not f.get("segment") or not f.get("element"):
        return None
    step = f.get("step") or 1
    raw_step = tc["steps"][step - 1] if tc.get("steps") and step <= len(tc["steps"]) else None
    holder = TestCase(tc, 0)
    st = Step(holder, step, {}, (raw_step or tc).get("request") or {}, raw_step, None, "")
    name, entry = st.element(f["segment"], f["element"], f.get("item_index"), f.get("sub_field"))
    if entry is None and f.get("sub_field"):
        name, entry = st.element(f["segment"], f["element"], f.get("item_index"))
    if entry is None:
        return None
    keep = {k: entry.get(k) for k in ("value", "method", "source_page", "flags", "value_basis", "provisional_value",
                                      "awaiting_reason") if k in entry}
    return {"element_name": name, **keep}


def build_l2_packs(br_dir: Path, delivery_root: Path) -> list:
    data = br_dir / "data"
    findings = {f["instance_id"]: f for f in read_jsonl(data / "findings.jsonl")}
    clusters = read_json(data / "clusters.json", {})
    summaries = {s["tc_id"]: s for s in read_jsonl(data / "tc_summaries.jsonl")}
    rules = {r["rule_id"]: r for r in rulebook.load_rules()}
    verification = read_json(data / "rule_verification.json", {})
    wanted = {findings[i]["tc_id"] for c in clusters.values() for i in c["example_instance_ids"] if findings[i].get("tc_id")}
    tcs = _tc_lines(delivery_root, wanted)
    by_rule = collections.defaultdict(list)
    for c in clusters.values():
        by_rule[c["rule_id"]].append(c)
    batches, current = [], []
    for rid in sorted(by_rule):
        if current and len(current) + len(by_rule[rid]) > L2_BATCH:
            batches.append(current)
            current = []
        current.extend(sorted(by_rule[rid], key=lambda c: -c["instances"]))
    if current:
        batches.append(current)
    out_dir = br_dir / "ai-review" / "l2-packs"
    out_dir.mkdir(parents=True, exist_ok=True)
    paths = []
    for n, batch in enumerate(batches, 1):
        items = []
        for c in batch:
            rule = rules[c["rule_id"]]
            examples = []
            for iid in c["example_instance_ids"]:
                f = findings[iid]
                s = summaries.get(f.get("tc_id")) or {}
                tc = tcs.get(f.get("tc_id"))
                leg = next((l for l in (tc or {}).get("tx_legs") or [] if l.get("step") == f.get("step")), None)
                examples.append({
                    "instance_id": iid, "tc_id": f.get("tc_id"), "tc_display_id": f.get("tc_display_id"),
                    "tc_name": s.get("name"), "polarity": s.get("polarity"), "test_type": s.get("test_type"),
                    "negative_class": s.get("negative_class"), "step": f.get("step"), "role": f.get("role"),
                    "leg": {k: (leg or {}).get(k) for k in ("role", "code", "entry_code", "message", "follow_on",
                                                             "requires_prior_outcome")} if leg else None,
                    "file": f.get("file"), "json_pointer": f.get("json_pointer"), "actual": f.get("actual"),
                    "expected": f.get("expected"), "value_kind": f.get("value_kind"), "note": f.get("note"),
                    "tc_element": _tc_element_context(tc, f),
                    "test_data": _td_json(delivery_root, f.get("file")),
                })
            items.append({
                "cluster_id": c["cluster_id"], "rule_id": c["rule_id"], "pattern": c["pattern"],
                "segment": c["segment"], "element": c["element"], "role_family": c["role_family"],
                "instances": c["instances"], "tcs": c["tcs"],
                "rule": {"headline": rule["texts"]["headline"], "rule": rule["texts"]["rule"],
                         "why": rule["texts"]["why"], "category": rule["category"], "severity": rule["severity"],
                         "check": rule.get("check"), "applies_to": rule.get("applies_to"),
                         "quotes": [dict(q, verified=v.get("found"), match_mode=v.get("match_mode"))
                                    for q, v in zip(rule.get("quotes", []), verification.get(c["rule_id"], []))]},
                "examples": examples,
            })
        path = out_dir / f"l2-batch-{n:02d}.json"
        write_json(path, {"br": br_dir.name, "batch": n, "clusters": items})
        paths.append(path)
    return paths


def build_l3_digests(br_dir: Path) -> list:
    data = br_dir / "data"
    classes = read_json(data / "classes.json", {})
    summaries = {s["tc_id"]: s for s in read_jsonl(data / "tc_summaries.jsonl")}
    findings = read_jsonl(data / "findings.jsonl")
    l1_by_tc = collections.defaultdict(list)
    for f in findings:
        if f.get("tc_id"):
            l1_by_tc[f["tc_id"]].append(f"{f['rule_id']}@step{f.get('step')}:{f.get('json_pointer')}")
    families = collections.defaultdict(list)
    for c in classes.values():
        families[c["family_id"]].append(c)
    out_dir = br_dir / "ai-review" / "l3-digests"
    out_dir.mkdir(parents=True, exist_ok=True)
    batches, current, size = [], [], 0
    for fam in sorted(families, key=lambda f: (-len(families[f]), f)):
        members = families[fam]
        if current and size + len(members) > L3_BATCH_CLASSES:
            batches.append(current)
            current, size = [], 0
        current.append(fam)
        size += len(members)
    if current:
        batches.append(current)
    paths = []
    for n, fams in enumerate(batches, 1):
        lines = [f"# L3 class-review digest batch {n:02d} - BR {br_dir.name}",
                 "Request side only. Literal values are shown as sent; `<kind:...>` = format descriptor of an identifier, "
                 "stand-in or runtime-linked value (members of a class differ ONLY in those). `=s1` / `!=s1` = equal / not "
                 "equal to the same field in step 1. Each family lists one BASE class in full and, for every other class, "
                 "only the fields that differ from the base.", ""]
        for fam in fams:
            cls = sorted(families[fam], key=lambda c: (-len(c["members"]), c["class_id"]))
            base = cls[0]
            lines.append(f"## Family {fam} - {len(cls)} classes, {sum(len(c['members']) for c in cls)} test cases")
            lines.extend(_class_block(base, summaries, l1_by_tc, full=True))
            base_fields = _field_map(base)
            for c in cls[1:]:
                lines.extend(_class_block(c, summaries, l1_by_tc, full=False, base_fields=base_fields, base=base))
            lines.append("")
        path = out_dir / f"l3-batch-{n:02d}.md"
        path.write_text("\n".join(lines) + "\n", encoding="utf-8")
        paths.append(path)
    return paths


def _field_map(cls):
    out = {}
    for st in cls["signature"]["steps"]:
        for fld in st["fields"]:
            out[f"s{st['step']}:{fld[0]}"] = fld[1]
    return out


def _intent_line(sig):
    it = sig["intent"]
    dims = it.get("dimensions") or {}
    legs = "; ".join(
        f"{l.get('step')} {l.get('role')} code={l.get('code')} entry={l.get('entry_code')} msg={l.get('message')}"
        + (f" follow_on prior={l.get('requires_prior_outcome')}" if l.get("follow_on") else "")
        + (f" links={['/'.join(str(x) for x in k if x is not None) for k in l.get('links') or []]}" if l.get("links") else "")
        for l in it.get("legs") or [])
    return (f"intent: {dims.get('txn_category')} / {dims.get('entry_mode')} | test_type={it.get('test_type')} "
            f"polarity={it.get('polarity')} negative_class={it.get('negative_class')} "
            f"violated={it.get('violated_element_name')} | legs: {legs}")


def _class_block(c, summaries, l1_by_tc, full, base_fields=None, base=None):
    rep = summaries.get(c["representative"]) or {}
    members = c["members"]
    head = (f"### Class {c['class_id']} ({len(members)} TC: {', '.join(members[:12])}{' ...' if len(members) > 12 else ''})"
            f" - rep {rep.get('display_id')}: {rep.get('name')}")
    out = [head, "- " + _intent_line(c["signature"])]
    l1 = sorted({x for m in members for x in l1_by_tc.get(m, [])})
    if full:
        for st in c["signature"]["steps"]:
            tgt = st.get("negative_targets") or st.get("negative_target_segments")
            out.append(f"- step {st['step']} {st.get('role')} -> {st.get('td_message')}"
                       + (f" TD_ERROR={st.get('td_error')}" if st.get("td_message") is None else "")
                       + (f" NEGATIVE_TARGET={tgt}" if tgt else ""))
            out.append("  " + " | ".join(f"{fld[0].replace(' Data Segment', '')}={fld[1]!r}" for fld in st["fields"]))
    else:
        mine = _field_map(c)
        diffs = [f"{k}={mine.get(k)!r}" for k in sorted(set(mine) | set(base_fields)) if mine.get(k) != base_fields.get(k)]
        if c["signature"]["intent"] != base["signature"]["intent"]:
            diffs.insert(0, "(intent differs, see above)")
        out.append("- differs from base: " + ("; ".join(diffs) if diffs else "(identical request fields)"))
        for st in c["signature"]["steps"]:
            tgt = st.get("negative_targets") or st.get("negative_target_segments")
            if tgt:
                out.append(f"- step {st['step']} NEGATIVE_TARGET={tgt}")
    out.append(f"- L1 findings already recorded ({len(l1)}): " + (", ".join(l1[:15]) + (" ..." if len(l1) > 15 else "")
                                                                   if l1 else "none"))
    return out


# --- verdict import ---------------------------------------------------------------------------------------
# --- persistent review decisions (the framework's memory of AI-reviewed failure patterns) --------------------
DECISIONS_FILE = RULEBOOK_DIR / "review_decisions.json"


def load_decisions() -> list:
    if not DECISIONS_FILE.is_file():
        return []
    return json.loads(DECISIONS_FILE.read_text(encoding="utf-8-sig")).get("decisions", [])


def _program(delivery_root: Path) -> str:
    doc, _, _ = load_json(Path(delivery_root) / "requirements_scenarios" / "business_requirements.json")
    sel = (((doc or {}).get("business_requirements") or [{}])[0].get("selection")) or ((doc or {}).get("meta") or {}).get("selection") or {}
    return ",".join(sel.get("program") or [])


def match_decision(cluster: dict, program: str, decisions: list = None):
    """Most specific decision for a cluster: same rule, pattern regex full-match, program listed (or '*').
    A decision listing programs beats a '*' decision; a longer pattern beats a shorter one."""
    best, best_key = None, None
    for d in decisions if decisions is not None else load_decisions():
        if d.get("rule_id") != cluster.get("rule_id"):
            continue
        if not re.fullmatch(d.get("pattern", ".*"), cluster.get("pattern") or ""):
            continue
        progs = d.get("programs") or ["*"]
        if "*" not in progs and program not in progs:
            continue
        if d.get("role_family") and d["role_family"] != cluster.get("role_family"):
            continue
        key = (0 if "*" in progs else 1, len(d.get("pattern", "")), 1 if d.get("role_family") else 0)
        if best_key is None or key > best_key:
            best, best_key = d, key
    return best


def _verify_quote(q):
    if not q or not q.get("text") or not q.get("pdf_page"):
        return False
    try:
        return spec_text.load().verify(q["text"], int(q["pdf_page"]))["found"]
    except (ValueError, TypeError):
        return False


def _same_value(claimed, value) -> bool:
    """A reviewer's re-read value equals the file value (strings exactly; objects/lists after JSON parsing)."""
    if isinstance(value, str):
        return str(claimed) == value
    if isinstance(claimed, str):
        try:
            return json.loads(claimed) == value
        except ValueError:
            return False
    return claimed == value


def _reread(delivery_root: Path, rel: str, ptr: str):
    if not rel or not ptr or not rel.startswith("test_data/"):
        return None, False
    value, _, error = load_json(delivery_root.joinpath(*rel.split("/")))
    if error:
        return None, False
    try:
        return resolve_pointer(value, ptr), True
    except (KeyError, IndexError, ValueError, TypeError):
        return None, False


def apply_reviews(br_dir: Path, delivery_root: Path) -> dict:
    data = br_dir / "data"
    clusters = read_json(data / "clusters.json", {})
    classes = read_json(data / "classes.json", {})
    findings = read_jsonl(data / "findings.jsonl")
    by_id = {f["instance_id"]: f for f in findings}
    report = {"l2_files": 0, "l2_verdicts": 0, "l2_unknown": [], "l2_rejected": [], "l2_value_mismatch": [],
              "l3_files": 0, "l3_verdicts": 0, "l3_unknown": [], "l3_candidates": 0, "l3_candidates_verified": 0,
              "registry_applied": 0, "pending": 0}
    program = _program(delivery_root)
    for c in clusters.values():
        for key in ("l2_verdict", "l2_reason", "l2_reviewer", "l2_quote_verified", "l2_file", "l2_examples_reread_ok"):
            c.pop(key, None)
        decision = match_decision(c, program)
        if decision:
            c.update(l2_verdict=decision["verdict"], l2_reason=decision.get("reason"),
                     l2_reviewer=decision.get("reviewed_by"), l2_file="review_decisions.json")
            report["registry_applied"] += 1
            if decision["verdict"] == "REJECTED":
                report["l2_rejected"].append(c["cluster_id"])
    for path in sorted((br_dir / "ai-review" / "l2-verdicts").glob("*.json")):
        report["l2_files"] += 1
        doc = json.loads(path.read_text(encoding="utf-8-sig"))
        for v in doc.get("verdicts", []):
            c = clusters.get(v.get("cluster_id"))
            if c is None or v.get("verdict") not in ("CONFIRMED", "REJECTED"):
                report["l2_unknown"].append(v.get("cluster_id"))
                continue
            checked_ok = True
            for ex in v.get("examples_checked", []):
                f = by_id.get(ex.get("instance_id"))
                if f is None:
                    checked_ok = False
                    continue
                if f.get("entity_kind") == "td":
                    value, ok = _reread(delivery_root, f.get("file"), f.get("json_pointer"))
                    if not ok or (ex.get("value_reread") is not None and not _same_value(ex.get("value_reread"), value)):
                        checked_ok = False
                        report["l2_value_mismatch"].append(ex.get("instance_id"))
            c.update(l2_verdict=v["verdict"], l2_reason=v.get("reason"), l2_reviewer=doc.get("reviewer"),
                     l2_quote_verified=_verify_quote(v.get("quote")) if v.get("quote") else None,
                     l2_examples_reread_ok=checked_ok, l2_file=path.name)
            report["l2_verdicts"] += 1
            if v["verdict"] == "REJECTED":
                report["l2_rejected"].append(c["cluster_id"])
    rejected_ids = {cid for cid, c in clusters.items() if c.get("l2_verdict") == "REJECTED"}
    report["pending"] = sum(1 for c in clusters.values() if not c.get("l2_verdict"))
    kept = [f for f in findings if f["cluster_id"] not in rejected_ids]
    rejected = [f for f in findings if f["cluster_id"] in rejected_ids]
    candidates = []
    for path in sorted((br_dir / "ai-review" / "l3-verdicts").glob("*.json")):
        report["l3_files"] += 1
        doc = json.loads(path.read_text(encoding="utf-8-sig"))
        for v in doc.get("verdicts", []):
            c = classes.get(v.get("class_id"))
            if c is None or v.get("verdict") not in ("NO_FURTHER_DEFECT", "CANDIDATES_RAISED"):
                report["l3_unknown"].append(v.get("class_id"))
                continue
            c.update(l3_verdict=v["verdict"], l3_reviewer=doc.get("reviewer"), l3_file=path.name)
            report["l3_verdicts"] += 1
            for cand in v.get("candidates", []) or []:
                value, ok = _reread(delivery_root, cand.get("file"), cand.get("json_pointer"))
                cand = dict(cand, class_id=c["class_id"], reviewer=doc.get("reviewer"),
                            value_in_file=value if ok else None, pointer_resolves=ok,
                            actual_matches=ok and _same_value(cand.get("actual"), value),
                            quote_verified=_verify_quote(cand.get("quote")))
                candidates.append(cand)
                report["l3_candidates"] += 1
                report["l3_candidates_verified"] += int(bool(cand["quote_verified"] and (cand["actual_matches"] or
                                                                                         not cand.get("file", "").startswith("test_data/"))))
    for path in sorted((br_dir / "ai-review" / "l4-findings").glob("*.json")):
        doc = json.loads(path.read_text(encoding="utf-8-sig"))
        for cand in doc.get("candidates", []):
            value, ok = _reread(delivery_root, cand.get("file"), cand.get("json_pointer"))
            candidates.append(dict(cand, source="L4", reviewer=doc.get("reviewer"), value_in_file=value if ok else None,
                                   pointer_resolves=ok, quote_verified=_verify_quote(cand.get("quote"))))
    write_json(data / "clusters.json", clusters)
    write_json(data / "classes.json", classes)
    write_jsonl(data / "findings_reported.jsonl", kept)
    write_jsonl(data / "rejected.jsonl", rejected)
    write_json(data / "ai_candidates.json", candidates)
    write_json(data / "review_import.json", report)
    return report
