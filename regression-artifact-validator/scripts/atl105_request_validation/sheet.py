"""Defect sheets in the tester's format (per BR and consolidated), MD + static HTML.

Look and feel follows the defect-reporting templates: Item/Value header table, "Defect numbers in this sheet",
one 5-column table per defect (S.No | Test cases / test data included | Defect type | Description | Example test data)
and "Not defects (recorded, not counted)". One defect = one issue; every affected test case is listed once.
The worked example writes the complete test data of the example test case inline, with the actual value marked
❌ and the value 2026-5 requires given in a ✅ comment on the same line. No interactive elements.
"""

import collections
import datetime
import html
import json

from . import ENGINE_NAME, ENGINE_VERSION
from .defects import SEVERITY_ORDER, defect_id
from .reportdata import DEV_REASON_ORDER, EXCLUDED_SOURCES, SCOPE_STATEMENT, tc_ranges
from .rulebook import CATEGORY_LABELS

FAMILY_LABELS = {
    "MSG": "Message structure / Segment Length", "FLD": "Field format", "PRS": "Field presence",
    "VI": "Segment 111 Variable Information", "EMV": "Segment 130 EMV data", "PRD": "Segment 102 Product Code data",
    "TOT": "Segment 105 Totals data", "LIF": "Follow-on / lifecycle step", "PRG": "Card program support",
    "DSN": "Test case design", "CIT": "Specification citation", "BRS": "BR / scenario claim",
}
SPEC_NAME = "Spec BUYPASS_Platform_ATL105_Message"
TD_ = '<td align="left" valign="top">'
TH = '<th align="left" valign="top">{}</th>'


# --- inline formatting for the two outputs ---------------------------------------------------------------
class MD:
    kind = "md"

    @staticmethod
    def t(s):
        return html.escape("" if s is None else str(s), quote=False)

    @staticmethod
    def b(s):
        return f"**{s}**"

    @staticmethod
    def i(s):
        return f"*{s}*"

    @staticmethod
    def code(s):
        s = "" if s is None else str(s)
        fence = "``" if "`" in s else "`"
        return f"{fence}{s}{fence}" if s else "`(empty)`"

    @staticmethod
    def link(text, href):
        return f"[{text}](<{href}>)"

    @staticmethod
    def block(lines):
        body = "\n".join(text + (f"  // {comment}" if comment else "") for text, comment, _ in lines)
        return f"\n\n```jsonc\n{body}\n```\n\n"

    @staticmethod
    def details(summary, body):
        return f"\n\n<details><summary>{summary}</summary>\n\n{body}\n\n</details>"


class HT:
    kind = "html"

    @staticmethod
    def t(s):
        return html.escape("" if s is None else str(s), quote=False)

    @staticmethod
    def b(s):
        return f"<b>{s}</b>"

    @staticmethod
    def i(s):
        return f"<i>{s}</i>"

    @staticmethod
    def code(s):
        s = "" if s is None else str(s)
        return f"<code>{html.escape(s)}</code>" if s else "<code>(empty)</code>"

    @staticmethod
    def link(text, href):
        return f'<a href="{html.escape(href)}">{text}</a>'

    @staticmethod
    def block(lines):
        out = []
        for text, comment, state in lines:
            cls = {"bad": ' class="bad"', "info": ' class="info"'}.get(state, "")
            c = f'<span class="cm">  // {html.escape(comment)}</span>' if comment else ""
            out.append(f"<span{cls}>{html.escape(text)}{c}</span>")
        return '<pre class="json">' + "\n".join(out) + "</pre>"

    @staticmethod
    def details(summary, body):
        return f"<details><summary>{summary}</summary>{body}</details>"


# --- annotated JSON ---------------------------------------------------------------------------------------
def _token(p):
    return p.replace("~1", "/").replace("~0", "~")


def json_lines(doc, marks, ptr=""):
    """Pretty-print like json.dumps(indent=2) as [(text, comment, state)] and attach each mark (pointer ->
    comment) to the line of that pointer; marks on absent members are attached to their parent's opening line."""
    out = []

    def scalar(v):
        return json.dumps(v, ensure_ascii=False)

    def emit(value, p, indent, prefix, trailing):
        pad = "  " * indent
        if isinstance(value, dict) and value:
            out.append([f"{pad}{prefix}{{", None, None, p])
            items = list(value.items())
            for n, (k, v) in enumerate(items):
                emit(v, f"{p}/{k}", indent + 1, json.dumps(k, ensure_ascii=False) + ": ", "," if n < len(items) - 1 else "")
            out.append([f"{pad}}}{trailing}", None, None, None])
        elif isinstance(value, list) and value:
            out.append([f"{pad}{prefix}[", None, None, p])
            for n, v in enumerate(value):
                emit(v, f"{p}/{n}", indent + 1, "", "," if n < len(value) - 1 else "")
            out.append([f"{pad}]{trailing}", None, None, None])
        else:
            text = "{}" if isinstance(value, dict) else ("[]" if isinstance(value, list) else scalar(value))
            out.append([f"{pad}{prefix}{text}{trailing}", None, None, p])

    emit(doc, ptr, 0, "", "")
    index = {line[3]: line for line in out if line[3] is not None}
    for mptr, (comment, state) in marks.items():
        target = mptr
        while target not in index and "/" in target:
            target = target.rsplit("/", 1)[0]
        line = index.get(target) or out[0]
        line[1] = comment if not line[1] else line[1] + " | " + comment
        line[2] = state
    return [(t, c, s) for t, c, s, _ in out]


