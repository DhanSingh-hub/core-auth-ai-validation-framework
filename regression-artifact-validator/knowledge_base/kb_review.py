"""AI / SME review of a recorded run: findings and decisions whose citations are enforced, the citation checker, finalize,
and the training-data export.

Anti-hallucination by construction: add-finding and add-decision refuse a rule id that is not one of the 847 compendium
rules (any spelling), a retired rule, a quote that is not word for word in the rule or on the compendium page it is attributed
to, and a test case that is not in the run. check-citations applies the same checks to any document. Every record is written
to the tracked ledger (history/) before the database, and a wrong result is corrected with --supersedes, never edited.
"""

import json
import re
import sys
import uuid
from collections import Counter
from pathlib import Path

from kb_runs import AI_BEGIN, AI_END, WORKLIST, apply_review, esc, insert, resolve_run_key, write_ledger
from kb_store import (DECISIONS_LEDGER, EXPECTED_PAGES, MANUAL_SPEC, RETIRED_SPECS, REVIEWS_LEDGER, SPEC_RELEASE, TRAINING_DIR,
                      append_jsonl, check_quote, check_rule_ids, check_spec_quote, connect, jdump, jload, meta, now_iso,
                      rule_tokens, spec_sq)

COMP_PAGE = re.compile(r"\bcompendium p(?:age|\.)\s?(\d{1,4})(?:\s?[-–]\s?(\d{1,4}))?", re.I)
# Explicit attribution only: '**SEG-RULE-012** (compendium p.38; spec p12-8) [tag]: "quote"', 'SEG-RULE-012 says "quote"',
# '**compendium p.236** [result 3]: "quote"'. A quoted observed value elsewhere on the line is never taken as a citation.
_TAIL = r"\**(?:\s*\([^)\n]*\))?(?:\s*\[[^\]\n]*\])?\s*(?::|\bsays\b|\bstates\b)\s*[\"\u201c](.*)[\"\u201d]"
RULE_QUOTE = re.compile(r"(?i)\**\b((?:SEG|ELEM-[AB]|VARINFO|ADDINFO|CODE)-RULE-\d{3})\b" + _TAIL)
PAGE_QUOTE = re.compile(r"(?i)\**\bcompendium p\.?\s?(\d{1,4})\b" + _TAIL)
# ATL105 Message Format Specifications PDF pages, as the easy-read sheet cites them: '**ATL105 <pinned release>, PDF p.92**
# (printed 10-15), Section ...: "quote"'. The page must exist, and a quote must be on that page (or run on to the next one).
SPEC_PAGE = re.compile(r"\bATL105 (20\d\d-\d+), PDF p\.(\d+)")
SPEC_QUOTE = re.compile(r"\*\*ATL105 (20\d\d-\d+), PDF p\.(\d+)\*\*[^\n]*?:\s*[\"\u201c](.*)[\"\u201d]")
NEEDS_SOURCE = ("COMPLIANT", "NEW_DEFECT", "RESOLVED_BY_V2026_5")
SYSTEM = (f"You validate AI-generated BUYPASS ATL105 test cases and test data against the ATL105 v{SPEC_RELEASE} specification. "
          "Answer only from the specification, cite rule ids and pages, quote word for word, and say NOT IN COMPENDIUM when the "
          "specification has no rule. Placeholders and run-time values are not test data defects.")


def fail(msg):
    print(f"REFUSED: {msg}")
    return 1


# ------------------------------------------------------------------------------------------------------ add-finding
def label_basis(con, key, tc, dt):
    """Compendium basis of a defect for this test case: the defect's basis plus the rules of the labels (e.g. 'Tax Type 1 =
    GST' of C-10) that the validator's findings of this test case carry."""
    m = (jload(dt["compendium_rules"], {}) or {}) if dt else {}
    basis = list(m.get("basis") or [])
    if tc and m.get("label_rules"):
        found = con.execute("SELECT label, value FROM finding WHERE run_key = ? AND tc_id = ? AND defect_id = ? AND origin = "
                            "'validator'", (key, tc, dt["defect_id"])).fetchall()
        for lab, ids in m["label_rules"].items():
            if any(lab in (r["label"] or "") or lab in (r["value"] or "") for r in found):
                basis += [i for i in ids if i not in basis]
    return basis


