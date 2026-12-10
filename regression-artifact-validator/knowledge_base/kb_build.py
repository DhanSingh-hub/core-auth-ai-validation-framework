"""Build the ATL105 v2026-5 knowledge base from ATL105_Reference_Compendium.pdf.

Everything in the compendium is stored losslessly (every page, verbatim, with full-text search) and is also indexed by
structure: sections (segments, elements, Appendix I/K tables, code appendices, change notes), the 847 atomic rules with
their change status, segment field tables, code lists, and the spec's own ambiguity flags. The build refuses to finish
if the result is incomplete (page count, rule count per family, contiguous rule numbering, retired rules).
"""

import bisect
import json
import re
import sys
from collections import Counter, defaultdict

from kb_store import (DB_PATH, DEFECT_MAP_PATH, EXPECTED_PAGES, EXPECTED_RULES, EXPECTED_STATUS, FAMILIES, KB_DEFECTS,
                      MSGSPEC_DIR, MSGSPECS, PDF_PATH, PROMPT_PATH, RULE_ID_RE, RULES_JSONL, SOURCE_DIR, SPEC_PIN, SPEC_RELEASE,
                      TEXT_PATH, VALIDATOR_SCRIPT, connect, ensure_schema, jdump, jload, meta, now_iso, set_meta, sha256_file,
                      sha256_text, spec_sq, squash)

BUILDER_VERSION = "1.0"
DOCUMENTED_ELEMENT_GAPS = [9, 10, 19, 60, 67, 68, 69, 70, 71, 110, 167, 181]  # compendium p47 and p209
HEADER_RE = re.compile(r"^BUYPASS ATL105 v2026-5 - Reference Compendium \(field-level rules\)\s*$")
FOOTER_RE = re.compile(r"^BUYPASS ATL105 Reference Compendium \(v2026-5\)\s+\|\s+Page \d+\s*$")
PART_TITLES = [  # (part, line that opens it; dot-leader TOC lines are ignored)
    ("CH12", re.compile(r"^BUYPASS ATL105 \(v2026-5\) – Chapter 12 \"Data Segment Formats\"")),
    ("CH13A", re.compile(r"^BUYPASS ATL105 v2026-5 — Chapter 13 Data Element Descriptions \(Part A")),
    ("CH13B", re.compile(r"^Chapter 13 – Data Element Descriptions \(Part B")),
    ("APPIK", re.compile(r"^BUYPASS ATL105 \(v2026-5\) — Appendix I \(Variable Information\) & Appendix K")),
    ("CODES", re.compile(r"^BUYPASS ATL105 \(v2026-5\) — Code Appendices & Chapters")),
]
PART_NAMES = {
    "TOC": "Title, scope and table of contents",
    "CH12": "Chapter 12 Data Segment Formats (structured notes)",
    "CH13A": "Chapter 13 Data Element Descriptions, Part A (elements 1-106)",
    "CH13B": "Chapter 13 Data Element Descriptions, Part B (elements 107-243)",
    "APPIK": "Appendix I (DE 111 Variable Information) and Appendix K (DE 116/118 Additional Information)",
    "CODES": "Code appendices (C, E, G, H, J, Q, F, D, L, AC, M-W, X, AF) and chapters 3, 6, 7, 9, 14",
}
CHANGES = r"^Changes in v2026-5 \(vs v2025-3\)"
HEADINGS = {  # part -> [(kind, regex)]; the first match on a line opens a new section
    "CH12": [("changes", CHANGES), ("master_table", r"^1\. Master table"), ("general", r"^2\. General segment rules"),
             ("overview", r"^3\. Segment details$"), ("segment", r"^3\.\d+[a-z]? (Segment|Download|Segment numbers)"),
             ("rules", r"^4\. Test-relevant rules")],
    "CH13A": [("changes", CHANGES), ("index", r"^1\. Alphabetical element index"),
              ("overview", r"^2\. Element descriptions"), ("element", r"^No\. \d+ — "),
              ("restrictions", r"^2a\. "), ("anomalies", r"^2b\. "), ("rules", r"^3\. Test-relevant rules")],
    "CH13B": [("changes", CHANGES), ("element", r"^Elements? \d+(–\d+)? (\(second entry\) )?– "),
              ("anomalies", r"^Gaps / extraction observations"), ("rules", r"^Test-relevant rules$")],
    "APPIK": [("changes", CHANGES), ("master_list", r"^[12]\. Appendix [IK] — Master list"),
              ("overview", r"^[34]\. Appendix [IK] — Detailed layouts"),
              ("info_table", r"^[IK]-\d{3} .*\(p[IK]-[^)]*\)( \((new|updated) v2026-5\))?\s*$"),
              ("overview", r"^5\. Test-relevant rules"), ("rules", r"^5\.[12] Appendix [IK] "),
              ("anomalies", r"^6\. Hard-to-read")],
    "CODES": [("changes", CHANGES),
              ("rules", r"^10\. Test-relevant rules"),
              ("appendix", r"^(\d{1,2}[a-d]?|\d\.\d)\.? (Appendix|Appendices|Chapters?|Card Type codes|Decline codes|Declined)")],
}
RULE_SECTION_FAMILY = {  # (part, heading prefix) -> rule family
    ("CH12", "4. Test-relevant rules"): "SEG-RULE", ("CH13A", "3. Test-relevant rules"): "ELEM-A-RULE",
    ("CH13B", "Test-relevant rules"): "ELEM-B-RULE", ("APPIK", "5.1 Appendix I"): "VARINFO-RULE",
    ("APPIK", "5.2 Appendix K"): "ADDINFO-RULE", ("CODES", "10. Test-relevant rules"): "CODE-RULE",
}
RULE_TABLE_HEADER = re.compile(r"^(ID (Condition|—)|Format: ID)")
STATUS_RE = re.compile(r"\s*\((new|updated) v2026-5\)")
RETIRED_RE = re.compile(r"^RETIRED in v2026-5:\s*")
TOK = (r"p?(?:\d{1,2}|[A-Z]{1,2})-\d+(?:/\d+)?(?:\s*(?:…|\.{2,3}|–|-)\s*(?:p?(?:\d{1,2}|[A-Z]{1,2})-)?\d+)?"
       r"(?:\s*fn\s*\d+(?:\s*[–-]\s*\d+)?)?")