# --- report data helpers -------------------------------------------------------------------------------------
def _decision_reason(rd, d):
    reasons = sorted({c.get("l2_reason") for c in (rd.clusters[x] for x in d["clusters"]) if c.get("l2_reason")})
    return " ".join(reasons[:2])


def _mark_comment(f):
    exp = f.get("corrected") or f["expected"]
    actual = f["actual"]
    if f.get("entity_kind") == "td" and actual in ("(absent)", "absent"):
        return f"❌ MISSING {f.get('sub_field') or f.get('element') or ''} → ✅ EXPECTED: {exp}"
    return f"❌ ACTUAL {json.dumps(actual, ensure_ascii=False)} → ✅ EXPECTED: {exp}  [{defect_id(f['rule_id'])}]"


def _td_doc(rd, rel):
    return rd.td(rel) if rel else None


def _steps_for(rd, tc_id):
    s = rd.summary_by_id.get(tc_id) or {}
    return s, s.get("steps", [])


def example_cell(rd, d, F, md_links):
    f = rd.example_for(d)
    rule = rd.rules[d["rule_id"]]
    page = rule["quotes"][0]["pdf_page"]
    items = [x for x in rd.by_defect[d["defect_id"]] if x.get("tc_id") == f.get("tc_id")] if f.get("tc_id") else [f]
    s, steps = _steps_for(rd, f.get("tc_id"))
    parts = []
    if f.get("tc_id"):
        dims = s.get("dimensions") or {}
        design = "; ".join(f"step {st['step']} {st.get('role')} (Transaction Type {st.get('code')}, entry mode "
                           f"{st.get('entry_code')}) → {st.get('td_message') or st.get('leg_message')}" for st in steps)
        parts.append(F.b(f"Worked example - {F.t(f['tc_id'])}") + f" ({F.t(s.get('display_id'))}) · {F.t(s.get('polarity'))} · "
                     f"{F.t(s.get('test_type'))}" + (f" · negative class {F.t(s.get('negative_class'))}" if s.get("negative_class") else ""))
        parts.append(F.b("Name:") + " " + F.i(F.t(s.get("name"))))
        parts.append(F.b("Test case design:") + f" {F.t(dims.get('txn_category'))} / {F.t(dims.get('entry_mode'))}; {F.t(design)}")
    else:
        parts.append(F.b(f"Worked example - {F.t(f.get('entity'))}") + f" ({F.t(f.get('entity_kind'))})")
    text = "<br>".join(parts)
    blocks = []
    if f.get("entity_kind") == "td" or (f.get("tc_id") and steps):
        tc_marks = collections.defaultdict(dict)
        for x in items:
            if x.get("entity_kind") == "td":
                tc_marks[x.get("step")][_token(x["json_pointer"])] = (_mark_comment(x), "bad")
        if f.get("entity_kind") == "tc":
            excerpt_ptr = "/".join(f["json_pointer"].split("/")[:3])
            tc_raw = rd.tc_raw(f["tc_id"])
            try:
                node = tc_raw
                for tok in excerpt_ptr.split("/")[1:]:
                    node = node[int(tok)] if isinstance(node, list) else node[_token(tok)]
            except (KeyError, IndexError, ValueError, TypeError):
                node = None
            if node is not None:
                marks = {_token(x["json_pointer"]): (_mark_comment(x), "bad") for x in items if x.get("entity_kind") == "tc"
                         and x["json_pointer"].startswith(excerpt_ptr)}
                blocks.append(F.b(f"Test case record (test_cases.jsonl → {F.t(excerpt_ptr)}):") +
                              F.block(json_lines(node, marks, _token(excerpt_ptr))))
        for st in steps:
            rel = st.get("td_file")
            doc = _td_doc(rd, rel)
            if not rel or doc is None:
                continue
            link = rd.file_link(rel) if md_links else rd.file_uri(rel)
            tgt = st.get("negative_targets") or []
            title = (F.b(f"Step {st['step']} - {F.t(st.get('role'))} - {F.t(st.get('td_message'))}") + " (" +
                     F.link(F.t(rel.split('/')[-1]), link) + ")" + (f" 🎯 negative target: {F.t(', '.join(tgt))}" if tgt else ""))
            blocks.append(title + F.block(json_lines(doc, tc_marks.get(st["step"], {}))))
    elif f.get("entity_kind") in ("scenario", "br"):
        blocks.append(F.b("Record:") + f" {F.code(f['json_pointer'])} in {F.t(f.get('file'))}")
    src = f.get("file") or ""
    link = rd.file_link(src) if md_links else rd.file_uri(src)
    where = (f"Step {f.get('step')} {F.b(F.t((f.get('segment') or '') + ' → ' + (f.get('sub_field') or f.get('element') or '')))}"
             if f.get("entity_kind") == "td" else F.code(f["json_pointer"]))
    wrong = (F.b("What is wrong:") + f" {where}<br>• {F.b('Actual')} = {F.code(f['actual'])} ❌<br>• {F.b('Expected')} = "
             f"{F.t(f['expected'])} ✅" + (f"<br>• {F.b('Corrected value')} = {F.code(f['corrected'])}" if f.get("corrected") else "")
             + (f"<br>• {F.b('Note')}: {F.t(f['note'])}" if f.get("note") else ""))
    check = (F.b("Check by hand:") + " " + F.link(F.t(src.split('/')[-1]), link) + f" → {F.code(f['json_pointer'])} → "
             + F.link(f"PDF p.{page}", rd.pdf_link(page) if md_links else rd.pdf_uri(page)))
    joiner = "<br><br>" if F.kind == "html" else "<br>"
    return text + joiner + joiner.join(blocks) + ("" if F.kind == "md" else "<br>") + wrong + "<br><br>" + check


