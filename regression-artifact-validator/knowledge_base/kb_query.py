"""Read-only lookups in the ATL105 knowledge base. Every answer carries its citation (rule id, compendium page, spec page)."""

import json
import re

from kb_store import SPEC_RELEASE, connect, jload, meta

WIDTH = 118


def _cite_rule(r):
    refs = ", ".join(jload(r["spec_refs"], []))
    return f"{r['rule_id']} (compendium p.{r['compendium_page']}; spec {refs})"


def _status(r):
    if r["is_retired"]:
        return "RETIRED in v2026-5 - must not be used as the basis of a finding"
    return {"new": "new in v2026-5", "updated": "updated in v2026-5", "unchanged": "unchanged since v2025-3"}[r["change_status"]]


def fmt_rule(r, verbose=True):
    lines = [f"{r['rule_id']}  [{_status(r)}]", f"  text : {r['text']}"]
    if verbose:
        if r["condition"]:
            lines.append(f"  when : {r['condition']}")
            lines.append(f"  then : {r['expected']}")
        lines.append(f"  cite : {_cite_rule(r)}")
    return "\n".join(lines)


def rules_by_ids(con, ids):
    out, missing = [], []
    for rid in ids:
        r = con.execute("SELECT * FROM spec_rule WHERE rule_id = ?", (rid.strip().upper(),)).fetchone()
        (out if r else missing).append(r or rid)
    return out, missing


def cmd_rule(ids, as_json=False):
    with connect() as con:
        rows, missing = rules_by_ids(con, ids)
        if as_json:
            print(json.dumps([dict(r) for r in rows] + [{"rule_id": m, "error": "not in compendium"} for m in missing],
                             ensure_ascii=False, indent=1))
            return 1 if missing else 0
        for r in rows:
            links = [f"{x['link_type']} {x['link_key']}" for x in con.execute(
                "SELECT link_type, link_key FROM spec_rule_link WHERE rule_id=? AND link_type!='spec_ref' ORDER BY 1, 2",
                (r["rule_id"],))]
            print(fmt_rule(r) + (f"\n  about: {', '.join(links)}" if links else "") + "\n")
        for m in missing:
            print(f"{m}: NOT FOUND - this id is not one of the 847 rules of the ATL105 v{SPEC_RELEASE} compendium. "
                  "Do not cite it.\n")
        return 1 if missing else 0


def cmd_rules(family=None, status=None, segment=None, element=None, table=None, appendix=None, spec_ref=None, limit=50,
              as_json=False):
    sql, args = "SELECT DISTINCT r.* FROM spec_rule r", []
    joins, where = [], []
    for i, (lt, key) in enumerate((("segment", segment), ("element", element), ("info_table", table),
                                    ("appendix", appendix), ("spec_ref", spec_ref))):
        if key:
            joins.append(f" JOIN spec_rule_link l{i} ON l{i}.rule_id = r.rule_id AND l{i}.link_type = ? AND l{i}.link_key = ?")
            args += [lt, normalize_key(lt, key)]
    if family:
        where.append("r.family = ?")
        args.append(family.upper() if family.upper().endswith("-RULE") else family.upper() + "-RULE")
    if status:
        where.append("r.change_status = ?")
        args.append(status)
    sql += "".join(joins) + (" WHERE " + " AND ".join(where) if where else "") + " ORDER BY r.family, r.num LIMIT ?"
    args.append(limit)
    with connect() as con:
        rows = con.execute(sql, args).fetchall()
        if as_json:
            print(json.dumps([dict(r) for r in rows], ensure_ascii=False, indent=1))
            return 0
        for r in rows:
            print(fmt_rule(r) + "\n")
        print(f"({len(rows)} rule(s){' - limit reached, narrow the filter' if len(rows) == limit else ''})")
    return 0


def normalize_key(link_type, key):
    key = str(key).strip().upper()
    if link_type == "info_table":
        m = re.fullmatch(r"([IK])-?(\d{1,3})", key)
        return f"{m.group(1)}-{int(m.group(2)):03d}" if m else key
    if link_type == "element":
        return str(int(key)) if key.isdigit() else key
    if link_type == "segment":
        return key
    if link_type == "spec_ref":
        return key.lower() if not key.startswith("P") else "p" + key[1:]
    return key