REFS_ONLY = re.compile(rf"\(?\s*{TOK}(?:\s*[,;]?\s*{TOK})*\s*\)?")
REF_START = re.compile(r"\(?\bp(?:\d{1,2}|[A-Z]{1,2})-\d")
WRAP_FIX = re.compile(r"(\bp?(?:\d{1,2}|[A-Z]{1,2})-)\s+(?=\d)")
FLAG_RE = re.compile(r"\[(extraction unclear|extraction note|SPEC NOTE|sic|spec inconsistency)[^\]]*\]|\(derived\)")


# ---------------------------------------------------------------------------------------------------------- extraction
def extract_pages(pdf):
    """-> [raw page text]. pypdf first (clean reading order for this Word-generated PDF), pdfplumber as fallback."""
    try:
        import pypdf
        reader = pypdf.PdfReader(str(pdf))
        return [p.extract_text() or "" for p in reader.pages], f"pypdf {pypdf.__version__}"
    except ImportError:
        import pdfplumber
        with pdfplumber.open(str(pdf)) as doc:
            return [p.extract_text() or "" for p in doc.pages], f"pdfplumber {pdfplumber.__version__}"


def clean_lines(raw):
    return [ln.rstrip() for ln in raw.splitlines() if not HEADER_RE.match(ln.strip()) and not FOOTER_RE.match(ln.strip())]


def assign_parts(pages):
    """Part of every page, from the part title lines (each must be found exactly once, in order)."""
    starts = {}
    for no, lines in pages.items():
        for ln in lines:
            if "....." in ln:
                continue
            for part, rx in PART_TITLES:
                if rx.match(ln.strip()) and part not in starts:
                    starts[part] = no
    missing = [p for p, _ in PART_TITLES if p not in starts]
    if missing:
        sys.exit(f"Compendium layout changed - part titles not found: {missing}")
    order = sorted(starts.items(), key=lambda kv: kv[1])
    if [p for p, _ in order] != [p for p, _ in PART_TITLES]:
        sys.exit(f"Compendium parts out of order: {order}")
    part_of = {}
    for no in pages:
        part_of[no] = "TOC"
        for part, start in order:
            if no >= start:
                part_of[no] = part
    return part_of, starts


# ---------------------------------------------------------------------------------------------------------- sections
def split_sections(pages, part_of):
    """-> [section dict]: walk every clean line; a heading of the page's part opens a new section."""
    compiled = {p: [(k, re.compile(rx)) for k, rx in hs] for p, hs in HEADINGS.items()}
    sections, cur = [], None

    def open_section(part, kind, heading, no):
        sec = dict(part=part, kind=kind, heading=heading, page_start=no, page_end=no, lines=[])
        sections.append(sec)
        return sec

    for no in sorted(pages):
        part = part_of[no]
        for ln in pages[no]:
            s = ln.strip()
            if "....." not in s and any(rx.match(s) for _, rx in PART_TITLES):
                cur = open_section(part, "part_intro", s, no)
                continue
            kind = None
            if part != "TOC" and "....." not in s:
                kind = next((k for k, rx in compiled[part] if rx.match(s)), None)
            if kind:
                cur = open_section(part, kind, s, no)
                continue
            if cur is None or cur["part"] != part:
                cur = open_section(part, "toc" if part == "TOC" else "part_intro", PART_NAMES[part], no)
            cur["page_end"] = no
            cur["lines"].append((no, ln))
    for sec in sections:
        sec["text"] = "\n".join(ln for _, ln in sec["lines"]).strip()
        sec["spec_refs"] = spec_refs_of_heading(sec["heading"])
        sec["key"] = section_key(sec)
    return sections


def spec_refs_of_heading(heading):
    m = re.search(r"\((p[^()]*?)\)(?: \((?:new|updated) v2026-5\))?\s*$", heading)
    return m.group(1) if m else None


def section_key(sec):
    h, kind = sec["heading"], sec["kind"]
    if kind == "segment":
        m = re.match(r"^3\.\d+[a-z]? Segment (\d{3}) ", h)
        return m.group(1) if m else ("DL" if "DL1" in h else None)
    if kind == "element":
        m = re.match(r"^(?:No\.|Elements?) (\d+)(?:–(\d+))?( \(second entry\))?", h)
        if not m:
            return None
        return f"{m.group(1)}-{m.group(2)}" if m.group(2) else m.group(1) + ("b" if m.group(3) else "")
    if kind == "info_table":
        return h[:5]
    if kind == "appendix":
        m = re.match(r"^(\d{1,2}[a-d]?|\d\.\d)\.? ", h)
        return m.group(1) if m else None
    if kind == "rules":
        return next((fam for (part, pre), fam in RULE_SECTION_FAMILY.items() if part == sec["part"] and h.startswith(pre)), None)
    return None


# ---------------------------------------------------------------------------------------------------------- rules
def fix_wraps(text):
    text = re.sub(r"\b(v\d{4}-)\s+(?=\d)", r"\1", re.sub(r"\s+", " ", text))
    return WRAP_FIX.sub(r"\1", text).strip()


def split_refs(body):
    """-> (text without the trailing spec page references, [refs])."""
    for m in REF_START.finditer(body):
        tail = body[m.start():].strip().rstrip(".")
        if REFS_ONLY.fullmatch(tail):
            refs = [fix_wraps(t.group(0)) for t in re.finditer(TOK, tail.strip("() "))]
            return body[:m.start()].rstrip(" ,;("), [r for r in refs if r]
    return body, []