def description_cell(rd, d, F, md_links):
    rule = rd.rules[d["rule_id"]]
    t = rule["texts"]
    quotes = []
    for q in rd.quote_results(d["rule_id"]):
        link = rd.pdf_link(q["pdf_page"]) if md_links else rd.pdf_uri(q["pdf_page"])
        quotes.append(F.b(f"{SPEC_NAME} 2026-5, PDF p.{q['pdf_page']} ({F.t(q['printed'])})") +
                      (f", {F.t(q.get('section'))}" if q.get("section") else "") + f": \"{F.t(q['text'])}\" "
                      + ("✅" if q["found"] else "❌ not verified") + " - " + F.link("open PDF", link))
    reason = _decision_reason(rd, d)
    return (F.b(F.t(t["rule"])) + "<br><br>" + F.b("Why this is a defect:") + " " + F.t(t["why"]) + "<br><br>" +
            F.b("Effect:") + " " + F.t(t["effect"]) + "<br><br>" + F.b("Fix:") + " " + F.t(t["fix"]) + "<br><br>" +
            F.b("Review:") + " ❌ confirmed" + (f" - {F.t(reason)}" if reason else "") + "<br><br>" +
            F.b("Specification check:") + "<br>" + "<br>".join(quotes))


def population(rd, items):
    tcs = sorted({f["tc_id"] for f in items if f.get("tc_id")})
    pos = sum(1 for t in tcs if str((rd.summary_by_id.get(t) or {}).get("polarity")).lower() == "positive")
    files = sorted({f["file"] for f in items if f.get("file") and f.get("entity_kind") == "td"})
    ents = sorted({f["entity"] for f in items if f.get("entity") and f.get("entity_kind") in ("scenario", "br")})
    return tcs, pos, files, ents


def dev_counts(counter, F):
    order = {k: i for i, k in enumerate(DEV_REASON_ORDER)}
    return " · ".join(f"{F.code(k)} {v:,}" for k, v in sorted(counter.items(), key=lambda kv: (order.get(kv[0], 99), kv[0])))


def dev_status_row(status, reasons, n_tcs, d_reasons, n_def_tcs, F):
    return ("Every test case was validated, whatever its DEV status. " + F.b("status:") + " " + dev_counts(status, F) + "; " +
            F.b("status_reasons:") + " " + (dev_counts(reasons, F) or "none") + f" (of {n_tcs:,} test cases). A DEV status is not "
            f"itself reported as a defect; the defects in this sheet are in {n_def_tcs:,} of these test cases (status_reasons: "
            + (dev_counts(d_reasons, F) or "none") + ").")


def tc_cell(rd, d, F):
    items = rd.by_defect[d["defect_id"]]
    tcs, pos, files, ents = population(rd, items)
    ex = rd.example_for(d)
    if not tcs:
        return (F.b(f"{len(ents)} BR / scenario record(s)") + "<br>" + "<br>".join(f"• {F.code(x)}" for x in ents))
    names = "<br>".join(f"• {F.b(t) if t == ex.get('tc_id') else F.t(t)} ({F.t((rd.summary_by_id.get(t) or {}).get('display_id'))})"
                        f" - {F.t((rd.summary_by_id.get(t) or {}).get('name'))}" for t in tcs)
    reasons = rd.dev_status(tcs)[1]
    return (F.b(f"{len(tcs):,} test cases · {len(files):,} test data files") + f" ({pos} positive / {len(tcs) - pos} negative)"
            + "<br>" + F.b("DEV status of these test cases:") + " " + (dev_counts(reasons, F) or "none")
            + "<br>" + F.b("Example:") + f" {F.b(F.t(ex.get('tc_id')))}<br>" + F.b("Test case IDs:") + f" {F.t(tc_ranges(tcs))}<br>"
            + F.details(f"All {len(tcs):,} test cases (ID - name)", names))


