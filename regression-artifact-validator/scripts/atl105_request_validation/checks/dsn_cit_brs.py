"""DSN / CIT checks: test-case intent vs test data, negative-test design, ATL105 citation fidelity."""

import hashlib
import re

from ..jsonio import pointer
from ..model import NEGATIVE_METHOD_PREFIX, td_key
from ..registry import check
from .. import spec_text as _st

ATL105_SOURCE = "SRC-ATL105-PDF-001"
_ABSENT = "(absent)"
_INDEXED = re.compile(r"^(?P<base>.*?)\s*\[(?P<n>\d+)\]$")
_VI_FIELDS = {"VariableInformationIndicator", "VariableInformationLength", "VariableInformation"}
_CACHE = {}


def _prompt(td):
    for seg_type in ("100", "105"):
        key, seg = td.segment(seg_type)
        if seg is not None:
            return key, seg.get("PromptCode")
    return None, None


def _leg_index(step):
    for i, leg in enumerate(step.tc.raw.get("tx_legs") or []):
        if leg is step.leg:
            return i
    return 0


@check("REQ-DSN-001")
def leg_code_vs_td_prompt(ctx):
    step, td = ctx.step, ctx.step.td
    leg = step.leg or {}
    seg_key, pc = _prompt(td)
    if seg_key is None:
        return
    code = leg.get("code")
    if code is None:
        declared = leg.get("prompt_code")
        if declared is not None and not isinstance(pc, dict) and str(pc) != str(declared):
            yield ctx.finding(pointer=td.ptr(seg_key, "PromptCode"), actual=pc, expected=declared,
                              segment=seg_key, element="PromptCode", note="leg prompt_code differs from the sent Prompt Code",
                              pattern="prompt-code")
        return
    if not isinstance(pc, dict):
        return
    actual = pc.get("TransactionType")
    if str(actual) != str(code):
        yield ctx.finding(pointer=td.ptr(seg_key, "PromptCode", "TransactionType"), actual=actual, expected=code,
                          segment=seg_key, element="PromptCode", sub_field="TransactionType",
                          note="leg transaction type code differs from the sent Transaction Type",
                          pattern=f"leg={code}/td={actual}")


@check("REQ-DSN-002")
def leg_message_vs_td(ctx):
    step, td = ctx.step, ctx.step.td
    leg = step.leg or {}
    msg = leg.get("message")
    if not msg:
        return
    p = ctx.params
    ptr = step.tc_base and pointer("tx_legs", _leg_index(step), "message") or pointer("tx_legs", _leg_index(step), "message")
    if msg in p["message_names"]:
        if td.message_name != msg:
            yield ctx.finding(pointer=ptr, actual=msg, expected=td.message_name, entity_kind="tc",
                              note="leg message differs from the message sent", pattern="message-name")
        return
    allowed = p["label_codes"].get(msg)
    if allowed is None:
        return
    _, pc = _prompt(td)
    code = pc.get("TransactionType") if isinstance(pc, dict) else leg.get("code")
    if code is None:
        return
    if td.message_name not in p["financial_messages"] or str(code) not in allowed:
        expected = p["code_names"].get(str(code), "Appendix G name of the sent code")
        yield ctx.finding(pointer=ptr, actual=msg, expected=expected, corrected=expected, entity_kind="tc",
                          note=f"label names Appendix G code(s) {','.join(allowed)} but the request sends {code}",
                          pattern=f"{msg}->{code}")


@check("REQ-DSN-003")
def leg_entry_code_vs_table_005(ctx):
    step, td = ctx.step, ctx.step.td
    ec = (step.leg or {}).get("entry_code")
    if not ec:
        return
    seg_key, seg = td.segment("111")
    if seg is None:
        return
    for i, item in enumerate(seg.get("VariableInformationSection") or []):
        if isinstance(item, dict) and item.get("VariableInformationIndicator") == "005":
            val = str(item.get("VariableInformation") or "")
            if val[:len(ec)] != ec:
                yield ctx.finding(pointer=td.ptr(seg_key, "VariableInformationSection", i, "VariableInformation"),
                                  actual=val, expected=f"{ec} in positions 1-{len(ec)}", segment=seg_key,
                                  element="VariableInformationSection", item_index=i, sub_field="VariableInformation",
                                  note="declared entry mode differs from Table 005", pattern=f"leg={ec}/td={val[:2]}")
            return