def parse_rules(sections):
    rules, problems = [], []
    for sec in sections:
        if sec["kind"] != "rules":
            continue
        fam = sec["key"]
        if not fam:
            problems.append(f"rule section without family: {sec['heading']}")
            continue
        cur = None
        for no, ln in sec["lines"]:
            s = ln.strip()
            if not s or RULE_TABLE_HEADER.match(s):
                continue
            m = re.match(rf"^(?:•\s*)?({re.escape(fam)}-(\d{{3}}))\b\s*[–—-]?\s*(.*)$", s)
            if m:
                cur = dict(rule_id=m.group(1), family=fam, num=int(m.group(2)), page=no, parts=[m.group(3)])
                rules.append(cur)
            elif cur is not None:
                cur["parts"].append(s)
            else:
                problems.append(f"{fam}: text before the first rule on p{no}: {s[:80]}")
    out = []
    for r in rules:
        text = fix_wraps(" ".join(r["parts"]))
        retired = bool(RETIRED_RE.match(text))
        statuses = STATUS_RE.findall(text)
        status = "retired" if retired else ("updated" if "updated" in statuses else "new" if "new" in statuses else "unchanged")
        body = STATUS_RE.sub("", RETIRED_RE.sub("", text)).strip()
        body, refs = split_refs(body)
        sep = " -> " if r["family"] == "SEG-RULE" else " → "
        cond, exp = (body.split(sep, 1) + [None])[:2] if sep in body else (None, None)
        out.append(dict(rule_id=r["rule_id"], family=r["family"], num=r["num"], text=text, body=body,
                        condition=cond.strip() if cond else None, expected=exp.strip() if exp else None,
                        spec_refs=refs, compendium_page=r["page"], change_status=status, is_retired=int(retired)))
        if not refs:
            problems.append(f"{r['rule_id']}: no spec page reference found")
    return out, problems


SEG_RX = re.compile(r"\b(?:Seg(?:ment)?s?|DS|Data Segment(?: No\.)?)\s*((?:\d{3}|DL[1-8])(?:\s*(?:,|/|and|&|or)\s*(?:\d{3}|DL[1-8]))*)\b")
UNIT = r"(?!\d|\s*(?:-?byte|bytes|char|chars|characters|digit|digits|positions?)\b)"
ELEM_RX = re.compile(rf"\b(?:Elem(?:ent)?s?|El\.|DE|No\.|Data Element(?: No\.)?)\s*(\d{{1,3}}{UNIT}(?:\s*(?:,|/|and|&)\s*\d{{1,3}}{UNIT})*)")
NAMED_ELEM_RX = re.compile(r"^[A-Z][^()]{2,80}?\((\d{1,3})\)")
APP_RX = re.compile(r"\bApp(?:endix|\.)?\s+([A-Z]{1,2})\b")


def rule_links(rule, element_names=()):
    text, fam = rule["text"], rule["family"]
    links = set()
    for m in SEG_RX.finditer(text):
        for n in re.findall(r"\d{3}|DL[1-8]", m.group(1)):
            links.add(("segment", n))
    for m in ELEM_RX.finditer(text):
        for n in re.findall(r"\d{1,3}", m.group(1)):
            if 1 <= int(n) <= 243:
                links.add(("element", str(int(n))))
    if fam in ("ELEM-A-RULE", "ELEM-B-RULE"):
        m = NAMED_ELEM_RX.match(rule["body"])
        if m and 1 <= int(m.group(1)) <= 243:
            links.add(("element", str(int(m.group(1)))))
    for no, rx in element_names:
        if rx.search(text):
            links.add(("element", no))
    for m in re.finditer(r"\b([IK])-(\d{3})\b", text):
        links.add(("info_table", f"{m.group(1)}-{m.group(2)}"))
    own = {"VARINFO-RULE": "I", "ADDINFO-RULE": "K"}.get(fam)
    if own is None and re.search(r"\b(?:Seg(?:ment)? 111|DE 111|El(?:ement|\.)? 113)\b", text):
        own = "I"
    if own:
        for m in re.finditer(r"\bTables? (\d{3})\b", text):
            links.add(("info_table", f"{own}-{m.group(1)}"))
    for m in APP_RX.finditer(text):
        links.add(("appendix", m.group(1)))
    for ref in rule["spec_refs"]:
        links.add(("spec_ref", ref.split()[0]))
    return sorted(links)


# ---------------------------------------------------------------------------------------------------------- entities
FIELD_ROW = re.compile(r"^(\d{1,2}|—|–|-)\s+(\d{1,3}|—|–|-)\s+(.+?)\s+(\d[\d,]*(?:/\d+)?|Var\.?|Variable|var)\s+(R|O|C|R/C|C/R)\b\s*(.*)$")


def segment_entities(sections):
    segs, fields = [], []
    for sec in sections:
        if sec["kind"] != "segment" or not sec["key"] or not sec["key"].isdigit():
            continue
        m = re.match(r"^3\.\d+[a-z]? Segment (\d{3}) – (.+?)(?: \(p12-[^)]*\))?(?: \((?:new|updated) v2026-5\))?$", sec["heading"])
        name = m.group(2) if m else sec["heading"]
        direction = next((s.split(":", 1)[1].strip() for _, s in sec["lines"] if s.strip().startswith("• Direction:")), None)
        maxlen = next((s.split(":", 1)[1].strip() for _, s in sec["lines"] if s.strip().startswith("• Max length:")), None)
        segs.append(dict(seg_no=sec["key"], name=name, heading=sec["heading"], spec_refs=sec["spec_refs"], direction=direction,
                         max_length=maxlen, compendium_page=sec["page_start"], section=sec))
        in_table, seq = False, 0
        for no, ln in sec["lines"]:
            s = ln.strip()
            if re.match(r"^F#\s", s):
                in_table = True
                continue
            if not in_table:
                continue
            fm = FIELD_ROW.match(s)
            if fm:
                seq += 1
                fields.append(dict(seg_no=sec["key"], seq=seq, field_no=fm.group(1), element_no=fm.group(2),
                                   name=fm.group(3), length=fm.group(4), roc=fm.group(5), description=fm.group(6) or None,
                                   compendium_page=no))
            elif s.startswith("•") or re.match(r"^[A-Z][a-z]+ [a-z].*:$", s):
                in_table = False
            elif fields and fields[-1]["seg_no"] == sec["key"] and seq:
                fields[-1]["description"] = ((fields[-1]["description"] or "") + " " + s).strip()
    return segs, fields


FORMAT_LINE = re.compile(r"^• (?:(?:Format|Char(?:acter)?\.? type)\b|(?:A|N|AN|ANS|ANSB|ANB|SN|S|B|NS|H|HEX)\b\s*[,;:])")