def type_cell(rd, d, F):
    rule = rd.rules[d["rule_id"]]
    return (F.b(CATEGORY_LABELS[d["category"]]) + f"<br>({F.t(FAMILY_LABELS.get(rule['family'], rule['family']))})<br>"
            + F.code(d["defect_id"]) + f" · {d['severity']}")


def instances_details(rd, d, F, md_links):
    items = rd.by_defect[d["defect_id"]]
    groups = collections.OrderedDict()
    for f in sorted(items, key=lambda x: (x["json_pointer"], x["actual"], x["expected"], x.get("tc_id") or "", x.get("step") or 0)):
        groups.setdefault((f["json_pointer"], f["actual"], f["expected"]), []).append(f)
    rows = ["<table><thead><tr>" + "".join(TH.format(h) for h in ("#", "JSON pointer", "Actual", "Expected", "Count",
                                                                   "Test cases (step)")) + "</tr></thead><tbody>"]
    for n, ((ptr, act, exp), fs) in enumerate(groups.items(), 1):
        who = ", ".join(f"{x.get('tc_id') or x.get('entity')}" + (f" (step {x['step']})" if (x.get("step") or 1) > 1 else "")
                        for x in fs)
        rows.append(f"<tr><td>{n}</td><td>{HT.code(ptr)}</td><td>{HT.code(act)}</td><td>{HT.t(exp)}</td><td>{len(fs):,}</td>"
                    f"<td>{HT.t(who)}</td></tr>")
    rows.append("</tbody></table>")
    return (f"<details><summary>All {len(items):,} occurrences of {d['defect_id']} (grouped by field, actual and expected)"
            f"</summary>\n\n" + "".join(rows) + "\n\n</details>")


def _cell(content, F):
    return f"{TD_}\n\n{content}\n\n</td>" if F.kind == "md" else f"{TD_}{content}</td>"


def defect_table(rd, d, n, F, md_links):
    head = "<table>\n<thead>\n<tr>\n" + "\n".join(TH.format(h) for h in ("S.No", "Test cases / test data included", "Defect type",
                                                                           "Description", "Example test data")) + "\n</tr>\n</thead>\n<tbody>\n<tr>\n"
    cells = [_cell(str(n), F), _cell(tc_cell(rd, d, F), F), _cell(type_cell(rd, d, F), F),
             _cell(description_cell(rd, d, F, md_links), F), _cell(example_cell(rd, d, F, md_links), F)]
    return head + "\n".join(cells) + "\n</tr>\n</tbody>\n</table>"


# --- header ----------------------------------------------------------------------------------------------
def _kv_table(rows, F):
    out = ["<table>", "<thead>", "<tr>", TH.format("Item"), TH.format("Value"), "</tr>", "</thead>", "<tbody>"]
    for k, v in rows:
        out += ["<tr>", _cell(k, F), _cell(v, F), "</tr>"]
    return "\n".join(out + ["</tbody>", "</table>"])


def reading_guide(F):
    return (F.b("How to read the example test data:") + " a test-data file is the request message sent to BUYPASS. It is built "
            "from " + F.b("segments") + " (Segment 100 Standard Message, Segment 102 Product Code, Segment 105 Totals, Segment 111 "
            "Variable Information, Segment 130 EMV, ...). Segment 111 holds small " + F.b("tables") + " (Table ID, Length, Data). The "
            + F.b("Prompt Code") + " in Segment 100 is the " + F.b("Transaction Type") + " (Appendix G) plus the 3-digit " +
            F.b("Card Type") + " (Appendix E). Every worked example below shows the " + F.b("complete test data") + " of the example "
            "test case exactly as delivered; the line with the defect carries a comment: ❌ the actual value → ✅ the value ATL105 2026-5 "
            "requires.")