def add_finding_cmd(a):
    rules = [r.strip().upper() for r in (a.rules or "").split(",") if r.strip()]
    also = list(dict.fromkeys(t.strip() for t in (getattr(a, "also_tcs", None) or "").split(",") if t.strip()))
    with connect() as con:
        key = resolve_run_key(con, a.run_key)
        if not key:
            return fail(f"no recorded run {a.run_key!r} - see 'atl105_kb.py history'")
        if also and (not a.tc or a.supersedes):
            return fail("--also-tcs records the result of --tc for more test cases: give --tc, and correct results one by one "
                        "(--supersedes)")
        for tc in [a.tc] + also if a.tc else []:
            if not con.execute("SELECT 1 FROM run_test_case WHERE run_key = ? AND tc_id = ?", (key, tc)).fetchone():
                return fail(f"{tc} is not a test case of run {key}")
        dt = con.execute("SELECT * FROM defect_type WHERE defect_id = ?", (a.defect,)).fetchone()
        if a.defect not in ("NEW", "NONE") and not dt:
            return fail(f"{a.defect} is not a defect id of the validator (see 'atl105_kb.py defects'); use NEW for a new "
                        "defect kind or NONE when no defect is involved")
        if a.verdict == "NEW_DEFECT" and a.defect == "NONE":
            return fail("NEW_DEFECT needs --defect NEW or the closest validator defect id")
        rule = getattr(a, "rule", None) or None
        if rule:
            if not a.tc or a.defect in ("NEW", "NONE"):
                return fail("--rule names one validator finding: give its --tc and its --defect id too")
            for tc in [a.tc] + also:
                if not con.execute("SELECT 1 FROM finding WHERE run_key = ? AND tc_id = ? AND defect_id = ? AND rule = ? AND "
                                   "origin = 'validator'", (key, tc, a.defect, rule)).fetchone():
                    return fail(f"{tc} has no {a.defect} finding of validator rule {rule} in {key} (see the sheet or "
                                "'history --run-key')")
        ok, problems = check_rule_ids(con, rules)
        if not ok:
            return fail("; ".join(problems))
        for name, text in (("--rationale", a.rationale), ("--expected", a.expected), ("--observed", a.observed),
                           ("--field", a.field)):
            found, _ = line_problems(con, text or "")
            if found:
                return fail(f"{name}: " + "; ".join(found) + " - put rule ids in --rules and words of a rule only in --quote")
        basis = label_basis(con, key, a.tc, dt)
        page = a.quote_page
        spec_page = getattr(a, "spec_page", None)
        if a.verdict == "NOT_IN_COMPENDIUM" and (rules or page):
            return fail("NOT_IN_COMPENDIUM means no compendium rule applies - do not pass --rules or --quote-page")
        for tc in [a.tc] + also:
            tc_basis = basis if tc == a.tc else label_basis(con, key, tc, dt)
            if a.verdict == "CONFIRMED" and tc_basis and not rules:
                return fail(f"CONFIRMED {a.defect} needs --rules: its compendium basis for {tc or 'this test case'} is "
                            f"{', '.join(tc_basis)}")
        if a.verdict in NEEDS_SOURCE and not (rules or page or spec_page):
            return fail(f"{a.verdict} needs its source: --rules (and --quote from a rule), --quote-page with a --quote copied "
                        f"from that compendium page, or --spec-page with a --quote copied from that page of the ATL105 "
                        f"{MANUAL_SPEC} PDF")
        if (rules or page or spec_page) and not a.quote:
            return fail("--quote is required with --rules / --quote-page / --spec-page: copy the words that prove the point")
        source = None
        if a.quote:
            if not (rules or page or spec_page):
                return fail("--quote needs its source: --rules (quote from a rule), --quote-page N (quote from a compendium "
                            f"page) or --spec-page N (quote from a page of the ATL105 {MANUAL_SPEC} PDF)")
            ok_q, source = check_quote(con, a.quote, rules, page) if (rules or page) else (False, None)
            if not ok_q and spec_page:
                ok_q, source = check_spec_quote(con, a.quote, spec_page)
            if not ok_q:
                where = " or ".join(x for x in (", ".join(rules) if rules else "", f"compendium p.{page}" if page else "",
                                                f"ATL105 {MANUAL_SPEC} PDF p.{spec_page}" if spec_page else "") if x)
                return fail(f"the quote is not word for word in {where} - copy it from 'atl105_kb.py rule <id>', "
                            "'atl105_kb.py page <n>' or 'atl105_kb.py spec-find'")
        if basis and rules and not set(rules) & set(basis):
            print(f"NOTE: none of {', '.join(rules)} is in the compendium basis of {a.defect} ({', '.join(basis)}) - make sure "
                  "the cited rule decides the point")
        old = None
        if a.supersedes:
            if len(a.supersedes) < 8:
                return fail("--supersedes needs at least the first 8 characters of the result id ('history --run-key')")
            batch = con.execute("SELECT batch FROM validation_run WHERE run_key = ?", (key,)).fetchone()["batch"]
            olds = con.execute("SELECT f.* FROM finding f JOIN validation_run v ON v.run_key = f.run_key WHERE f.origin != "
                               "'validator' AND v.batch = ? AND f.uid LIKE ?", (batch, a.supersedes + "%")).fetchall()
            if len(olds) != 1:
                return fail(f"--supersedes {a.supersedes}: {len(olds)} review results of this run set match (need exactly 1)")
            old = olds[0]
            if old["reviewer_status"] == "superseded":
                return fail(f"{old['uid'][:8]} is already superseded")
        rows = []
        for tc in [a.tc] + also:
            rows.append(dict(uid=str(uuid.uuid4()), run_key=key, tc_id=tc, step=a.step if tc == a.tc else None,
                             origin="ai_review" if a.reviewer.lower().startswith(("copilot", "ai")) else "sme",
                             defect_id=a.defect, category=dt["category"] if dt else a.defect, rule=rule, severity=None,
                             title=dt["title"] if dt else ("New defect kind" if a.defect == "NEW" else "Rule check"),
                             label=None, field=a.field or None, value=(a.observed or None) if tc == a.tc else None,
                             why=a.rationale if tc == a.tc else f"Same as {a.tc}: {a.rationale}", fix=a.expected or None,
                             refs=jdump([]), compendium_rules=jdump({"basis": rules, "quote_source": source}),
                             quote=a.quote or None, verdict=a.verdict, confidence=a.confidence, reviewer=a.reviewer,
                             reviewer_status="recorded", created_at=now_iso(), supersedes=old["uid"] if old else None))
        for row in rows:
            append_jsonl(REVIEWS_LEDGER, row)  # the durable record first; the database is a cache of the ledger
            apply_review(con, row)
    print(f"Recorded {a.verdict} for {a.tc or 'the run'} ({a.defect}) in {key} - result id {rows[0]['uid'][:8]}"
          + (f", grounded in {source}" if source else "") + (f", supersedes {old['uid'][:8]}" if old else "")
          + (f"; the same result for {len(also)} more test case(s): " + ", ".join(f"{r['tc_id']} {r['uid'][:8]}"
                                                                               for r in rows[1:]) if also else ""))
    return 0