def element_entities(sections):
    out = []
    for sec in sections:
        if sec["kind"] != "element" or not sec["key"]:
            continue
        m = re.match(r"^(?:No\. \d+ — |Elements? \d+(?:–\d+)? (?:\(second entry\) )?– )(.+?)(?: \(p13-[^)]*\))?"
                     r"(?: \((?:new|updated) v2026-5\))?$", sec["heading"])
        name = m.group(1) if m else sec["heading"]
        fmt = next((s.strip()[2:].strip() for _, s in sec["lines"] if FORMAT_LINE.match(s.strip())), None)
        nos = [sec["key"]]
        if re.fullmatch(r"\d+-\d+", sec["key"]):
            a, b = (int(x) for x in sec["key"].split("-"))
            nos, name = [str(n) for n in range(a, b + 1)], f"{name} (one description for elements {a}-{b})"
        for no in nos:
            out.append(dict(element_no=no, name=name, heading=sec["heading"], spec_refs=sec["spec_refs"], format=fmt,
                            part=sec["part"], compendium_page=sec["page_start"], section=sec))
    return out


def info_table_entities(sections):
    out = []
    for sec in sections:
        if sec["kind"] != "info_table":
            continue
        m = re.match(r"^([IK])-(\d{3}) (.+?) \((p[IK]-[^)]*)\)", sec["heading"])
        out.append(dict(table_key=f"{m.group(1)}-{m.group(2)}", appendix=m.group(1), table_id=m.group(2), name=m.group(3),
                        heading=sec["heading"], spec_refs=m.group(4), compendium_page=sec["page_start"], section=sec))
    return out


def code_values(sections):
    """Code lists of the code appendices that have a regular 'code description' layout."""
    out = []

    def add(code_set, code, desc, page):
        out.append(dict(code_set=code_set, code=code.strip(), description=re.sub(r"\s+", " ", desc).strip(), compendium_page=page))

    for sec in sections:
        if sec["part"] != "CODES" or sec["kind"] != "appendix":
            continue
        key, lines = sec["key"], sec["lines"]
        if key == "1":  # Appendix C authorizer codes
            on = False
            for no, ln in lines:
                s = ln.strip()
                if s.startswith("Code Authorizer Name"):
                    on = True
                    continue
                m = re.match(r"^(\d{2}) (.+)$", s)
                if on and m:
                    add("C", m.group(1), m.group(2), no)
        elif key in ("2a", "2b", "2c"):  # Appendix E card types
            note = False  # a note paragraph under a table, wrapped lines included, is not part of the last code's description
            for no, ln in lines:
                s = ln.strip()
                m = re.match(r"^(\d{3}) (.+)$", s)
                if m:
                    add(f"E-{key}", m.group(1), m.group(2), no)
                    note = False
                elif s.startswith(("Conoco", "A valid", "Sent by")):
                    note = True
                elif s and not note and not s.startswith("Code ") and out and out[-1]["code_set"] == f"E-{key}":
                    out[-1]["description"] += " " + s
        elif key == "3":  # Appendix G transaction types
            on = False
            for no, ln in lines:
                s = ln.strip()
                if s.startswith("Code Transaction Type"):
                    on = True
                    continue
                if s.startswith("Codes not defined"):
                    add("G", "(undefined)", s, no)
                    on = False
                    continue
                m = re.match(r"^([0-9A-Z]) (.+)$", s)
                if on and m:
                    add("G", m.group(1), m.group(2), no)
                elif on and s and out and out[-1]["code_set"] == "G":
                    out[-1]["description"] += " " + s
        elif key in ("4a", "4b", "4c", "4d"):  # Appendix H decline codes
            for no, ln in lines:
                s = ln.strip()
                m = re.match(r"^(\S{2}) (\S+) (.+)$", s)
                if m and not s.startswith(("Fast Code", "Expected", "Related")):
                    add("H", m.group(1), f"{m.group(2)} | {m.group(3)}", no)
        elif key == "5a":  # Appendix J POS entry mode
            mode = None
            for no, ln in lines:
                s = ln.strip()
                if s.startswith("PAN Entry Mode (pos. 1–2)"):
                    mode = "J-PAN"
                    continue
                if s.startswith("Terminal PIN Entry Capability Mode"):
                    mode = "J-PIN"
                    continue
                if s.startswith(("Footnotes", "Hierarchy")):
                    mode = None
                    continue
                m = re.match(r"^(\d{1,2})(?:\s*[¹²³])? (.+)$", s)
                if mode and m and not s.startswith("Code"):
                    add(mode, m.group(1), m.group(2), no)
        elif key == "5b":  # Appendix Q terminal type (pos 9-10)
            on = False
            for no, ln in lines:
                s = ln.strip()
                if s.startswith("Terminal Type, pos 9–10"):
                    on = True
                    continue
                if s.startswith("ISO examples"):
                    on = False
                m = re.match(r"^(\d{2}) (.+)$", s)
                if on and m:
                    add("Q-TT", m.group(1), m.group(2), no)
        elif key == "6":  # Appendix F product codes (prose lists "NNN Name; NNN Name" that run over several pages)
            parts, starts, pos = [], [], 0
            for no, ln in lines:
                starts.append(pos)
                parts.append(ln.strip())
                pos += len(ln.strip()) + 1
            text = " ".join(parts)
            for m in re.finditer(r"(?<![\d.\-–])(\d{3}) ([^;•]+?)(?=; \d{3} |\. •|; •|•|$)", text):
                desc = m.group(2).strip().rstrip(".")
                if 2 <= len(desc) <= 120 and not re.match(r"^(Unused|–|-)", desc):
                    add("F", m.group(1), desc, lines[bisect.bisect_right(starts, m.start()) - 1][0])
    seen, uniq = set(), []
    for c in out:
        k = (c["code_set"], c["code"], c["description"])
        if k not in seen:
            seen.add(k)
            uniq.append(c)
    return uniq


def spec_flags(pages):
    out = []
    for no, lines in pages.items():
        text = "\n".join(lines)
        for m in FLAG_RE.finditer(text):
            a, b = max(0, m.start() - 160), min(len(text), m.end() + 160)
            out.append(dict(flag=m.group(1) or "derived", page=no, context=re.sub(r"\s+", " ", text[a:b]).strip()))
    return out