def gates(F):
    items = [
        F.b("Spec only") + " - the rule is a sentence or table row of the ATL105 2026-5 PDF, quoted word for word and machine-verified on the cited page.",
        F.b("Program-aware") + " - the rule applies only to the card programs, message types, transaction types and step roles it names.",
        F.b("Not an intended violation") + " - a negative test's own target is never reported.",
        F.b("DEV status does not exempt") + " - test cases with the DEV status pending_sme, needs_client_input, requires_review or "
        "blocked_verification are validated like every other test case. Stand-in values (card number, track, PIN block, EMV data, "
        "terminal ID) are judged on format; where ATL105 lists the allowed codes (for example EMVYES / EMVNOT, Card Label) the list "
        "is the format. Runtime-linked values (filled from a response at execution) are judged on format and linkage; a relation "
        "between amounts is still reported when they provably cancel out (same declared response value on both sides). A placeholder "
        "is reported when ATL105 and the message itself determine the value (for example a length); only a placeholder whose value "
        "can come from the client alone is listed under \"Not defects\".",
        F.b("Deterministic and complete") + " - the same exact condition was evaluated by code on every test case and every test data file.",
        F.b("AI review") + " - every failure pattern was opened and checked against the cited page; patterns judged false were removed and are "
        "listed under \"Not defects\".",
    ]
    if F.kind == "md":
        return F.b("Confirmation gates (a candidate is reported only if it passes all of them):") + "\n\n" + "\n".join(
            f"{n}. {x}" for n, x in enumerate(items, 1))
    return F.b("Confirmation gates (a candidate is reported only if it passes all of them):") + "<ol>" + "".join(f"<li>{x}</li>" for x in items) + "</ol>"


def _coverage_line(rd):
    c = rd.counts
    return (f"Rules on 100%: {c.get('l1_td_evaluated', 0):,}/{c.get('test_data_files', 0):,} test data files and "
            f"{c.get('l1_tc_evaluated', 0):,}/{c.get('test_cases', 0):,} test cases evaluated by "
            f"{rd.record.get('rulebook', {}).get('rules_run', 0)} rules; AI review: {rd.l2_reviewed_clusters():,}/{len(rd.clusters):,} "
            f"failure patterns reviewed"
            + (f"; {c.get('tcs_without_td', 0)} test case(s) have no test data file (readiness, not reported)" if c.get("tcs_without_td") else ""))


def not_defects(rd, F):
    rows = []
    for cid, c in sorted(rd.clusters.items()):
        if c.get("l2_verdict") == "REJECTED":
            rows.append(f"• {F.code(defect_id(c['rule_id']))} pattern {F.code(c['pattern'])} ({c['instances']:,} occurrence(s), "
                        f"{c['tcs']:,} TC) - {F.t(c.get('l2_reason'))}")
    sup = collections.Counter((f.get("suppressed") or "").split(":")[0] for f in rd.suppressed)
    labels = {"negative_target_element": "declared negative-test target (field)", "negative_target_segment":
              "declared negative-test target (segment)", "negative_class_exempt": "intended violation of a negative test class",
              "value_kind": "stand-in or runtime-linked value judged on format only",
              "awaiting_input": "awaiting-input placeholder whose value can come from the client alone (ATL105 does not determine it)"}
    for k, v in sorted(sup.items()):
        rows.append(f"• {v:,} candidate(s) not reported: {F.t(labels.get(k, k))}")
    return "<br>".join(rows) if rows else "None."