@check("REQ-DSN-004")
def polarity_consistency(ctx):
    raw = ctx.tc.raw
    pol = str(raw.get("polarity") or "")
    neg = pol.lower() == "negative"
    isneg = raw.get("is_negative")
    ncls = raw.get("negative_class")
    if isinstance(isneg, bool) and isneg != neg:
        yield ctx.finding(pointer=pointer("is_negative"), actual=f"is_negative={isneg}", expected=f"is_negative={neg}",
                          entity_kind="tc", note=f"polarity is {pol}", pattern="is_negative-vs-polarity")
    if neg and not ncls:
        yield ctx.finding(pointer=pointer("negative_class"), actual="(null)", expected="a negative class",
                          entity_kind="tc", pattern="negative-without-class")
    if not neg and ncls:
        yield ctx.finding(pointer=pointer("negative_class"), actual=ncls, expected="(null) for a positive test",
                          entity_kind="tc", pattern="positive-with-class")


def _element_headers(spec):
    key = ("elements", id(spec))
    if key in _CACHE:
        return _CACHE[key]
    num = re.compile(r"^Number:\s+(\d+)\s+Name:\s+(.*)$")
    ctype = re.compile(r"^Character Type:\s+([A-Z]+)\b(.*)$")
    out = {}
    for page in range(361, 503):
        if page not in spec.pages:
            continue
        lines = [re.sub(r"[\t ]+", " ", ln).strip() for ln in spec.body(page).split("\n")]
        for i, line in enumerate(lines):
            m = num.match(line)
            if not m:
                continue
            j = i + 1
            while j < len(lines) and j < i + 3 and not lines[j].startswith("Character Type"):
                j += 1
            if j >= len(lines) or not lines[j].startswith("Character Type"):
                continue
            c = ctype.match(lines[j])
            block = [c.group(2) if c else ""]
            k = j + 1
            while k < len(lines) and k < j + 25 and not lines[k].startswith(("Representation", "Purpose", "Number:")):
                block.append(lines[k])
                k += 1
            text = " ".join(block)
            mm = (re.search(r"Non-TransArmor \(all requests\):\s*(\d+)\s*byte", text)
                  or re.search(r"(\d[\d,]*)\s*bytes?", text))
            out[m.group(1)] = {"page": page, "type": c.group(1) if c else None,
                               "max": int(mm.group(1).replace(",", "")) if mm else None}
    _CACHE[key] = out
    return out


_CHARSETS = {"N": re.compile(r"^[0-9]*$"), "A": re.compile(r"^[A-Za-z ]*$"),
             "AN": re.compile(r"^[A-Za-z0-9 ]*$"), "ANS": re.compile(r"^[\x20-\x7E]*$")}


def _td_value(td, seg_name, elem_name):
    msg = td.message or {}
    seg = msg.get(seg_name)
    match = _INDEXED.match(elem_name)
    base, n = (match.group("base"), int(match.group("n"))) if match else (elem_name, 1)
    field = td_key(base)
    if not isinstance(seg, dict):
        return _ABSENT, td.ptr(seg_name)
    if field in _VI_FIELDS:
        items = seg.get("VariableInformationSection") or []
        if n - 1 < len(items) and isinstance(items[n - 1], dict):
            return items[n - 1].get(field, _ABSENT), td.ptr(seg_name, "VariableInformationSection", n - 1, field)
        return _ABSENT, td.ptr(seg_name, "VariableInformationSection")
    value = seg.get(field, _ABSENT)
    if isinstance(value, dict):
        value = "".join(str(v) for v in value.values())
    return value, td.ptr(seg_name, field)