# ---------------------------------------------------------------------------------------------------------- taxonomy
def load_defect_types():
    """Defect taxonomy of the existing ATL105 validator (validate-run-and-build-manual-validation.py), if importable."""
    try:
        import importlib.util
        saved = sys.argv
        sys.argv = ["kb_build"]
        spec = importlib.util.spec_from_file_location("atl105_validator", VALIDATOR_SCRIPT)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        sys.argv = saved
    except Exception as exc:  # noqa: BLE001 - the KB is still useful without the taxonomy
        print(f"WARNING: defect taxonomy not loaded from {VALIDATOR_SCRIPT.name}: {exc}")
        return []
    rows = []
    for did, d in list(mod.DEFECTS.items()) + [(k, v) for k, v in KB_DEFECTS.items() if k not in mod.DEFECTS]:
        label, effect = mod.CATS.get(d["cat"], (d["cat"], None))
        rows.append(dict(defect_id=did, category=d["cat"], category_label=label, verdict_effect=effect, title=d["title"],
                         check_how=d.get("check"), fix=d.get("fix"),
                         source=VALIDATOR_SCRIPT.name if did in mod.DEFECTS else "knowledge_base (declared stand-ins)"))
    return rows


def load_defect_map(rules):
    """-> ({defect_id: entry}, [errors]). Every rule id of the curated map must be a live rule of this compendium."""
    if not DEFECT_MAP_PATH.exists():
        return {}, []
    data = json.loads(DEFECT_MAP_PATH.read_text(encoding="utf-8"))
    by_id = {r["rule_id"]: r for r in rules}
    errors = []
    for did, entry in data.items():
        if did.startswith("_"):
            continue
        ids = entry.get("basis", []) + entry.get("related", []) + [i for v in entry.get("label_rules", {}).values() for i in v]
        for rid in ids:
            if rid not in by_id:
                errors.append(f"{DEFECT_MAP_PATH.name}: {did} cites {rid}, which is not a compendium rule")
            elif by_id[rid]["is_retired"]:
                errors.append(f"{DEFECT_MAP_PATH.name}: {did} cites {rid}, which is RETIRED in v{SPEC_RELEASE}")
    return {k: v for k, v in data.items() if not k.startswith("_")}, errors


def load_guardrails():
    """Guardrails are maintained in one place - the fixed validation prompt - as lines '- **G-NN** text'."""
    if not PROMPT_PATH.exists():
        print(f"WARNING: prompt file not found ({PROMPT_PATH.name}); guardrail table left empty")
        return []
    rows = []
    for m in re.finditer(r"^- \*\*(G-\d{2})\*\*\s+(.+)$", PROMPT_PATH.read_text(encoding="utf-8"), re.M):
        rows.append(dict(id=m.group(1), text=m.group(2).strip(), source=PROMPT_PATH.name))
    return rows


# ---------------------------------------------------------------------------------------------------------- message format PDFs
SPEC_LABEL = re.compile(r"Specification Release Version:\s*(\S+)\s+([A-Z][a-z]+ \d{1,2}, \d{4})\s+(Appendix [A-Z]+-\d+|\d+-\d+)")
ELEMENT_HEAD = re.compile(r"Number:\s*(\d+)\s+Name:\s*([^\n]+)")
SEGMENT_HEAD = re.compile(r"(?m)^\s*(12\.\d+)\s+([A-Z][^\n]*?)\s*$")
TABLE_HEAD = re.compile(r"Table ID\s+\w{1,3}\s+Fixed [Vv]alue\s*:?\s*(\d{3})")
# at least this many definitions per kind (compendium: 42 segments, 79 Appendix I tables; a few are new in later releases)
MSGSPEC_MIN_ANCHORS = {"element": 200, "segment": 35, "table": 75}


def seg_key(name):
    """'Moneris Day End Batch Balance (Request) Segment' and the compendium's 'Moneris Day End Batch Balance (Request)'
    give the same key; so does a heading that wraps before 'Segment'."""
    return re.sub(r"segment$", "", spec_sq(name))


def ingest_msgspecs(con):
    """Store every page of the ATL105 Message Format Specifications PDFs (MSGSPECS) verbatim with its printed page label
    (page footer), and where each element (Chapter 13 'Number: N Name: ...'), segment (12.x heading) and Appendix I table
    ('Table ID ... Fixed value: NNN') is defined. -> {release: page count}; a PDF that is not there is skipped."""
    seg_no = {seg_key(r["name"]): r["seg_no"] for r in con.execute("SELECT seg_no, name FROM segment")}
    tab_name = {r["table_id"]: r["name"] for r in con.execute("SELECT table_id, name FROM info_table WHERE appendix = 'I'")}
    el_name = {r["element_no"]: r["name"] for r in con.execute("SELECT element_no, name FROM element")}
    done = {}
    for rel, (fname, _) in MSGSPECS.items():
        pdf = MSGSPEC_DIR / fname
        if not pdf.exists():
            continue
        raws, extractor = extract_pages(pdf)
        anchors, versions = {}, Counter()
        for no, raw in enumerate(raws, 1):
            flat = re.sub(r"\s+", " ", raw)
            m = SPEC_LABEL.search(flat)
            printed = m.group(3) if m else None
            body = flat
            if m:  # the running header (title, release, date, printed page) is not part of the page's text
                versions[(m.group(1), m.group(2))] += 1
                start = flat.rfind("BUYPASS", 0, m.start())
                start = start if 0 <= start and m.start() - start < 200 else m.start()
                body = flat[:start] + " " + flat[m.end():]
            con.execute("INSERT INTO msgspec_page(release, page, printed, text, sq) VALUES (?,?,?,?,?)",
                        (rel, no, printed, raw, spec_sq(body)))
            if (printed or "").startswith("13-"):
                for e in ELEMENT_HEAD.finditer(raw):
                    no_ = str(int(e.group(1)))
                    anchors.setdefault(("element", no_), (el_name.get(no_) or e.group(2).strip(), no, printed))
            elif (printed or "").startswith("12-"):
                for s in SEGMENT_HEAD.finditer(raw):
                    if "...." not in s.group(2) and seg_key(s.group(2)) in seg_no:
                        anchors.setdefault(("segment", seg_no[seg_key(s.group(2))]), (f"{s.group(1)} {s.group(2)}", no, printed))
            elif (printed or "").startswith("Appendix I-"):
                for t in TABLE_HEAD.finditer(flat):
                    anchors.setdefault(("table", t.group(1)), (tab_name.get(t.group(1), f"Table {t.group(1)}"), no, printed))
        con.executemany("INSERT INTO msgspec_anchor(release, kind, key, name, page, printed) VALUES (?,?,?,?,?,?)",
                        [(rel, kind, key, name, no, printed) for (kind, key), (name, no, printed) in anchors.items()])
        (version, date), _ = versions.most_common(1)[0] if versions else (("?", "?"), 0)
        set_meta(con, f"msgspec_{rel}", {"pdf": fname, "sha256": sha256_file(pdf), "pages": len(raws), "version": version,
                                         "date": date, "extractor": extractor})
        done[rel] = len(raws)
    return done