def render_br(rd, F) -> str:
    md_links = F.kind == "md"
    br = rd.br
    brdoc = rd.br_meta
    c = rd.counts
    defects = rd.reported_defects()
    sev = collections.Counter(d["severity"] for d in defects)
    cat = collections.Counter(d["category"] for d in defects)
    tcs = {t for d in defects for t in d["tcs"]}
    files = {x for d in defects for x in d["files"]}
    run_link = rd.rel_link(rd.delivery_root) if md_links else rd.delivery_root.as_uri()
    dev_all, dev_reasons = rd.dev_status()
    dev_def_reasons = rd.dev_status(sorted(tcs))[1]
    title = (f"{rd.delivery_root.parent.name} - {br} ({brdoc.get('display_id')} {brdoc.get('name')}): Defect Sheet - confirmed "
             f"request-level defects ({SPEC_NAME} 2026-5)")
    rows = [
        ("Run", F.link(F.t(f"{rd.delivery_root.parent.name}/{br}"), run_link) + f" - BR {F.code(br)} ({F.t(brdoc.get('display_id'))} "
         f"{F.t(brdoc.get('name'))}, build {F.code(rd.build_id)}), validated only from this run's own files"),
        ("Test cases / test data", f"{c.get('test_cases', 0):,} TCs ({c.get('test_cases_positive', 0):,} positive / "
         f"{c.get('test_cases_negative', 0):,} negative; {c.get('test_cases_multi_step', 0):,} multi-step) · "
         f"{c.get('test_data_files', 0):,} test data files · {c.get('scenarios', 0):,} scenarios · 1 BR"),
        ("DEV status of the test cases", dev_status_row(dev_all, dev_reasons, sum(dev_all.values()), dev_def_reasons, len(tcs), F)),
        ("Specification", F.b(SPEC_NAME) + " - BUYPASS Platform ATL105 Message Format Specifications " + F.b("2026-5") +
         f" (November 06, 2026; SHA-256 {F.code(rd.record.get('spec', {}).get('pdf_sha256_actual'))}); every quoted sentence below was "
         "found word for word on the cited PDF page"),
        ("Not used", F.t(EXCLUDED_SOURCES)),
        ("Scope", F.t(SCOPE_STATEMENT)),
        ("How the defects were found", F.t(_coverage_line(rd))),
        ("Result", F.b(f"{len(defects)} defects") + f" ({cat['TEST_DATA']} test data · {cat['TEST_DESIGN']} test design · "
         f"{cat['BR_SCENARIO']} BR / scenario) in {len(tcs):,} test cases and {len(files):,} test data files; High {sev['High']} · "
         f"Medium {sev['Medium']} · Low {sev['Low']}. The {F.code('D-')} numbers are the same in the consolidated sheet, where a "
         "defect found in several BRs is listed once"),
        ("Signs used in the examples", "❌ = the actual value in the test data that breaks the rule · ✅ = the value ATL105 2026-5 "
         "requires (written as a comment on the same line) · 🎯 = declared negative-test target (never reported) · bold TC = the worked example"),
    ]
    index = ["<table>", "<thead>", "<tr>"] + [TH.format(h) for h in ("#", "Defect", "Defect type", "Severity", "Test cases",
                                                                      "Test data files")] + ["</tr>", "</thead>", "<tbody>"]
    for n, d in enumerate(defects, 1):
        index.append(f"<tr><td>{n}</td><td><code>{d['defect_id']}</code> {HT.t(d['headline'])}</td><td>"
                     f"{CATEGORY_LABELS[d['category']]}</td><td>{d['severity']}</td><td>{len(d['tcs']):,}</td><td>{len(d['files']):,}</td></tr>")
    if not defects:
        index.append("<tr><td>-</td><td>No confirmed defect</td><td>-</td><td>-</td><td>0</td><td>0</td></tr>")
    index += ["</tbody>", "</table>"]
    parts = [("h1", F.t(title)), ("raw", _kv_table(rows, F)), ("raw", reading_guide(F)), ("raw", gates(F)),
             ("h2", "Defect numbers in this sheet"), ("raw", "\n".join(index))]
    for n, d in enumerate(defects, 1):
        parts += [("hr", None), ("h2", f"Defect {n}: {F.t(d['headline'])}"), ("raw", defect_table(rd, d, n, F, md_links)),
                  ("raw", instances_details(rd, d, F, md_links))]
    parts += [("hr", None), ("h2", "Not defects (recorded, not counted)"), ("raw", not_defects(rd, F)),
              ("raw", f"Generated by {ENGINE_NAME} {ENGINE_VERSION} · rule book {F.code((rd.record.get('rulebook', {}).get('sha256') or '')[:12])} · "
                      f"run {F.code(rd.record.get('run_id'))} · {datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%d %H:%M')} UTC")]
    return assemble(title, parts, F)


CSS = """body{font-family:Segoe UI,Arial,sans-serif;margin:22px;color:#1d2430;font-size:13.5px;line-height:1.4}
h1{font-size:20px}h2{font-size:17px;margin-top:28px;border-bottom:2px solid #13294b;padding-bottom:3px}
table{border-collapse:collapse;width:100%;margin:8px 0}th,td{border:1px solid #c9d1dd;padding:6px 8px;vertical-align:top;text-align:left}
th{background:#e9edf3}code{background:#f1f3f6;padding:0 3px;border-radius:3px}
pre.json{background:#0f1720;color:#d7dde6;padding:8px 10px;border-radius:4px;overflow-x:auto;font-size:12px;line-height:1.35;white-space:pre}
pre.json span{display:block}pre.json span.bad{background:#5c1d1d;color:#ffd7d7;font-weight:600}pre.json span.cm{display:inline;color:#7ee787;font-weight:600}
pre.json span.bad span.cm{color:#9cf0a8}details summary{cursor:pointer;color:#13294b;font-weight:600}
td:nth-child(5){min-width:420px}@media print{details{display:block}}"""


def assemble(title, parts, F):
    if F.kind == "md":
        out = []
        for kind, text in parts:
            out.append({"h1": f"# {text}", "h2": f"## {text}", "hr": "---"}.get(kind, text) if kind != "raw" else text)
        return "\n\n".join(out) + "\n"
    body = []
    for kind, text in parts:
        body.append({"h1": f"<h1>{text}</h1>", "h2": f"<h2>{text}</h2>", "hr": "<hr>"}.get(kind, f"<div>{text}</div>"))
    return (f"<!DOCTYPE html><html lang=\"en\"><head><meta charset=\"utf-8\"><title>{html.escape(title)}</title><style>{CSS}</style>"
            "</head><body>\n" + "\n".join(body) + "\n</body></html>\n")