def add_decision_cmd(a):
    rules = [r.strip().upper() for r in (a.rules or "").split(",") if r.strip()]
    with connect() as con:
        ok, problems = check_rule_ids(con, rules)
        if not ok:
            return fail("; ".join(problems))
        for name, text in (("--decision", a.decision), ("--rationale", a.rationale), ("--pattern", a.pattern)):
            found, _ = line_problems(con, text or "")
            if found:
                return fail(f"{name}: " + "; ".join(found))
        if a.defect and not con.execute("SELECT 1 FROM defect_type WHERE defect_id = ?", (a.defect,)).fetchone():
            return fail(f"{a.defect} is not a defect id of the validator")
        key = resolve_run_key(con, a.run_key) if a.run_key else None
        row = dict(uid=str(uuid.uuid4()), decided_at=now_iso(), decided_by=a.by, scope=a.scope, defect_id=a.defect,
                   pattern=a.pattern, decision=a.decision, rationale=a.rationale, compendium_rules=jdump(rules), run_key=key,
                   active=1)
        append_jsonl(DECISIONS_LEDGER, row)
        insert(con, "review_decision", row)
    print(f"Decision recorded ({a.scope}{', ' + a.defect if a.defect else ''}): {a.decision}")
    return 0


# ------------------------------------------------------------------------------------------------------ citations
def line_problems(con, line, pages=EXPECTED_PAGES):
    """Problems of one line: rule-like ids that are malformed, invented or retired (any case or digit count), compendium
    pages out of range, and explicitly attributed quotes that are not in their rule or on their page."""
    problems, counts = [], Counter()
    for token, rid in rule_tokens(line):
        counts["rule ids"] += 1
        if rid is None:
            problems.append(f"{token}: malformed rule id (rule ids are FAMILY-RULE-NNN, e.g. SEG-RULE-012)")
            continue
        ok, why = check_rule_ids(con, [rid], allow_retired="retired" in line.lower())
        if not ok:
            problems.append(why[0].replace(rid, token, 1) if token != rid else why[0])
    for m in COMP_PAGE.finditer(line):
        counts["compendium pages"] += 1
        problems += [f"compendium p.{n} does not exist (1-{pages})" for n in (m.group(1), m.group(2))
                     if n and not 1 <= int(n) <= pages]
    for m in RULE_QUOTE.finditer(line):
        counts["quotes"] += 1
        if not check_quote(con, m.group(2), [m.group(1)])[0]:
            problems.append(f"quote attributed to {m.group(1).upper()} is not in that rule: \"{m.group(2)[:90]}\"")
    for m in PAGE_QUOTE.finditer(line):
        counts["quotes"] += 1
        if 1 <= int(m.group(1)) <= pages and not check_quote(con, m.group(2), (), int(m.group(1)))[0]:
            problems.append(f"quote attributed to compendium p.{m.group(1)} is not on that page: \"{m.group(2)[:90]}\"")
    for m in SPEC_PAGE.finditer(line):
        counts["ATL105 PDF pages"] += 1
        rel, page = m.group(1), int(m.group(2))
        n = con.execute("SELECT MAX(page) FROM msgspec_page WHERE release = ?", (rel,)).fetchone()[0]
        if rel in RETIRED_SPECS:
            problems.append(f"ATL105 {rel} PDF p.{page}: {rel} is a retired release - cite ATL105 {MANUAL_SPEC}, the release "
                            "pinned in atl105-spec-version.json")
        elif not n:
            problems.append(f"ATL105 {rel} PDF p.{page}: that PDF is not in the knowledge base, so the page cannot be checked")
        elif not 1 <= page <= n:
            problems.append(f"ATL105 {rel} PDF p.{page} does not exist (1-{n})")
    for m in SPEC_QUOTE.finditer(line):
        counts["ATL105 PDF quotes"] += 1
        rel, page, key = m.group(1), int(m.group(2)), spec_sq(m.group(3))
        sq = [r[0] for r in con.execute("SELECT sq FROM msgspec_page WHERE release = ? AND page IN (?, ?) ORDER BY page",
                                        (rel, page, page + 1))]
        if sq and not (key in sq[0] or key in "".join(sq)):
            problems.append(f"quote attributed to ATL105 {rel} PDF p.{page} is not on that page: \"{m.group(3)[:90]}\"")
    return problems, counts