def verify_msgspecs(con, errors, info):
    """Every message format PDF found at build: complete, its footers name its release, its anchors are on their page, and
    the PDF has not changed since (a changed PDF needs a rebuild, or page numbers in the sheets could be wrong)."""
    info["msgspec"] = {}
    for rel, (fname, expected) in MSGSPECS.items():
        m = jload(meta(con, f"msgspec_{rel}"), None)
        if not m:
            if (MSGSPEC_DIR / fname).exists():
                errors.append(f"ATL105 {rel} PDF is in {MSGSPEC_DIR.name} but not in the knowledge base - run 'build'")
            continue
        n = con.execute("SELECT COUNT(*) n, SUM(printed IS NOT NULL) lab, MIN(LENGTH(sq)) mn FROM msgspec_page WHERE release = ?",
                        (rel,)).fetchone()
        kinds = dict(con.execute("SELECT kind, COUNT(*) FROM msgspec_anchor WHERE release = ? GROUP BY kind", (rel,)).fetchall())
        info["msgspec"][rel] = dict(pages=n["n"], printed=n["lab"], anchors=kinds, version=m.get("version"), date=m.get("date"))
        if n["n"] != expected or m.get("pages") != expected:
            errors.append(f"ATL105 {rel}: {n['n']} pages stored, {expected} expected")
        if m.get("version") != rel:
            errors.append(f"ATL105 {rel}: page footers name release {m.get('version')}")
        if (n["lab"] or 0) < 0.9 * expected:
            errors.append(f"ATL105 {rel}: only {n['lab']} of {expected} pages have a printed page label")
        for kind, least in MSGSPEC_MIN_ANCHORS.items():
            if kinds.get(kind, 0) < least:
                errors.append(f"ATL105 {rel}: only {kinds.get(kind, 0)} {kind} definitions found ({least} expected at least)")
        wrong = []
        for a in con.execute("SELECT a.kind, a.key, a.name, a.page, p.sq FROM msgspec_anchor a JOIN msgspec_page p ON "
                             "p.release = a.release AND p.page = a.page WHERE a.release = ?", (rel,)):
            mark = {"element": f"number{a['key']}name", "table": f"fixedvalue{a['key']}"}.get(a["kind"]) or spec_sq(a["name"])
            if mark not in a["sq"]:
                wrong.append(f"{a['kind']} {a['key']} p.{a['page']}")
        if wrong:
            errors.append(f"ATL105 {rel}: definitions not on their recorded page: {wrong[:10]}")
        pdf = MSGSPEC_DIR / fname
        if pdf.exists() and sha256_file(pdf) != m.get("sha256"):
            errors.append(f"ATL105 {rel}: {fname} changed since the knowledge base was built - run 'build'")
        if m.get("sha256") != SPEC_PIN["pdf"]["sha256"]:
            errors.append(f"ATL105 {rel}: the stored PDF is not the one pinned in atl105-spec-version.json")
    stale = [r[0] for r in con.execute("SELECT DISTINCT release FROM msgspec_page") if r[0] not in MSGSPECS]
    if stale:
        errors.append(f"the knowledge base still stores retired ATL105 release(s) {', '.join(stale)} - run 'build'")