# --- consolidated ----------------------------------------------------------------------------------------
def render_consolidated(rds, run_name, F, root) -> str:
    md_links = F.kind == "md"
    by_id, order = defects_by_id(rds)
    total_tc = sum(rd.counts.get("test_cases", 0) for rd in rds)
    total_td = sum(rd.counts.get("test_data_files", 0) for rd in rds)
    cat = collections.Counter(by_id[k][0][1]["category"] for k in order)
    sev = collections.Counter(by_id[k][0][1]["severity"] for k in order)
    per_br_html, totals = per_br_table(rds, root, md_links)
    dev_all, dev_reasons, dev_def_reasons, n_def = collections.Counter(), collections.Counter(), collections.Counter(), 0
    for rd in rds:
        s, r = rd.dev_status()
        dev_all.update(s)
        dev_reasons.update(r)
        dt = sorted({t for d in rd.reported_defects() for t in d["tcs"]})
        n_def += len(dt)
        dev_def_reasons.update(rd.dev_status(dt)[1])
    title = f"{run_name}: Merged Consolidated Defect Sheet - common + unique confirmed defects ({SPEC_NAME} 2026-5)"
    per_br = " • ".join(f"{F.code(rd.br)} {rd.counts.get('test_cases', 0):,} TC / {rd.counts.get('test_data_files', 0):,} TD" for rd in rds)
    rows = [
        ("Run", f"{F.t(run_name)} - {len(rds)} BRs, each validated separately from only this run's own files"),
        ("Test cases / test data", f"{total_tc:,} TCs across the {len(rds)} BRs; {total_td:,} test data files"),
        ("DEV status of the test cases", dev_status_row(dev_all, dev_reasons, sum(dev_all.values()), dev_def_reasons, n_def, F)),
        ("Specification", F.b(SPEC_NAME) + " - BUYPASS Platform ATL105 Message Format Specifications " + F.b("2026-5") +
         "; every quoted sentence below was found word for word on the cited PDF page"),
        ("Not used", F.t(EXCLUDED_SOURCES)), ("Scope", F.t(SCOPE_STATEMENT)),
        ("How the defects were found", "Deterministic rules on 100% of every BR's test data files and test cases; every failure pattern "
         "AI-reviewed against the cited page; rejected patterns are listed per BR under \"Not defects\" and not counted"),
        ("Result", F.b(f"{len(order)} unique defects") + f" ({cat['TEST_DATA']} test data · {cat['TEST_DESIGN']} test design · "
         f"{cat['BR_SCENARIO']} BR / scenario); High {sev['High']} · Medium {sev['Medium']} · Low {sev['Low']}. A defect that repeats "
         f"in several BRs is listed once here (Scope \"Common - k of {len(rds)} BRs\") and once in every BR sheet where it occurs, so "
         "the per-BR sheets together hold " + F.b(f"{totals['entries']:,} BR-level defect entries") +
         f" ({totals['brs_with']} BRs with defects, {len(rds) - totals['brs_with']} without); {totals['tcs']:,} test cases affected. "
         "See \"Defects per BR\" below"),
        ("Per-BR test cases / test data", per_br),
        ("Per-BR defect sheets", " • ".join(F.link(F.t(rd.br), _rel(root, rd.br_dir / ("Defect_Report.md" if md_links else "Defect_Report.html")))
                                            for rd in rds)),
        ("Signs used in the examples", "❌ = actual value that breaks the rule · ✅ = the value ATL105 2026-5 requires (comment on the same line) · "
         "bold TC = the worked example"),
    ]
    index = ["<table>", "<thead>", "<tr>"] + [TH.format(h) for h in ("#", "Defect", "Defect type", "Severity", "Scope",
                                                                      "Test cases")] + ["</tr>", "</thead>", "<tbody>"]
    for n, k in enumerate(order, 1):
        index.append(consolidated_index_row(n, k, by_id[k], len(rds)))
    index += ["</tbody>", "</table>"]
    parts = [("h1", F.t(title)), ("raw", _kv_table(rows, F)), ("raw", reading_guide(F)), ("raw", gates(F)),
             ("h2", "Defect numbers in this sheet"), ("raw", "\n".join(index)),
             ("h2", "Defects per BR (how the unique defects add up to the per-BR sheets)"),
             ("raw", "Each row is one per-BR defect sheet: its number of defects and, in the order of that sheet "
                     "(Defect 1, 2, ...), the defect numbers used above.\n\n" + per_br_html)]
    for n, k in enumerate(order, 1):
        parts += consolidated_section(n, by_id[k], len(rds), F, root)
    parts.append(("raw", f"Generated by {ENGINE_NAME} {ENGINE_VERSION} · "
                         f"{datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%d %H:%M')} UTC"))
    return assemble(title, parts, F)


def defects_by_id(rds):
    """defect id -> [(ReportData, defect)] in BR order, and the consolidated order (severity, BR count, id)."""
    by_id = collections.OrderedDict()
    for rd in rds:
        for d in rd.reported_defects():
            by_id.setdefault(d["defect_id"], []).append((rd, d))
    order = sorted(by_id, key=lambda k: (SEVERITY_ORDER[by_id[k][0][1]["severity"]], -len(by_id[k]), k))
    return by_id, order