def check_citations(files, quiet=False):
    """-> number of problems: unknown / retired rule ids, compendium pages out of range, quotes not in the cited rule."""
    problems, counts = [], Counter()
    with connect() as con:
        pages = int(meta(con, "source_pages", EXPECTED_PAGES))
        for f in files:
            path = Path(f)
            if not path.exists():
                problems.append(f"{path}: file not found")
                continue
            for no, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
                found, n = line_problems(con, line, pages)
                counts.update(n)
                problems += [f"{path.name}:{no}: {p}" for p in found]
    for p in problems:
        print("CITATION PROBLEM", p)
    if not quiet or problems:
        print(f"Citation check of {len(files)} file(s): " + ", ".join(f"{k} {v:,}" for k, v in counts.items())
              + f" checked - {'no problem' if not problems else str(len(problems)) + ' problem(s)'}")
    return len(problems)


def check_citations_cmd(files):
    return 1 if check_citations(files) else 0


# ------------------------------------------------------------------------------------------------------ finalize
def ai_block(con, key, rows):
    if not rows:
        return None
    v = Counter(r["verdict"] for r in rows)
    L = [f"Run key `{key}` - {len(rows)} result(s) recorded by the AI / SME review between {rows[0]['created_at'][:16]} and "
         f"{rows[-1]['created_at'][:16]}: " + " · ".join(f"{k} {n}" for k, n in v.most_common()) + ". Every rule id and quote was "
         f"checked against the ATL105 v{SPEC_RELEASE} compendium when it was recorded (`add-finding` refuses anything else); "
         "corrected results are replaced by their correction.", "",
         "| # | Result id | Verdict | Test case | Defect id | Field | Observed | Expected | Compendium basis | Confidence | "
         "Rationale | By |", "|---|---|---|---|---|---|---|---|---|---|---|---|"]
    quotes = []
    for i, r in enumerate(rows, 1):
        m = jload(r["compendium_rules"], {}) or {}
        basis = m.get("basis", [])
        L.append(f"| {i} | `{r['uid'][:8]}` | **{r['verdict']}** | {r['tc_id'] or '(run)'} | {r['defect_id']}"
                 f"{' (' + r['rule'] + ')' if r['rule'] else ''} | {esc(r['field'])} | "
                 f"`{esc(r['value'])[:120]}` | {esc(r['fix'])[:160]} | {', '.join(basis) or '-'} | {r['confidence']} | "
                 f"{esc(r['why'])[:300]} | {r['reviewer']} |")
        source = m.get("quote_source") or (check_quote(con, r["quote"], basis)[1] if r["quote"] else None)
        if r["quote"] and source and source.startswith(("compendium p.", "ATL105 ")):
            quotes.append(f"- **{source}** [result {i}]: \"{r['quote']}\"")
        elif r["quote"] and source:
            rule = con.execute("SELECT compendium_page, spec_refs FROM spec_rule WHERE rule_id = ?", (source,)).fetchone()
            quotes.append(f"- **{source}** (compendium p.{rule['compendium_page']}; spec "
                          f"{', '.join(jload(rule['spec_refs'], []))}) [result {i}]: \"{r['quote']}\"")
    if quotes:
        L += ["", "Quoted compendium text (word for word, with the source it was verified in):", ""] + quotes
    return L + [""]