@check("REQ-DSN-005")
def negative_target_really_violated(ctx):
    headers = _element_headers(ctx.spec)
    for step in ctx.tc.steps:
        td = step.td
        if td is None or td.error:
            continue
        seen_segments = set()
        for seg_name, elements in (step.request or {}).items():
            for name, entry in (elements or {}).items():
                method = str((entry or {}).get("method") or "")
                if not method.startswith(NEGATIVE_METHOD_PREFIX + "_"):
                    continue
                kind = method[len(NEGATIVE_METHOD_PREFIX) + 1:]
                if kind == "missing_segment":
                    if seg_name not in seen_segments and isinstance((td.message or {}).get(seg_name), dict):
                        seen_segments.add(seg_name)
                        yield ctx.finding(pointer=td.ptr(seg_name), actual="segment sent", expected="segment absent",
                                          file=td.rel, entity_kind="td", step=step, pattern="missing_segment-not-violated")
                    continue
                value, ptr = _td_value(td, seg_name, name)
                hdr = headers.get(str(entry.get("element_no"))) or {}
                if kind == "length":
                    if hdr.get("max") is None:
                        continue
                    ok = isinstance(value, str) and value != _ABSENT and len(value) > hdr["max"]
                    expected = f"length > {hdr['max']} (2026-5 p.{hdr['page']})"
                elif kind == "empty":
                    ok, expected = value == "", 'present and ""'
                elif kind == "missing_mandatory":
                    ok, expected = value in (_ABSENT, ""), "absent or not populated"
                elif kind == "charset":
                    rx = _CHARSETS.get(hdr.get("type"))
                    if rx is None:
                        continue
                    ok = isinstance(value, str) and value != _ABSENT and not rx.match(value)
                    expected = f"a character outside {hdr.get('type')} (2026-5 p.{hdr.get('page')})"
                else:
                    continue
                if not ok:
                    yield ctx.finding(pointer=ptr, actual=value, expected=expected, file=td.rel, entity_kind="td",
                                      step=step, note=f"{name}: declared {method} is not present in the test data",
                                      pattern=f"{kind}-not-violated")


def _frag_ok(spec, frag, page):
    tq = _st.tokens(frag)
    if len(tq.split()) >= 3:
        r = spec.verify(frag, page)
        if r["found"]:
            return True
        if page - 1 in spec.pages:
            r = spec.verify(frag, page - 1)
            return bool(r["found"] and page in r["pages"])
        return False
    for a, b in ((page, page + 1), (page - 1, page)):
        hay = " " + _st.tokens("\n".join(spec.body(p) for p in range(a, b + 1) if p in spec.pages)) + " "
        if tq and f" {tq} " in hay:
            return True
    return False


def _verify_quote(spec, quote, page):
    key = ("q", id(spec), quote, page)
    if key not in _CACHE:
        frags = [f.strip() for f in re.split(r"\s*(?:\.\.\.|\u2026)\s*", quote) if f.strip(" .\n")]
        ok = bool(frags) and page in spec.pages and all(_frag_ok(spec, f, page) for f in frags)
        other = []
        if not ok and frags:
            longest = max(frags, key=len)
            other = [h["pdf_page"] for h in spec.locate(longest, limit=4)]
        _CACHE[key] = (ok, other)
    return _CACHE[key]


def _is_atl105_rule(rid, rules):
    rule = rules.get(rid) if isinstance(rules, dict) else None
    if rule is not None:
        return rule.get("source_id") == ATL105_SOURCE
    return bool(re.match(r"^BR-\d+-\d+$", str(rid)))


@check("REQ-CIT-001")
def tc_quotes_verbatim(ctx):
    raw = ctx.tc.raw
    # fact_tickets are the generator's open questions (open items, out of scope) and citation notes marked
    # verbatim=false disclaim being spec text, so neither is checked (L2 review decision, 2026-12-13).
    for field in ("spec_basis", "citation_notes"):
        for i, item in enumerate(raw.get(field) or []):
            if not isinstance(item, dict):
                continue
            quote, page = item.get("quote"), item.get("page")
            if not quote or not isinstance(page, int) or item.get("kind") == "layout_summary":
                continue
            if item.get("verbatim") is False:
                continue
            if item.get("source_id") not in (None, ATL105_SOURCE):
                continue
            ok, other = _verify_quote(ctx.spec, quote, page)
            if ok:
                continue
            qtokens = set(_st.tokens(quote).split())
            if page in ctx.spec.pages and qtokens and qtokens <= set(_st.tokens(ctx.spec.body(page)).split()):
                continue  # table-cell fragment whose words are all on the cited page in another reading order
            qhash = hashlib.sha1(quote.encode("utf-8")).hexdigest()[:8]
            if other and page not in other:
                yield ctx.finding(pointer=pointer(field, i, "page"), actual=f"p.{page}",
                                  expected="p." + "/".join(str(x) for x in other), corrected=str(other[0]),
                                  entity_kind="tc", note=quote[:160], pattern=f"wrong-page:{qhash}")
            elif not other:
                yield ctx.finding(pointer=pointer(field, i, "quote"), actual=quote[:300],
                                  expected=f"verbatim 2026-5 text on p.{page}", entity_kind="tc",
                                  note=f"not found in 2026-5", pattern=f"not-in-2026-5:{qhash}")