def consolidated_index_row(n, k, entries, n_brs):
    d0 = entries[0][1]
    scope = f"Common - {len(entries)} of {n_brs} BRs" if len(entries) > 1 else f"Unique - {entries[0][0].br}"
    return (f"<tr><td>{n}</td><td><code>{k}</code> {HT.t(d0['headline'])}</td><td>{CATEGORY_LABELS[d0['category']]}</td>"
            f"<td>{d0['severity']}</td><td>{HT.t(scope)}</td><td>{sum(len(d['tcs']) for _, d in entries):,}</td></tr>")


def consolidated_section(n, entries, n_brs, F, root):
    """Parts of one consolidated defect section numbered n: heading and the 5-column table over all its BRs."""
    md_links = F.kind == "md"
    rd0, d0 = max(entries, key=lambda x: len(x[1]["tcs"]))
    lines = []
    for rd, d in sorted(entries, key=lambda x: x[0].br):
        ex = rd.example_for(d).get("tc_id") if rd is rd0 else None
        ids = tc_ranges(d["tcs"])
        if ex:
            ids = ids.replace(ex, F.b(ex), 1) if ex in ids else F.b(ex) + ", " + ids
        lines.append(f"• {F.code(rd.br)} - {len(d['tcs']):,} TC / {len(d['files']):,} TD: {ids} "
                     f"({F.link('BR sheet', _rel(root, rd.br_dir / ('Defect_Report.md' if md_links else 'Defect_Report.html')))})")
    scope = f"{len(entries)} of {n_brs} BRs" if len(entries) > 1 else f"Unique - {rd0.br}"
    dev_k = collections.Counter()
    for rd, d in entries:
        dev_k.update(rd.dev_status(d["tcs"])[1])
    tc_col = (F.b(f"{scope}; {sum(len(d['tcs']) for _, d in entries):,} test cases (names in each BR sheet):") + "<br>"
              + F.b("DEV status of these test cases:") + " " + (dev_counts(dev_k, F) or "none") + "<br>" + "<br>".join(lines))
    head = "<table>\n<thead>\n<tr>\n" + "\n".join(TH.format(h) for h in ("S.No", "Test cases / test data included", "Defect type",
                                                                           "Description", "Example test data")) + "\n</tr>\n</thead>\n<tbody>\n<tr>\n"
    cells = [_cell(str(n), F), _cell(tc_col, F), _cell(type_cell(rd0, d0, F), F), _cell(description_cell(rd0, d0, F, False), F),
             _cell(F.b(f"BR {F.code(rd0.br)}") + "<br>" + example_cell(rd0, d0, F, False), F)]
    return [("hr", None), ("h2", f"Defect {n}: {F.t(d0['headline'])}"), ("raw", head + "\n".join(cells) + "\n</tr>\n</tbody>\n</table>")]


def per_br_table(rds, root, md_links):
    """One row per BR sheet (defect count + its D-numbers in sheet order); the total row is the sum of the BR sheets."""
    rows = ["<table>", "<thead>", "<tr>"] + [TH.format(h) for h in ("#", "BR", "Program", "Defects in the BR sheet",
                                                                     "Defect numbers (Defect 1, 2, ... of the BR sheet)",
                                                                     "Test cases with defects")] + ["</tr>", "</thead>", "<tbody>"]
    totals = {"entries": 0, "brs_with": 0, "tcs": 0, "unique": set()}
    for n, rd in enumerate(sorted(rds, key=lambda r: r.br), 1):
        ds = rd.reported_defects()
        tcs = len({t for d in ds for t in d["tcs"]})
        totals["entries"] += len(ds)
        totals["brs_with"] += bool(ds)
        totals["tcs"] += tcs
        totals["unique"].update(d["defect_id"] for d in ds)
        program = ",".join(((rd.record.get("delivery") or {}).get("selection") or {}).get("program") or [])
        if ds:
            ids = " · ".join(f"{i} <code>{d['defect_id']}</code>" for i, d in enumerate(ds, 1))
        else:
            ids = "No confirmed defect" + ("" if rd.counts.get("test_data_files") else " (this BR has no test data files)")
        href = _rel(root, rd.br_dir / ("Defect_Report.md" if md_links else "Defect_Report.html"))
        rows.append(f"<tr><td>{n}</td><td><a href=\"{html.escape(href)}\">{HT.t(rd.br)}</a></td><td>{HT.t(program)}</td>"
                    f"<td>{len(ds)}</td><td>{ids}</td><td>{tcs:,}</td></tr>")
    rows.append(f"<tr><td></td><td><b>Total ({len(rds)} BRs)</b></td><td></td><td><b>{totals['entries']:,}</b></td>"
                f"<td><b>{len(totals['unique'])} unique defect numbers</b></td><td><b>{totals['tcs']:,}</b></td></tr>")
    rows += ["</tbody>", "</table>"]
    return "\n".join(rows), totals


def _rel(root, target):
    import os
    return os.path.relpath(target, root).replace("\\", "/")