def finalize_cmd(key):
    with connect() as con:
        k = resolve_run_key(con, key)
        if not k:
            return fail(f"no recorded run {key!r}")
        batch = con.execute("SELECT batch FROM validation_run WHERE run_key = ?", (k,)).fetchone()["batch"]
        runs = con.execute("SELECT * FROM validation_run WHERE batch = ? ORDER BY part", (batch,)).fetchall()
        files, total = [], 0
        for r in runs:
            rows = con.execute("SELECT * FROM finding WHERE run_key = ? AND origin != 'validator' AND reviewer_status != "
                               "'superseded' ORDER BY id", (r["run_key"],)).fetchall()
            total += len(rows)
            sheet = Path(r["sheet"]) if r["sheet"] else None
            if sheet and sheet.exists():
                text = sheet.read_text(encoding="utf-8")
                block = ai_block(con, r["run_key"], rows)
                if block and AI_BEGIN in text and AI_END in text:
                    head, rest = text.split(AI_BEGIN, 1)
                    _, tail = rest.split(AI_END, 1)
                    sheet.write_text(head + AI_BEGIN + "\n" + "\n".join(block) + AI_END + tail, encoding="utf-8")
                files.append(sheet)
                wl = sheet.parent / WORKLIST
                if wl.exists() and wl not in files:
                    files.append(wl)
            con.execute("UPDATE validation_run SET status = 'finalized' WHERE run_key = ?", (r["run_key"],))
        con.commit()
        import kb_easy
        files += kb_easy.write_easy_sheets(con, batch)  # one example per problem, with the AI review verdicts
        for r in runs:  # the ledger keeps the finalized status and the training labels
            write_ledger(con, r["run_key"])
    problems = check_citations(files) if files else 0
    export_training_cmd(None)
    easy = [f for f in files if f.name.endswith("_Easy_Read.md")]
    print(f"Finalized {len(runs)} run part(s) of {batch}: {total} AI / SME review result(s) written into "
          f"{len([f for f in files if f.name != WORKLIST and f not in easy])} sheet(s) and {len(easy)} easy-read sheet(s); "
          f"citation problems: {problems}")
    for f in easy:
        print(f"Easy-read sheet: {f}")
    return 1 if problems else 0