# ---------------------------------------------------------------------------------------------------------- build
def build(pdf=PDF_PATH, db=DB_PATH, quiet=False):
    if not pdf.exists():
        sys.exit(f"Compendium PDF not found: {pdf}")
    pdf_sha = sha256_file(pdf)
    raws, extractor = extract_pages(pdf)
    pages = {i: clean_lines(r) for i, r in enumerate(raws, 1)}
    part_of, starts = assign_parts(pages)
    sections = split_sections(pages, part_of)
    rules, rule_problems = parse_rules(sections)
    segs, fields = segment_entities(sections)
    elements = element_entities(sections)
    tables = info_table_entities(sections)
    codes = code_values(sections)
    flags = spec_flags(pages)
    defects = load_defect_types()
    defect_map, map_errors = load_defect_map(rules)
    guardrails = load_guardrails()
    element_names = [(e["element_no"], re.compile(rf"\b{re.escape(e['name'])}\b")) for e in elements
                     if " " in e["name"] and len(e["name"]) >= 10 and "(" not in e["name"]]

    SOURCE_DIR.mkdir(parents=True, exist_ok=True)
    TEXT_PATH.write_text(
        f"# BUYPASS ATL105 v{SPEC_RELEASE} Reference Compendium - text of {pdf.name} (sha256 {pdf_sha}), extracted with "
        f"{extractor}; page header/footer removed. Cite as 'compendium p.N'.\n"
        + "".join(f"\n--- PAGE {no} ---\n" + "\n".join(pages[no]) + "\n" for no in sorted(pages)), encoding="utf-8")
    with open(RULES_JSONL, "w", encoding="utf-8", newline="\n") as fh:
        for r in rules:
            fh.write(json.dumps(r, ensure_ascii=False) + "\n")

    tmp = db.with_suffix(".building.db")
    if tmp.exists():
        tmp.unlink()
    with connect(tmp, must_exist=False) as con:
        ensure_schema(con)
        for no in sorted(pages):
            text = "\n".join(pages[no]).strip()
            con.execute("INSERT INTO spec_page(page, part, text, raw_text, char_count, sha256) VALUES (?,?,?,?,?,?)",
                        (no, part_of[no], text, raws[no - 1], len(text), sha256_text(text)))
        for sec in sections:
            cur = con.execute("INSERT INTO spec_section(part, kind, key, heading, spec_refs, page_start, page_end, text) "
                              "VALUES (?,?,?,?,?,?,?,?)", (sec["part"], sec["kind"], sec["key"], sec["heading"],
                                                         sec["spec_refs"], sec["page_start"], sec["page_end"], sec["text"]))
            sec["id"] = cur.lastrowid
        for r in rules:
            con.execute("INSERT INTO spec_rule(rule_id, family, num, text, body, condition, expected, spec_refs, "
                        "compendium_page, change_status, is_retired) VALUES (?,?,?,?,?,?,?,?,?,?,?)",
                        (r["rule_id"], r["family"], r["num"], r["text"], r["body"], r["condition"], r["expected"],
                         jdump(r["spec_refs"]), r["compendium_page"], r["change_status"], r["is_retired"]))
            con.executemany("INSERT OR IGNORE INTO spec_rule_link(rule_id, link_type, link_key) VALUES (?,?,?)",
                            [(r["rule_id"], t, k) for t, k in rule_links(r, element_names)])
        for s in segs:
            con.execute("INSERT OR REPLACE INTO segment VALUES (?,?,?,?,?,?,?,?)",
                        (s["seg_no"], s["name"], s["heading"], s["spec_refs"], s["direction"], s["max_length"],
                         s["compendium_page"], s["section"]["id"]))
        con.executemany("INSERT OR REPLACE INTO segment_field VALUES (?,?,?,?,?,?,?,?,?)",
                        [(f["seg_no"], f["seq"], f["field_no"], f["element_no"], f["name"], f["length"], f["roc"],
                          f["description"], f["compendium_page"]) for f in fields])
        for e in elements:
            con.execute("INSERT OR REPLACE INTO element VALUES (?,?,?,?,?,?,?,?)",
                        (e["element_no"], e["name"], e["heading"], e["spec_refs"], e["format"], e["part"],
                         e["compendium_page"], e["section"]["id"]))
        for t in tables:
            con.execute("INSERT OR REPLACE INTO info_table VALUES (?,?,?,?,?,?,?,?)",
                        (t["table_key"], t["appendix"], t["table_id"], t["name"], t["heading"], t["spec_refs"],
                         t["compendium_page"], t["section"]["id"]))
        con.executemany("INSERT OR IGNORE INTO code_value VALUES (?,?,?,?)",
                        [(c["code_set"], c["code"], c["description"], c["compendium_page"]) for c in codes])
        con.executemany("INSERT INTO spec_flag(flag, page, context) VALUES (?,?,?)",
                        [(f["flag"], f["page"], f["context"]) for f in flags])
        con.executemany("INSERT OR REPLACE INTO defect_type(defect_id, category, category_label, verdict_effect, title, "
                        "check_how, fix, compendium_rules, source) VALUES (?,?,?,?,?,?,?,?,?)",
                        [(d["defect_id"], d["category"], d["category_label"], d["verdict_effect"], d["title"],
                          d["check_how"], d["fix"], jdump(defect_map.get(d["defect_id"], {})), d["source"]) for d in defects])
        con.executemany("INSERT OR REPLACE INTO guardrail VALUES (?,?,?)",
                        [(g["id"], g["text"], g["source"]) for g in guardrails])
        msgspecs = ingest_msgspecs(con)
        for fts in ("spec_page_fts", "spec_section_fts", "spec_rule_fts"):
            con.execute(f"INSERT INTO {fts}({fts}) VALUES ('rebuild')")
        counts = Counter(r["family"] for r in rules)
        for k, v in {
            "source_pdf": pdf.name, "source_sha256": pdf_sha, "source_pages": len(pages), "spec_release": SPEC_RELEASE,
            "extractor": extractor, "builder_version": BUILDER_VERSION, "built_at": now_iso(),
            "part_start_pages": starts, "rule_counts": dict(counts), "rule_problems": rule_problems,
            "text_export": TEXT_PATH.name, "rules_export": RULES_JSONL.name, "msgspec_releases": sorted(msgspecs),
        }.items():
            set_meta(con, k, v)
        report = verify(con)
        report["errors"] += map_errors
    if report["errors"]:
        tmp.unlink(missing_ok=True)
        print("BUILD FAILED - knowledge base not replaced:")
        for e in report["errors"]:
            print("  ERROR", e)
        sys.exit(1)
    carry_history(db, tmp)
    tmp.replace(db)
    if not quiet:
        print_report(report)
    return report


def carry_history(old_db, new_db):
    """Keep recorded validation runs, findings and decisions when the specification part is rebuilt."""
    if not old_db.exists():
        return
    import sqlite3
    con = sqlite3.connect(str(new_db))
    try:
        con.execute("ATTACH DATABASE ? AS old", (str(old_db),))
        names = {r[0] for r in con.execute("SELECT name FROM old.sqlite_master WHERE type='table'")}
        for t in ("validation_run", "run_test_case", "finding", "review_decision"):
            if t in names:
                cols = [r[1] for r in con.execute(f"PRAGMA old.table_info({t})")]
                new_cols = {r[1] for r in con.execute(f"PRAGMA main.table_info({t})")}
                keep = ", ".join(c for c in cols if c in new_cols)
                con.execute(f"INSERT OR IGNORE INTO main.{t}({keep}) SELECT {keep} FROM old.{t}")
        con.commit()
        con.execute("DETACH DATABASE old")
    finally:
        con.close()