def fts_query(text, any_word=False):
    """Quote every token so that user text (Seg 100, 049/18, 'e-commerce') is never parsed as FTS5 syntax."""
    tokens = re.findall(r"[\w\u00C0-\uFFFF]+", text)
    return (" OR " if any_word else " ").join(f'"{t}"' for t in tokens)


def _search(con, q, scope, limit, family):
    out = {}
    if scope in ("all", "rules"):
        sql = ("SELECT r.*, bm25(spec_rule_fts) AS score FROM spec_rule_fts JOIN spec_rule r ON r.rowid = spec_rule_fts.rowid "
               "WHERE spec_rule_fts MATCH ?" + (" AND r.family = ?" if family else "") + " ORDER BY score LIMIT ?")
        out["rules"] = con.execute(sql, [q] + ([family.upper()] if family else []) + [limit]).fetchall()
    if scope in ("all", "sections"):
        out["sections"] = con.execute(
            "SELECT s.id, s.kind, s.key, s.heading, s.page_start, s.page_end, "
            "snippet(spec_section_fts, 1, '[', ']', ' ... ', 24) AS snip, bm25(spec_section_fts) AS score "
            "FROM spec_section_fts JOIN spec_section s ON s.id = spec_section_fts.rowid WHERE spec_section_fts MATCH ? "
            "ORDER BY score LIMIT ?", (q, limit)).fetchall()
    if scope in ("all", "pages"):
        out["pages"] = con.execute(
            "SELECT p.page, p.part, snippet(spec_page_fts, 0, '[', ']', ' ... ', 24) AS snip, bm25(spec_page_fts) AS score "
            "FROM spec_page_fts JOIN spec_page p ON p.page = spec_page_fts.rowid WHERE spec_page_fts MATCH ? "
            "ORDER BY score LIMIT ?", (q, limit)).fetchall()
    return out


def cmd_search(text, scope="all", limit=10, family=None, as_json=False):
    q = fts_query(text)
    if not q:
        print("Nothing to search for.")
        return 1
    with connect() as con:
        out, partial = _search(con, q, scope, limit, family), False
        if not any(out.values()) and " " in q:
            out, partial = _search(con, fts_query(text, any_word=True), scope, limit, family), True
    if as_json:
        print(json.dumps({"partial_match": partial, **{k: [dict(r) for r in v] for k, v in out.items()}}, ensure_ascii=False,
                         indent=1))
        return 0
    if partial and any(out.values()):
        print(f"No {scope if scope != 'all' else 'entry'} contains all the words of {text!r}; best matches on some of the words "
              "(read them before relying on them):\n")
    found = 0
    if out.get("rules"):
        print(f"== Rules matching {text!r}")
        for r in out["rules"]:
            print(fmt_rule(r, verbose=False) + f"\n  cite : {_cite_rule(r)}")
        found += len(out["rules"])
    if out.get("sections"):
        print(f"\n== Sections matching {text!r}")
        for s in out["sections"]:
            pages = f"p.{s['page_start']}" + (f"-{s['page_end']}" if s["page_end"] != s["page_start"] else "")
            print(f"[{s['kind']} {s['key'] or ''}] {s['heading'][:100]}  (compendium {pages})\n    {s['snip']}")
        found += len(out["sections"])
    if out.get("pages"):
        print(f"\n== Pages matching {text!r}")
        for p in out["pages"]:
            print(f"compendium p.{p['page']} ({p['part']}): {p['snip']}")
        found += len(out["pages"])
    if not found:
        print(f"No match for {text!r}" + (f" in {scope}" if scope != "all" else "") + ". Before concluding, search again with "
              "other words: synonyms and abbreviations (e.g. COF, AVS, TOR), the element / segment / table number (`element "
              "<n>`, `segment <n>`, `table <id>`), and `--scope all`. Only when nothing relevant is found in the ATL105 "
              f"v{SPEC_RELEASE} compendium, record NOT_IN_COMPENDIUM - never infer a rule.")
    return 0


def cmd_page(first, last=None):
    with connect() as con:
        rows = con.execute("SELECT page, part, text FROM spec_page WHERE page BETWEEN ? AND ? ORDER BY page",
                           (first, last or first)).fetchall()
        if not rows:
            print(f"No such page. The compendium has pages 1-{meta(con, 'source_pages')}.")
            return 1
        for r in rows:
            print(f"--- compendium p.{r['page']} ({r['part']}) ---\n{r['text']}\n")
    return 0


def _section(con, section_id):
    return con.execute("SELECT * FROM spec_section WHERE id = ?", (section_id,)).fetchone()