# ------------------------------------------------------------------------------------------------------ training
def _msg(user, assistant):
    return [{"role": "system", "content": SYSTEM}, {"role": "user", "content": user}, {"role": "assistant", "content": assistant}]


def export_training_cmd(out=None):
    out = Path(out) if out else TRAINING_DIR
    out.mkdir(parents=True, exist_ok=True)
    n = Counter()
    with connect() as con:
        with open(out / "atl105_spec_knowledge.jsonl", "w", encoding="utf-8", newline="\n") as fh:
            for r in con.execute("SELECT * FROM spec_rule ORDER BY family, num"):
                refs = ", ".join(jload(r["spec_refs"], []))
                status = {"new": "new in v2026-5", "updated": "updated in v2026-5", "retired": "RETIRED in v2026-5 - do not use",
                          "unchanged": "unchanged since v2025-3"}[r["change_status"]]
                fh.write(json.dumps({"id": r["rule_id"], "kind": "rule", "messages": _msg(
                    f"What does ATL105 v{SPEC_RELEASE} rule {r['rule_id']} say, and where is it?",
                    f"{r['text']}\nSource: compendium p.{r['compendium_page']}, spec {refs}. Status: {status}.")},
                    ensure_ascii=False) + "\n")
                n["rules"] += 1
            for kind, table, key, label in (("element", "element", "element_no", "Element"), ("segment", "segment", "seg_no", "Segment"),
                                            ("table", "info_table", "table_key", "Table")):
                for e in con.execute(f"SELECT t.*, s.text AS sec_text, s.page_start, s.page_end FROM {table} t "
                                     f"JOIN spec_section s ON s.id = t.section_id"):
                    rules = [x["rule_id"] for x in con.execute(
                        "SELECT rule_id FROM spec_rule_link WHERE link_type = ? AND link_key = ? ORDER BY rule_id",
                        ({"element": "element", "segment": "segment", "table": "info_table"}[kind], e[key]))]
                    pages = f"p.{e['page_start']}" + (f"-{e['page_end']}" if e["page_end"] != e["page_start"] else "")
                    fh.write(json.dumps({"id": f"{kind}:{e[key]}", "kind": kind, "messages": _msg(
                        f"What does the ATL105 v{SPEC_RELEASE} specification say about {label} {e[key]} ({e['name']})?",
                        f"{e['heading']}\n{e['sec_text']}\nRules: {', '.join(rules) or 'none'}. Source: compendium {pages}.")},
                        ensure_ascii=False) + "\n")
                    n[kind] += 1
        tcs = {(r["run_key"], r["tc_id"]): r for r in con.execute("SELECT * FROM run_test_case")}
        with open(out / "atl105_validation_findings.jsonl", "w", encoding="utf-8", newline="\n") as fh:
            for f in con.execute("SELECT * FROM finding WHERE reviewer_status != 'superseded' ORDER BY run_key, tc_id, id"):
                t = tcs.get((f["run_key"], f["tc_id"]))
                d = jload(f["detail"] if "detail" in f.keys() else None, {}) or {}
                ex = (d.get("excerpt") or [None])[0]
                ctx = (f"Test case {f['tc_id']} ({t['display_id']}), status {t['status']}, {t['polarity'] or ''} test: "
                       f"{t['name']}. Objective: {t['objective']}." if t else f"Run {f['run_key']}.")
                user = (f"{ctx}\nStep {f['step'] or '-'}; field {f['field'] or '-'}; actual value: {f['value'] or '-'}.\n"
                        + (f"Test data {ex['file']} line {ex['line']}: {ex['actual']}\n" if ex and ex.get("actual") else "")
                        + "Is this a defect against ATL105? Classify it and give the expected value with its basis.")
                answer = {"defect_id": f["defect_id"], "category": f["category"], "title": f["title"],
                          "verdict": f["verdict"] or ("defect" if f["category"] in ("TD", "TC", "TCR") else
                                                     "awaiting input" if f["category"] == "INPUT" else
                                                     "to confirm" if f["category"] == "SME" else
                                                     "citation issue" if f["category"] == "CIT" else "not a defect"),
                          "why": f["why"], "expected": d.get("expected") or f["fix"], "compendium": jload(f["compendium_rules"], {}),
                          "quote": f["quote"]}
                if ex and ex.get("expected"):
                    answer["expected_test_data"] = ex["expected"]
                if d.get("atl"):
                    answer["atl105"] = [{"section": a["section"], "text": a["text"]} for a in d["atl"]]
                fh.write(json.dumps({"id": f["uid"], "run_key": f["run_key"], "origin": f["origin"],
                                     "label": f["reviewer_status"], "messages": _msg(user, json.dumps(answer, ensure_ascii=False))},
                                    ensure_ascii=False) + "\n")
                n["findings"] += 1
        with open(out / "atl105_review_decisions.jsonl", "w", encoding="utf-8", newline="\n") as fh:
            for d in con.execute("SELECT * FROM review_decision ORDER BY id"):
                fh.write(json.dumps({"id": d["uid"], "kind": "decision", "messages": _msg(
                    f"Earlier decision ({d['scope']}) about {d['defect_id'] or 'the validation'}"
                    + (f" for '{d['pattern']}'" if d["pattern"] else "") + ": how is it handled?",
                    f"{d['decision']} - {d['rationale']} (decided by {d['decided_by']} on {d['decided_at'][:10]}; rules "
                    f"{', '.join(jload(d['compendium_rules'], [])) or 'none'})")}, ensure_ascii=False) + "\n")
                n["decisions"] += 1
        manifest = {"created": now_iso(), "spec_release": SPEC_RELEASE, "source_sha256": meta(con, "source_sha256"),
                    "counts": dict(n), "system_prompt": SYSTEM,
                    "runs": [r["run_key"] for r in con.execute("SELECT run_key FROM validation_run ORDER BY validated_at")],
                    "format": "one JSON object per line with OpenAI-style 'messages' (system / user / assistant); findings carry "
                              "'label' = unreviewed | confirmed | rejected | needs_sme | resolved_by_v2026_5 | recorded"}
    (out / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Training data written to {out}: " + ", ".join(f"{k} {v:,}" for k, v in n.items()))
    return 0