# ---------------------------------------------------------------------------------------------------------- verify
def verify(con):
    errors, info = [], {}
    pages = con.execute("SELECT COUNT(*) n, MIN(char_count) mn FROM spec_page").fetchone()
    info["pages"] = pages["n"]
    if pages["n"] != EXPECTED_PAGES:
        errors.append(f"pages: {pages['n']} stored, {EXPECTED_PAGES} expected")
    if pages["mn"] is not None and pages["mn"] < 40:
        empty = [r["page"] for r in con.execute("SELECT page FROM spec_page WHERE char_count < 40")]
        errors.append(f"pages with (almost) no text: {empty}")
    counts = {r["family"]: r["n"] for r in con.execute("SELECT family, COUNT(*) n FROM spec_rule GROUP BY family")}
    info["rules"] = counts
    info["rules_total"] = sum(counts.values())
    for fam, n in FAMILIES.items():
        got = counts.get(fam, 0)
        if got != n:
            errors.append(f"{fam}: {got} rules parsed, {n} expected")
        nums = [r["num"] for r in con.execute("SELECT num FROM spec_rule WHERE family=? ORDER BY num", (fam,))]
        if nums and nums != list(range(1, len(nums) + 1)):
            errors.append(f"{fam}: numbering is not contiguous 001..{len(nums):03d}")
    if info["rules_total"] != EXPECTED_RULES:
        errors.append(f"rules: {info['rules_total']} parsed, {EXPECTED_RULES} expected (compendium p1)")
    retired = [r["rule_id"] for r in con.execute("SELECT rule_id FROM spec_rule WHERE is_retired=1 ORDER BY rule_id")]
    info["retired"] = retired
    if retired != ["VARINFO-RULE-063", "VARINFO-RULE-160"]:
        errors.append(f"retired rules {retired}, expected VARINFO-RULE-063 and VARINFO-RULE-160 (compendium p218)")
    all_text = "\n".join(r["text"] for r in con.execute("SELECT text FROM spec_page"))
    mentioned = {f"{m.group(1)}-{m.group(2)}" for m in RULE_ID_RE.finditer(all_text)}
    stored = {r["rule_id"] for r in con.execute("SELECT rule_id FROM spec_rule")}
    orphans = sorted(mentioned - stored)
    if orphans:
        errors.append(f"rule ids mentioned in the PDF but not parsed: {orphans[:20]}")
    no_refs = [r["rule_id"] for r in con.execute("SELECT rule_id FROM spec_rule WHERE spec_refs='[]'")]
    if no_refs:
        errors.append(f"rules without a spec page reference: {no_refs[:20]}")
    page_text = {r["page"]: r["text"] for r in con.execute("SELECT page, text FROM spec_page")}
    misplaced = [r["rule_id"] for r in con.execute("SELECT rule_id, compendium_page FROM spec_rule")
                 if r["rule_id"] not in page_text.get(r["compendium_page"], "")]
    if misplaced:
        errors.append(f"rules whose id is not on the compendium page recorded for them: {misplaced[:20]}")
    info["status"] = {r["change_status"]: r["n"] for r in con.execute(
        "SELECT change_status, COUNT(*) n FROM spec_rule GROUP BY change_status")}
    for status, n in EXPECTED_STATUS.items():
        if info["status"].get(status, 0) != n:
            errors.append(f"{info['status'].get(status, 0)} rules marked '{status}', {n} expected from the change notes")
    info["sections"] = {r["kind"]: r["n"] for r in con.execute("SELECT kind, COUNT(*) n FROM spec_section GROUP BY kind")}
    covered = con.execute("SELECT COUNT(DISTINCT page) FROM spec_page p WHERE EXISTS (SELECT 1 FROM spec_section s "
                          "WHERE p.page BETWEEN s.page_start AND s.page_end)").fetchone()[0]
    if covered != info["pages"]:
        errors.append(f"only {covered} of {info['pages']} pages belong to a section")
    for table in ("segment", "segment_field", "element", "info_table", "code_value", "spec_flag", "defect_type", "guardrail"):
        info[table] = con.execute(f"SELECT COUNT(*) FROM {table}").fetchone()[0]
    s100 = con.execute("SELECT COUNT(*) FROM segment_field WHERE seg_no='100'").fetchone()[0]
    if s100 != 17:
        errors.append(f"Segment 100 has {s100} parsed fields, 17 expected (compendium p13)")
    for t, n in (("element", 200), ("info_table", 100), ("segment", 40)):
        if info[t] < n:
            errors.append(f"{t}: only {info[t]} parsed")
    described = {int(re.sub(r"\D", "", r[0])) for r in con.execute("SELECT element_no FROM element")}
    gaps = sorted(set(range(1, 244)) - described)
    if gaps != DOCUMENTED_ELEMENT_GAPS:
        errors.append(f"element numbers without a description {gaps}, compendium documents {DOCUMENTED_ELEMENT_GAPS}")
    misplaced = []
    for c in con.execute("SELECT * FROM code_value WHERE code != '(undefined)'"):
        here = squash(page_text.get(c["compendium_page"], "") + " " + page_text.get(c["compendium_page"] + 1, ""))
        desc = c["description"].split(" | ", 1)[-1]
        if squash(c["code"]) not in here or squash(desc[:20]) not in here:
            misplaced.append(f"{c['code_set']} {c['code']} (p.{c['compendium_page']})")
    if misplaced:
        errors.append(f"{len(misplaced)} code value(s) not found on their recorded compendium page: {misplaced[:10]}")
    fts = con.execute("SELECT COUNT(*) FROM spec_rule_fts WHERE spec_rule_fts MATCH 'partial approval'").fetchone()[0]
    if not fts:
        errors.append("full-text index returns nothing for 'partial approval'")
    verify_msgspecs(con, errors, info)
    return dict(errors=errors, info=info)


def print_report(report):
    info = report["info"]
    print(f"ATL105 v{SPEC_RELEASE} knowledge base: {DB_PATH}")
    print(f"  pages {info['pages']}/{EXPECTED_PAGES}; rules {info['rules_total']}/{EXPECTED_RULES} "
          + ", ".join(f"{k} {v}" for k, v in info["rules"].items()))
    print(f"  change status {info['status']}; retired {info['retired']}")
    print(f"  sections {sum(info['sections'].values())} {info['sections']}")
    print(f"  segments {info['segment']} (fields {info['segment_field']}), elements {info['element']}, "
          f"Appendix I/K tables {info['info_table']}, code values {info['code_value']}, spec flags {info['spec_flag']}")
    print(f"  defect types {info['defect_type']}, guardrails {info['guardrail']}")
    for rel, m in (info.get("msgspec") or {}).items():
        print(f"  ATL105 {rel} PDF ({m['date']}): pages {m['pages']} (printed labels {m['printed']}), definitions "
              + ", ".join(f"{k} {v}" for k, v in sorted(m["anchors"].items())))
    print("  verification: " + ("PASSED" if not report["errors"] else f"FAILED {report['errors']}"))