def _print_section(sec):
    pages = f"p.{sec['page_start']}" + (f"-{sec['page_end']}" if sec["page_end"] != sec["page_start"] else "")
    print(f"== {sec['heading']}   (compendium {pages})\n{sec['text']}\n")


def _print_linked_rules(con, link_type, key, title):
    rows = con.execute("SELECT r.* FROM spec_rule r JOIN spec_rule_link l ON l.rule_id = r.rule_id "
                       "WHERE l.link_type = ? AND l.link_key = ? ORDER BY r.family, r.num", (link_type, key)).fetchall()
    print(f"== Rules about {title} ({len(rows)})")
    for r in rows:
        print(fmt_rule(r, verbose=False) + f"\n  cite : {_cite_rule(r)}")
    print()


def cmd_segment(seg_no):
    seg_no = seg_no.strip().upper()
    with connect() as con:
        s = con.execute("SELECT * FROM segment WHERE seg_no = ?", (seg_no,)).fetchone()
        if not s:
            dl = con.execute("SELECT * FROM spec_section WHERE kind='segment' AND key='DL'").fetchone()
            if seg_no.startswith("DL") and dl:
                _print_section(dl)
                _print_linked_rules(con, "segment", seg_no, f"segment {seg_no}")
                return 0
            print(f"Segment {seg_no} is not described in the compendium (see section 3.44 'Segment numbers not described').")
            return 1
        _print_section(_section(con, s["section_id"]))
        fields = con.execute("SELECT * FROM segment_field WHERE seg_no = ? ORDER BY seq", (seg_no,)).fetchall()
        if fields:
            print("== Field table (parsed from the section above)")
            for f in fields:
                print(f"  F{f['field_no']:>3} elem {f['element_no'] or '-':>4}  {f['name']:<40} len {f['length']:<6} {f['roc']}  "
                      f"{(f['description'] or '')[:60]}")
            print()
        _print_linked_rules(con, "segment", seg_no, f"segment {seg_no}")
    return 0


def cmd_element(no):
    no = no.strip().lower().lstrip("0") or "0"
    with connect() as con:
        rows = con.execute("SELECT * FROM element WHERE element_no IN (?, ?) ORDER BY element_no", (no, no + "b")).fetchall()
        if not rows:
            print(f"Element {no} is not described in the ATL105 v{SPEC_RELEASE} compendium (documented gaps: 9, 10, 19, 60, "
                  "67-71, 110, 167, 181).")
            return 1
        for e in rows:
            print(f"Element {e['element_no']} - {e['name']}  (format: {e['format'] or 'see text'})")
            _print_section(_section(con, e["section_id"]))
        _print_linked_rules(con, "element", no, f"element {no}")
    return 0


def cmd_table(key):
    key = key.strip().upper()
    m = re.fullmatch(r"(?:([IK])-?)?(\d{1,3})", key)
    if not m:
        print("Use a table id such as I-049, K-030 or 049.")
        return 1
    keys = [f"{m.group(1)}-{int(m.group(2)):03d}"] if m.group(1) else [f"I-{int(m.group(2)):03d}", f"K-{int(m.group(2)):03d}"]
    with connect() as con:
        found = False
        for k in keys:
            t = con.execute("SELECT * FROM info_table WHERE table_key = ?", (k,)).fetchone()
            if not t:
                continue
            found = True
            which = "Appendix I - Variable Information (request, Seg 111)" if t["appendix"] == "I" else \
                "Appendix K - Additional Information (response, Seg 112)"
            print(f"Table {k} - {t['name']}  [{which}]")
            _print_section(_section(con, t["section_id"]))
            _print_linked_rules(con, "info_table", k, f"table {k}")
        if not found:
            print(f"Table {' / '.join(keys)} is not defined in the ATL105 v{SPEC_RELEASE} compendium (undefined ids are listed "
                  "on compendium p.266).")
            return 1
    return 0


CODE_SETS = {"C": "Appendix C authorizer codes (Element 7)", "E-2a": "Appendix E card types - Table Load",
             "E-2b": "Appendix E card types - financial Prompt Codes", "E-2c": "Appendix E card types - special Prompt Codes",
             "G": "Appendix G transaction types (first character of the Prompt Code)",
             "H": "Appendix H decline codes permitting intervention", "J-PAN": "Appendix J PAN entry mode (Table 005 pos 1-2)",
             "J-PIN": "Appendix J PIN entry capability (Table 005 pos 3)", "Q-TT": "Appendix Q terminal type (Table 030 pos 9-10)",
             "F": "Appendix F product codes (Element 77, Seg 102)"}


def cmd_code(code_set=None, code=None):
    with connect() as con:
        if not code_set:
            for cs, title in CODE_SETS.items():
                n = con.execute("SELECT COUNT(*) FROM code_value WHERE code_set = ?", (cs,)).fetchone()[0]
                print(f"  {cs:<6} {n:>4} codes  {title}")
            print("Parsed index of the code appendices - quote the compendium page shown with each code.")
            return 0
        cs = next((k for k in CODE_SETS if k.upper() == code_set.upper()), code_set)
        sql, args = "SELECT * FROM code_value WHERE code_set = ?", [cs]
        if code:
            sql += " AND code = ?"
            args.append(code)
        rows = con.execute(sql + " ORDER BY code", args).fetchall()
        if not rows:
            print(f"No code {code or ''} in set {cs}. If the set is right, the value is NOT a valid ATL105 v{SPEC_RELEASE} code.")
            return 1
        print(f"== {CODE_SETS.get(cs, cs)}")
        for r in rows:
            print(f"  {r['code']:<5} {r['description']}  (compendium p.{r['compendium_page']})")
    return 0


def cmd_changes(family=None):
    with connect() as con:
        for s in con.execute("SELECT * FROM spec_section WHERE kind = 'changes' ORDER BY page_start"):
            _print_section(s)
        where = " AND family = ?" if family else ""
        args = [family.upper()] if family else []
        for status in ("retired", "updated", "new"):
            rows = con.execute(f"SELECT * FROM spec_rule WHERE change_status = ?{where} ORDER BY family, num",
                               [status] + args).fetchall()
            print(f"== {status.upper()} rules in v2026-5 ({len(rows)})")
            for r in rows:
                print(fmt_rule(r, verbose=False) + f"\n  cite : {_cite_rule(r)}")
            print()
    return 0


def cmd_flags(page=None):
    with connect() as con:
        rows = con.execute("SELECT * FROM spec_flag" + (" WHERE page = ?" if page else "") + " ORDER BY page",
                           [page] if page else []).fetchall()
        print(f"Spec ambiguity / extraction flags ({len(rows)}). Treat these as 'to confirm with BUYPASS/SME', never as "
              "test data defects.")
        for r in rows:
            print(f"  p.{r['page']:<4} [{r['flag']}] {r['context'][:220]}")
    return 0


def cmd_defects():
    with connect() as con:
        rows = con.execute("SELECT * FROM defect_type ORDER BY category, defect_id").fetchall()
        for r in rows:
            m = jload(r["compendium_rules"], {}) or {}
            print(f"{r['defect_id']:<5} [{r['category_label']}] {r['title']}")
            if m.get("basis"):
                print(f"      basis in the compendium : {', '.join(m['basis'])}")
            if m.get("related"):
                print(f"      related rules           : {', '.join(m['related'])}")
            for label, ids in (m.get("label_rules") or {}).items():
                print(f"      for '{label}'           : {', '.join(ids)}")
            if m.get("outside_compendium"):
                print(f"      outside the compendium  : {m['outside_compendium']}")
            if m.get("note"):
                print(f"      note                    : {m['note']}")
        print(f"({len(rows)} defect types of the ATL105 validator)")
    return 0


def cmd_guardrails():
    with connect() as con:
        for r in con.execute("SELECT * FROM guardrail ORDER BY id"):
            print(f"{r['id']}  {r['text']}")
    return 0


def cmd_stats():
    with connect() as con:
        m = {r["key"]: r["value"] for r in con.execute("SELECT key, value FROM kb_meta")}
        print(f"ATL105 v{m.get('spec_release')} knowledge base - built {m.get('built_at')} from {m.get('source_pdf')} "
              f"(sha256 {m.get('source_sha256', '')[:16]}..., {m.get('source_pages')} pages, {m.get('extractor')})")
        print(f"  rules: {m.get('rule_counts')}")
        for t in ("spec_page", "spec_section", "spec_rule", "segment", "segment_field", "element", "info_table", "code_value",
                  "spec_flag", "defect_type", "guardrail", "validation_run", "run_test_case", "finding", "review_decision"):
            print(f"  {t:<16} {con.execute(f'SELECT COUNT(*) FROM {t}').fetchone()[0]:>8,}")
    return 0
