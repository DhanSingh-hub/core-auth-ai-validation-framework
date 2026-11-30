"""Easy-read defect sheet: only the defects of a validated run - what the AI team must correct - in plain words, with ONE
example test case each: its test data file and line, where the defect is, the actual and the expected value, what is wrong
and what the AI review decided, and where to check it by hand in the ATL105 Message Format Specifications PDF (2026-3) and
in the compendium. The other test cases with the same defect are listed by name only. Points to confirm with BUYPASS / SME,
values awaited from the client and findings the AI review rejected are not listed; they stay in the technical sheet.

Nothing in the sheet is typed by hand. It is rendered from the knowledge base: the validator's findings with their details
(computed by the validator when the run is validated and stored with each finding), the AI / SME review results, the
compendium rules, and the pages of the ATL105 PDFs. Every ATL105 sentence it quotes was found word for word on the PDF page
it names, and check-citations verifies those quotes, the compendium rules and the compendium pages again.
"""

import os
import re
from collections import Counter, defaultdict
from pathlib import Path
from urllib.parse import quote as urlquote

from kb_store import (MANUAL_SPEC, MSGSPEC_DIR, MSGSPECS, PDF_PATH, connect, ensure_schema, jdump, jload, sha256_file,
                      spec_sq)

EASY_MARK = "<!-- ATL105-KB:EASY-READ -->"
NOT_SHOWN = ("INTENDED", "AI_NA", "INFO", "SCOPE")  # not defects: intended violations of negative tests, information
OTHER_SPEC = "2026-4"
SECTIONS = ("fix", "ask", "wait", "not")  # where the validator's category and the AI / SME verdict put a finding
RESULT = "\u274c Defect - fix needed"
HIDDEN = {  # what the defects-only sheet leaves out (it stays in the technical sheet): section -> (one, many)
    "ask": ("point to confirm with BUYPASS / SME", "points to confirm with BUYPASS / SME"),
    "wait": ("kind of value awaited from the client or at run time", "kinds of value awaited from the client or at run time"),
    "not": ("finding the AI review checked and rejected", "findings the AI review checked and rejected"),
}
VERDICT_WORDS = {"REJECTED": "rejected it", "NEEDS_SME": "could not decide it from ATL105 (BUYPASS / SME to confirm)",
                 "NOT_IN_COMPENDIUM": "found no compendium rule for it", "RESOLVED_BY_V2026_5": "found it answered by v2026-5",
                 "CONFIRMED": "confirmed it"}
VERDICT_PAST = {"REJECTED": "rejected", "NEEDS_SME": "sent to BUYPASS / SME", "NOT_IN_COMPENDIUM": "found to have no compendium rule",
                "RESOLVED_BY_V2026_5": "answered by v2026-5", "CONFIRMED": "confirmed"}
# Plain-words explanation of a defect kind, used when the validator's sheet group has no BA explanation of its own.
PLAIN = {
    "D-02": "Optional fields of the standard message block (Segment 100) are filled although their condition does not "
            "apply, or with a value that does not have the field's format - for example an Approval Number on a new "
            "authorization, or a value in the PIN block field that is not a PIN block.",
    "D-04": "A field of a data segment does not have the character type or length that ATL105 Chapter 13 gives it.",
    "D-05": "The Segment Length written in the message does not match the number of characters the segment really has.",
    "D-06": "The test data file sends another value than the test case it was generated from.",
    "D-07": "The test data does not meet a check that its own test case writes down.",
    "D-08": "A Variable Information table number is not one of the table numbers ATL105 defines.",
    "D-09": "A negative test must break exactly one rule, so that a decline can only come from that rule. This request also "
            "breaks another ATL105 rule, so the cause of a decline cannot be told.",
    "D-10": "The Sequence Number identifies a transaction of a terminal. The validator found the same number used twice for "
            "new transactions on the same terminal.",
    "D-11": "A value in Segment 100, 111, 130 or 105 breaks an ATL105 rule; the finding names the rule.",
    "D-12": "A data segment is longer than its ATL105 maximum or does not follow its layout.",
    "D-15": "A positive boundary test must send a valid value exactly at the documented limit and expect it to be accepted. "
            "Here the value is not at the limit or is not a valid value, so the test does not prove the boundary.",
    "C-01": "Two test cases send the same request but expect different results - they cannot both be right.",
    "C-04": "The test does not say which Response Code (the host's answer) it expects for a step, or it accepts several "
            "different codes, so the test cannot fail for the right reason.",
    "C-08": "Two test cases send exactly the same request (only the Sequence Number differs). Any difference between them "
            "can only come from the device or the response side.",
    "I-05": "The Totals Request carries the hardware, software and firmware versions of the terminal. The generator made "
            "them up; the client must supply the versions of the certified device.",
    "I-11": "The value is a declared stand-in that the test harness replaces at run time with a value from the previous "
            "response.",
    "I-12": "The value is a declared stand-in in the field's own format, used until the client supplies the real value.",
    "S-01": "For a stored card (credential on file, entry mode 10) ATL105 does not say clearly in which format the expiry "
            "date is sent - BUYPASS must confirm.",
    "S-02": "Which totals bucket an Authorization Only belongs to after the flow must be confirmed with BUYPASS.",
    "S-05": "A point the validator cannot decide from ATL105 alone; the finding says what BUYPASS or an SME must confirm.",
    "S-06": "After a Merchandise Return the net totals amount is negative, but ATL105 does not say how a negative amount "
            "is written - BUYPASS must confirm.",
}
GLOSSARY = [
    ("Test case (TC)", "What a test does and what it expects - one line of `test_cases/test_cases.jsonl`."),
    ("Test data (TD)", "The message a test sends to the BUYPASS host, one file per step in `test_data/`."),
    ("Step", "A test can send several messages: step 1 is usually the original transaction (for example a purchase), "
             "step 2 a follow-on (for example the reversal that cancels it)."),
    ("Segment", "A block of the message. Segment 100 (Standard Message Data Segment) is in every request; Segment 111 "
                "(Variable Information Data Segment) carries numbered information tables."),
    ("Element / field", "One value of the message, numbered and described in ATL105 Chapter 13 (for example Element 12, "
                        "Card Discretionary Block Data)."),
    ("Table", "A numbered piece of information inside Segment 111, described in ATL105 Appendix I (for example Table 005, "
              "Point-of-Service Entry Mode: how the card was read)."),
    ("Response Code", "The host's answer to a request (approved, declined, ...), Element 83."),
    ("Reversal / void", "A follow-on message that cancels an earlier transaction; it must repeat the original's data."),
    ("MMYY / YYMM", "A card expiry date written month-year (0928 = September 2028) or year-month (2809)."),
    ("Totals Request", "A message with the count and amount of the terminal's transactions, per card type."),
    ("Placeholder / stand-in", "A made-up value the generator uses until the client supplies the real one."),
    ("Validator / AI review", "The validator is the automatic ATL105 checker; the AI review is Copilot re-checking the "
                              "validator's findings against the ATL105 compendium."),
]
SHORT_NAME = re.compile(r"^BUYPASS ATL105 (MasterCard Credit|Data Element Validation|Terminal & Host Operations) "
                        r"(MERCHANT \d+ (\([^)]*\) |POS (– )?)?)?")


# ------------------------------------------------------------------------------------------------------ ATL105 PDF pages
def spec_ready(con, rel=MANUAL_SPEC):
    return bool(con.execute("SELECT 1 FROM msgspec_page WHERE release = ? LIMIT 1", (rel,)).fetchone())


def locate(con, text, rel=MANUAL_SPEC, near=None, printed=None):
    """PDF page of an ATL105 release on which the text is found word for word (letters and digits; line breaks, dashes and
    quote marks ignored), or across a page break. Several pages: the one with the same printed page, else the nearest to
    'near'. -> dict(page, printed, span, also) or None. Texts shorter than 15 letters are not placed (too ambiguous)."""
    key = spec_sq(text)
    if len(key) < 15:
        return None
    hits = [dict(r) for r in con.execute("SELECT page, printed FROM msgspec_page WHERE release = ? AND instr(sq, ?) > 0 "
                                         "ORDER BY page", (rel, key))]
    span = False
    if not hits:
        prev = None
        for r in con.execute("SELECT page, printed, sq FROM msgspec_page WHERE release = ? ORDER BY page", (rel,)):
            if prev is not None and key in prev["sq"][-len(key):] + r["sq"][:len(key)]:
                hits.append({"page": prev["page"], "printed": prev["printed"]})
            prev = r
        span = bool(hits)
    if not hits:
        return None
    best = (next((h for h in hits if printed and h["printed"] == printed), None)
            or (min(hits, key=lambda h: abs(h["page"] - near)) if near else hits[0]))
    return dict(best, span=span, also=[h["page"] for h in hits if h["page"] != best["page"]])


def anchor(con, kind, key, rel=MANUAL_SPEC):
    """Page on which an element / segment / Appendix I table is defined in an ATL105 release (found when it was built)."""
    if key in (None, ""):
        return None
    key = str(int(key)) if kind == "element" and str(key).isdigit() else str(key)
    return con.execute("SELECT * FROM msgspec_anchor WHERE release = ? AND kind = ? AND key = ?", (rel, kind, key)).fetchone()


def spec_find_cmd(text=None, rel=MANUAL_SPEC, element=None, segment=None, table=None):
    """Where a text, element, segment or Appendix I table is in the ATL105 PDF of a release (for manual validation)."""
    with connect() as con:
        if not spec_ready(con, rel):
            print(f"The ATL105 {rel} PDF is not in the knowledge base - put it in {MSGSPEC_DIR} and run 'build'.")
            return 1
        found = 0
        for kind, key in (("element", element), ("segment", segment), ("table", table)):
            if key:
                a = anchor(con, kind, key, rel)
                print(f"{kind} {key}: " + (f"ATL105 {rel} PDF p.{a['page']} (printed {a['printed']}) - {a['name']}" if a
                                           else f"not defined in the ATL105 {rel} PDF"))
                found += bool(a)
        if text:
            key = spec_sq(text)
            rows = con.execute("SELECT page, printed, text, sq FROM msgspec_page WHERE release = ? AND instr(sq, ?) > 0 "
                               "ORDER BY page", (rel, key)).fetchall() if len(key) >= 4 else []
            for r in rows[:20]:
                flat = re.sub(r"\s+", " ", r["text"])
                m = re.search(r"\W*".join(re.escape(w) for w in text.split()), flat, re.I) if text.split() else None
                at = m.start() if m else 0
                print(f"ATL105 {rel} PDF p.{r['page']} (printed {r['printed'] or '-'}): ...{flat[max(0, at - 60):at + 160]}...")
            if len(rows) > 20:
                print(f"... and {len(rows) - 20} more pages")
            if not rows:
                print(f"'{text}' is not word for word in the ATL105 {rel} PDF")
            found += len(rows)
    return 0 if found else 1


# ------------------------------------------------------------------------------------------------------ finding details
def group_index(vr, env):
    """The defect groups of the run's sheet (validator texts, as installed for the run) -> ([group], {id(finding): n})."""
    groups, where = [], {}
    for n, (g, label, fs) in enumerate(vr.sheet_groups(env.tcs), 1):
        ba = g.get("ba")
        groups.append({"n": n, "title": vr.group_title(g, label), "ba": ba.format(label=label) if ba else None,
                       "priority": g["priority"], "accept": list(g.get("accept") or []), "ids": sorted(g["ids"])})
        for _, f in fs:
            where[id(f)] = n
    return groups, where


def place_of(vr, t, f, run_dir):
    """Where a finding is: test data file(s) with the line(s) of the field and its JSON path, or test case record fields."""
    fld = f.get("field") or ""
    if fld.startswith("test case"):
        try:
            paths = vr.record_path(t, f)
        except (KeyError, IndexError, TypeError, AttributeError):
            paths = [fld[len("test case "):]]
        return {"kind": "record", "paths": paths}
    m = re.match(r"(TD-\S+?\.json) -> (.+)$", fld)
    every = re.match(r"(.+?) -> (\w+)(?: -> ([^(]+?))? \(every [^)]*\)$", fld)
    if m:
        steps, path = [k for k, v in t.files.items() if v == m.group(1)], m.group(2)
        if f["rule"] == "X_OPTIONAL_FIELD_CONDITION":
            path += " -> " + ", ".join(k for label, k, _ in vr.OPT_FIELDS if f"{label} '" in f["why"])
    elif every:
        seg, key = every.group(1), every.group(2)
        steps = ([k for k in sorted(t.files) if vr.flat(((t.msgs.get(k) or {}).get(seg) or {}).get(key)) == str(f["value"])]
                 or [k for k in sorted(t.files) if key in ((t.msgs.get(k) or {}).get(seg) or {})])
        path = f"{seg} -> {key}" + (f" -> {every.group(3)}" if every.group(3) else "")
    else:
        return {"kind": "text", "text": fld}
    parts = [p.strip() for p in path.split(" -> ")]
    files = []
    for n in steps:
        p = run_dir / "test_data" / t.files[n]
        keys = next((ks for part in reversed(parts) for ks in [[re.sub(r"\s*\(.*\)$", "", k).strip() for k in part.split(",")]]
                     if all(vr.line_of(p, k) for k in ks)), [])
        files.append({"step": n, "file": t.files[n], "lines": [vr.line_of(p, k) for k in keys]})
    return {"kind": "td", "path": parts, "files": files}


def excerpt_of(vr, env, t, f, place, cache):
    """The lines of the finding's test data file that the validator changes for its defect: actual line and expected
    line(s), from the validator's expected test data."""
    steps = [x["step"] for x in place.get("files", [])] or ([f["step"]] if f.get("step") in t.files else [])
    out = []
    for n in steps:
        if (id(t), n) not in cache:
            try:
                cache[(id(t), n)] = vr.expected_td(t, n, env.run)[2]
            except (OSError, KeyError, IndexError, TypeError, ValueError, AttributeError):
                cache[(id(t), n)] = []
        for line_no, old, new, ids in cache[(id(t), n)]:
            if f["defect"] in ids:
                pad = min(len(x) - len(x.lstrip()) for x in new)
                out.append({"step": n, "file": t.files[n], "line": line_no, "actual": old.strip() if old is not None else None,
                            "expected": [x[pad:] for x in new], "ids": sorted(ids)})
    return out[:6]


def atl_refs(vr, env, f):
    """ATL105 sentences behind the finding (the validator's verified references): section, PDF page and printed page in the
    validator's release, and the exact text."""
    cat = env.refs.catalog
    rids = vr.tdv.uniq(list(f.get("refs") or []) + (["S12.38-TLV"] if f["rule"] == "X_BASIS_CONTEXT" else [])
                       + [r for r, (_, _, txt) in cat.items() if len(txt) > 40 and txt in (f.get("fix") or "")])
    out = []
    for r in rids:
        if r in cat:
            sec, page, text = cat[r]
            out.append({"rid": r, "section": sec, "page": page, "printed": env.spec.printed(page), "text": text,
                        "release": getattr(env.spec, "version", "?")})
    return out[:5]


def finding_detail(vr, env, t, f, group_of, cache):
    """Everything the easy-read sheet shows about one validator finding, computed with the validator's own functions."""
    d = {"group": group_of.get(id(f))}
    try:
        d["place"] = place_of(vr, t, f, env.run)
    except (OSError, KeyError, IndexError, TypeError, ValueError, AttributeError):
        d["place"] = {"kind": "text", "text": f.get("field") or ""}
    for key, fn in (("actual", vr.finding_actual), ("expected", vr.finding_expected)):
        try:
            d[key] = fn(t, f)
        except (OSError, KeyError, IndexError, TypeError, ValueError, AttributeError):
            d[key] = None
    if f["cat"] not in NOT_SHOWN:
        d["excerpt"] = excerpt_of(vr, env, t, f, d["place"], cache)
        d["atl"] = atl_refs(vr, env, f)
        path = d["place"].get("path") or []
        if path:
            d["seg"] = vr.SEG_NUMBER.get(path[0])
        d["tables"] = sorted(set(re.findall(r"\bTable (\d{3})\b", " ".join(str(f.get(k) or "") for k in ("title", "label",
                                                                                                        "field")))))[:2]
    return d


def detail_fn(vr, env):
    """-> (groups, detail(t, f)) for one validated run part (call after the run's groups are installed)."""
    groups, group_of = group_index(vr, env)
    cache = {}
    return groups, lambda t, f: finding_detail(vr, env, t, f, group_of, cache)


def backfill(con, run_key):
    """Details of a run recorded before they were stored with each finding: re-validate its folder once with the same
    validator steps as validate-run and store them, matched by finding id; the ledger snapshot is rewritten with them.
    -> (matched, not matched, message)."""
    import kb_runs
    run = con.execute("SELECT * FROM validation_run WHERE run_key = ?", (run_key,)).fetchone()
    run_dir = Path(run["run_folder"])
    tc_file = run_dir / "test_cases" / "test_cases.jsonl"
    if not tc_file.exists():
        return 0, None, f"run folder {run_dir} is not there any more - the sheet shows the recorded values only"
    if run["test_cases_sha256"] and sha256_file(tc_file) != run["test_cases_sha256"]:
        return 0, None, f"{tc_file} changed since the run was recorded - validate the run again"
    print(f"  re-validating {run_dir} once to store the details of each finding ...", flush=True)
    vr = kb_runs.load_validator()
    env = vr.validate_run(run_dir)
    kb_runs.apply_stand_ins(vr, env, run_dir)
    kb_runs.install_groups(vr, run["part"], None, [], [])
    groups, detail = detail_fn(vr, env)
    have = {r["uid"] for r in con.execute("SELECT uid FROM finding WHERE run_key = ? AND origin = 'validator'", (run_key,))}
    done = 0
    for t in env.tcs:
        for i, f in enumerate(t.findings):
            uid = kb_runs.finding_uid(run_key, t, i, f)
            if uid in have:
                con.execute("UPDATE finding SET detail = ? WHERE uid = ?", (jdump(detail(t, f)), uid))
                done += 1
    con.execute("UPDATE validation_run SET groups = ? WHERE run_key = ?", (jdump(groups), run_key))
    con.commit()
    kb_runs.write_ledger(con, run_key)
    missing = len(have) - done
    return done, missing, (f"{missing} recorded finding(s) not found again (validator or run changed since)" if missing
                           else "every recorded finding matched")


# ------------------------------------------------------------------------------------------------------ rendering helpers
def esc(text):
    """One table cell / line: newlines folded, pipes escaped once (validator texts may already escape them)."""
    return re.sub(r"(?<!\\)\|", r"\\|", re.sub(r"\s*[\r\n]+\s*", " ", str(text or "")))


def link(target, out_dir, anchor_=""):
    rel = os.path.relpath(target, out_dir).replace("\\", "/")
    return "/".join(urlquote(p) for p in rel.split("/")) + anchor_


def short_name(name):
    return SHORT_NAME.sub("", name or "")


def step_of(fname):
    m = re.search(r"\.step(\d+)\.", fname or "")
    return int(m.group(1)) if m else 1


def printed_txt(p):
    return f" (printed {p})" if p else ""


def easy_path(sheet):
    sheet = Path(sheet)
    return sheet.with_name(sheet.stem.replace("_Demo_Sheet", "_Sheet") + "_Easy_Read.md")


def technical_numbers(sheet):
    """'## Defect k: title' headings of the technical sheet -> {title: k}, to link each problem to its technical section."""
    try:
        text = Path(sheet).read_text(encoding="utf-8")
    except OSError:
        return {}
    return {m.group(2).strip(): int(m.group(1)) for m in re.finditer(r"(?m)^## Defect (\d+): (.+)$", text)}


def latest_review(reviews, f):
    """The active AI / SME review that applies to a validator finding: same test case and defect id, about the whole
    defect id or about the finding's own validator rule (the same choice as the training label)."""
    for r in reviews.get((f["tc_id"], f["defect_id"]), []):
        if not r["rule"] or r["rule"] == f["rule"]:
            return r
    return None


def section_of(category, verdict):
    if verdict in ("REJECTED", "RESOLVED_BY_V2026_5"):
        return "not"
    if verdict in ("NEEDS_SME", "NOT_IN_COMPENDIUM"):
        return "ask"
    if category == "INPUT":
        return "wait"
    if category == "SME" and verdict != "CONFIRMED":
        return "ask"
    return "fix"


# ------------------------------------------------------------------------------------------------------ problems (cards)
def build_cards(con, run):
    """One card per problem: a sheet group and validator rule (a group with several rules gives one card per rule). An AI /
    SME verdict moves only the test cases it was given for: when it puts them in another section than the validator's
    category does (for example REJECTED -> not a defect), they get a card of their own, and the test cases nobody reviewed
    stay in the validator's section with a note that gives that verdict. The example of a card is the test case the AI
    review looked at (latest review first), else the first test case of the run. Every section is built (the sheet shows
    the 'fix' cards and counts the others)."""
    key = run["run_key"]
    groups = {g["n"]: g for g in jload(run["groups"], []) or []}
    reviews = defaultdict(list)
    for r in con.execute("SELECT * FROM finding WHERE run_key = ? AND origin != 'validator' AND reviewer_status != "
                         "'superseded' ORDER BY id DESC", (key,)):
        reviews[(r["tc_id"], r["defect_id"])].append(r)
    rejected = defaultdict(set)
    for r in con.execute("SELECT tc_id, defect_id FROM finding WHERE run_key = ? AND origin = 'validator' AND "
                         "reviewer_status = 'rejected'", (key,)):
        rejected[r["tc_id"]].add(r["defect_id"])
    tcs = {r["tc_id"]: r for r in con.execute("SELECT * FROM run_test_case WHERE run_key = ?", (key,))}
    rows = con.execute("SELECT * FROM finding WHERE run_key = ? AND origin = 'validator' AND category NOT IN (%s) ORDER BY id"
                       % ",".join("?" * len(NOT_SHOWN)), (key, *NOT_SHOWN)).fetchall()
    by = defaultdict(list)
    for f in rows:
        d = jload(f["detail"], {}) or {}
        by[(d.get("group") or 10_000, f["defect_id"] if not d.get("group") else "", f["rule"])].append((f, d))
    multi = Counter(k[:2] for k in by)
    line = lambda x: (tcs[x[0]["tc_id"]]["line"] or 0) if x[0]["tc_id"] in tcs else 0  # noqa: E731
    cards = []
    for fam, ((gn, did, rule), fs) in enumerate(sorted(by.items(), key=lambda kv: (kv[0][0], kv[0][1],
                                                                                  -len({f["tc_id"] for f, _ in kv[1]})))):
        g = groups.get(gn) or {}
        default = section_of(fs[0][0]["category"], None)
        split = defaultdict(list)
        for f, d in fs:
            rv = latest_review(reviews, f)
            split[section_of(f["category"], rv["verdict"]) if rv else default].append((f, d, rv))
        for sec, xs in sorted(split.items(), key=lambda kv: kv[0] != default):
            # the latest review, preferring the test case its reason was written for over the copies made by --also-tcs
            with_review = sorted([x for x in xs if x[2]], key=lambda x: (not (x[2]["why"] or "").startswith("Same as "),
                                                                         x[2]["id"]), reverse=True)
            f, d, rv = with_review[0] if with_review else min(xs, key=lambda x: (line(x), x[0]["step"] or 0, x[0]["id"]))
            others = defaultdict(set)
            for o, _, orv in xs:
                if o["tc_id"] != f["tc_id"]:
                    others[o["tc_id"]].add(orv["verdict"] if orv else None)
            title = g.get("title") or f["title"]
            if multi[(gn, did)] > 1 or not g:
                title = f["title"] if not g else f"{f['title']} ({g.get('title')})"
            cards.append(dict(section=sec, title=title, group=g, rule=rule, f=f, d=d, review=rv, others=others,
                              priority=g.get("priority") or "Medium", count=len({x["tc_id"] for x, _, _ in xs}),
                              tc=tcs.get(f["tc_id"]), ex_steps=[x["step"] for x, _, _ in xs if x["tc_id"] == f["tc_id"]],
                              family=fam, default=sec == default, rejected=rejected.get(f["tc_id"], set())))
    news = defaultdict(list)  # NEW_DEFECT results of the same defect and field (e.g. one recorded with --also-tcs): one card
    for r in con.execute("SELECT * FROM finding WHERE run_key = ? AND origin != 'validator' AND reviewer_status != "
                         "'superseded' AND verdict = 'NEW_DEFECT' ORDER BY id", (key,)):
        news[(r["defect_id"], r["field"])].append(r)
    for (did, field), rs in news.items():
        r = rs[0]
        target = re.sub(r"\s*\(.*?\)", "", re.split(r"->|→", field or "")[-1]).strip() or r["title"]
        same = [c for c in cards if c["f"]["defect_id"] == did and c["group"]]
        one = same[0]["group"] if same and len({c["rule"] for c in same}) == 1 else {}
        title = (f"{one['title']} - more test cases found by the AI review" if one else
                 f"{target} ({same[0]['group']['title']}) - found by the AI review" if same else
                 f"{target} - new defect found by the AI review")
        cards.append(dict(section="fix", title=title, group=one, rule=None, f=r, d={}, review=r,
                          others={x["tc_id"]: {"NEW_DEFECT"} for x in rs[1:] if x["tc_id"] != r["tc_id"]},
                          priority=one.get("priority") or "High", count=len({x["tc_id"] for x in rs}) if len(rs) > 1 else None,
                          tc=tcs.get(r["tc_id"]), ex_steps=[r["step"]] if r["step"] else [], new=True, family=None,
                          default=True, rejected=set()))
    prio = {"High": 0, "Medium": 1, "Low": 2}
    confirmed = lambda c: c["review"] is not None and c["review"]["verdict"] in ("CONFIRMED", "NEW_DEFECT")  # noqa: E731
    cards.sort(key=lambda c: (SECTIONS.index(c["section"]), prio.get(c["priority"], 1), not confirmed(c),
                              c["group"].get("n", 10_000), -(c["count"] or 0)))
    return cards, tcs


# ------------------------------------------------------------------------------------------------------ rendering
def where_md(card, run_dir, out):
    f, d = card["f"], card["d"]
    place = d.get("place") or {}
    if card.get("new"):  # an AI review result: the line of its field in the test data file of its step
        key = re.sub(r"\s*\(.*?\)", "", re.split(r"->|→", f["field"] or "")[-1]).strip()
        files = [x for x in (jload(card["tc"]["td_files"], []) if card["tc"] else []) if f["step"] and step_of(x) == f["step"]]
        try:
            n = next((i for i, s in enumerate((run_dir / "test_data" / files[0]).read_text(encoding="utf-8").splitlines(), 1)
                      if f'"{key}":' in s), None) if files and key else None
        except OSError:
            n = None
        if not n:
            return esc(f["field"] or "-")
        from kb_runs import element_index, field_element
        parts = [p.strip() for p in re.split(r"->|→", f["field"])]
        el = field_element(f["field"], element_index(card["con"]))
        return (f"step {f['step']}, [{files[0]} line {n}]({link(run_dir / 'test_data' / files[0], out, '#L' + str(n))}) → "
                + " → ".join(f"`{p}`" if i else p for i, p in enumerate(parts)) + (f" - this is Element {el} of ATL105" if el else ""))
    if place.get("kind") == "td":
        bits = []
        for x in place.get("files", []):
            lines = [n for n in x.get("lines") or [] if n]
            where = (f"step {x['step']}, [{x['file']} line {lines[0]}]({link(run_dir / 'test_data' / x['file'], out, '#L' + str(lines[0]))})"
                     if lines else f"step {x['step']}, [{x['file']}]({link(run_dir / 'test_data' / x['file'], out)})")
            bits.append(where)
        seg = d.get("seg")
        path = " → ".join(f"`{p}`" if i else p + (f" (Segment {seg})" if seg else "") for i, p in enumerate(place["path"]))
        el = (jload(f["compendium_rules"], {}) or {}).get("element")
        return "; ".join(bits) + " → " + path + (f" - this is Element {el} of ATL105" if el else "")
    if place.get("kind") == "record":
        line = (card["tc"] or {})["line"] if card["tc"] else None
        rec = link(run_dir / "test_cases" / "test_cases.jsonl", out, f"#L{line}" if line else "")
        return f"the test case record ([test_cases.jsonl line {line}]({rec})) → " + ", ".join(f"`{p}`" for p in place["paths"])
    return esc(place.get("text") or f["field"] or "-")


def td_md(card, run_dir, out):
    tc = card["tc"]
    files = jload(tc["td_files"], []) if tc else []
    if not files:
        return "no test data file (the test case has no request)"
    steps = set(card["ex_steps"]) or {card["f"]["step"]}
    return " · ".join((f"**step {step_of(x)}: [{x}]({link(run_dir / 'test_data' / x, out)})**" if step_of(x) in steps
                       else f"step {step_of(x)}: [{x}]({link(run_dir / 'test_data' / x, out)})") for x in files)


def spec_md(con, card, out):
    """Where to check the problem by hand: ATL105 2026-3 PDF pages (sentences found word for word, definitions of the
    element / segment / table) and the compendium (rules and pages). A link to the page ends each line, after the quote,
    so that check-citations can read the quote."""
    f, d, rel, new = card["f"], card["d"], MANUAL_SPEC, card.get("new")
    pdf = {r: link(MSGSPEC_DIR / MSGSPECS[r][0], out) for r in MSGSPECS}
    comp = link(PDF_PATH, out)
    if new:  # an AI review result: the element of the field it names
        from kb_runs import element_index, field_element
        el = field_element(f["field"], element_index(con))
    else:
        el = (jload(f["compendium_rules"], {}) or {}).get("element")
    L = []
    if not spec_ready(con, rel):
        L.append(f"- The ATL105 {rel} PDF is not in the knowledge base yet (run `atl105_kb.py build`), so no PDF page is given.")
    else:
        for a in d.get("atl") or []:
            loc = locate(con, a["text"], rel, near=a.get("page"), printed=a.get("printed"))
            if loc:
                L.append(f"- **ATL105 {rel}, PDF p.{loc['page']}**{printed_txt(loc['printed'])}, {esc(a['section'])}: "
                         f"\"{esc(a['text'])}\"" + (" (the sentence runs on to the next page)" if loc["span"] else "")
                         + f" - [open PDF]({pdf[rel]}#page={loc['page']})")
                continue
            other = locate(con, a["text"], OTHER_SPEC, near=a.get("page"), printed=a.get("printed")) \
                if spec_ready(con, OTHER_SPEC) else None
            if other:
                L.append(f"- Not word for word in the {rel} PDF (text of a later release): **ATL105 {OTHER_SPEC}, PDF "
                         f"p.{other['page']}**{printed_txt(other['printed'])}, {esc(a['section'])}: \"{esc(a['text'])}\" - "
                         f"[open PDF]({pdf[OTHER_SPEC]}#page={other['page']})")
        targets = [("element", el, "Element")] if el else ([("segment", d.get("seg"), "Segment")] if d.get("seg") else [])
        tables = re.findall(r"\bTable (\d{3})\b", f["field"] or "") if new else list(d.get("tables") or [])
        targets += [("table", t, "Table") for t in dict.fromkeys(tables)]
        for kind, k, word in targets:
            a = anchor(con, kind, k, rel)
            if a:
                L.append(f"- **ATL105 {rel}, PDF p.{a['page']}**{printed_txt(a['printed'])}: definition of {word} {k} "
                         f"{esc(a['name'])} (format, length and values) - [open PDF]({pdf[rel]}#page={a['page']})")
                continue
            b = anchor(con, kind, k, OTHER_SPEC) if spec_ready(con, OTHER_SPEC) else None
            if b:
                L.append(f"- {word} {k} is not defined in the {rel} PDF - it is new in a later release: **ATL105 {OTHER_SPEC}, "
                         f"PDF p.{b['page']}**{printed_txt(b['printed'])}, {esc(b['name'])} - "
                         f"[open PDF]({pdf[OTHER_SPEC]}#page={b['page']})")
                continue
            heading = con.execute({"element": "SELECT heading FROM element WHERE element_no = ?",
                                   "segment": "SELECT heading FROM segment WHERE seg_no = ?",
                                   "table": "SELECT heading FROM info_table WHERE table_key = 'I-' || ?"}[kind], (k,)).fetchone()
            newer = heading and re.search(r"\(new v(20\d\d-\d+)\)", heading[0])
            L.append(f"- {word} {k} is not defined in the ATL105 {rel} or {OTHER_SPEC} PDF"
                     + (f" - the compendium marks it as new in v{newer.group(1)}, so check it in the compendium below"
                        if newer else " - check it in the compendium below"))
    rv = card["review"]
    rules = []
    if rv:
        m = jload(rv["compendium_rules"], {}) or {}
        src = m.get("quote_source")
        if rv["quote"] and src and src.startswith("compendium p."):
            L.append(f"- **{src}** [AI review]: \"{rv['quote']}\" - [open compendium]({comp}#page={src.split('.')[-1]})")
        elif rv["quote"] and src and src.startswith("ATL105 "):
            pm = re.match(r"ATL105 (\S+), PDF p\.(\d+)", src)
            L.append(f"- **{src}** [AI review]: \"{rv['quote']}\" - [open PDF]({pdf.get(pm.group(1), pdf[MANUAL_SPEC])}#page="
                     f"{pm.group(2)})")
        elif rv["quote"] and src:
            row = con.execute("SELECT compendium_page FROM spec_rule WHERE rule_id = ?", (src,)).fetchone()
            if row:
                L.append(f"- **{src}** (compendium p.{row['compendium_page']}) [AI review]: \"{rv['quote']}\" - "
                         f"[open compendium]({comp}#page={row['compendium_page']})")
        rules += m.get("basis") or []
    if not new:
        rules += (jload(f["compendium_rules"], {}) or {}).get("basis") or []
    for rid in list(dict.fromkeys(rules))[:4]:
        row = con.execute("SELECT text, compendium_page FROM spec_rule WHERE rule_id = ?", (rid,)).fetchone()
        if row:
            L.append(f"- **{rid}** (compendium p.{row['compendium_page']}): \"{esc(row['text'])}\" - "
                     f"[open compendium]({comp}#page={row['compendium_page']})")
    e = con.execute("SELECT name, compendium_page FROM element WHERE element_no = ?", (el,)).fetchone() if el else None
    if e:
        L.append(f"- **Compendium p.{e['compendium_page']}**: Element {el} {esc(e['name'])}, the field in the compendium - "
                 f"[open compendium]({comp}#page={e['compendium_page']})")
    tables = re.findall(r"\bTable (\d{3})\b", f["field"] or "") if new else d.get("tables") or []
    for t in dict.fromkeys(tables):
        it = con.execute("SELECT name, compendium_page FROM info_table WHERE table_key = ?", (f"I-{t}",)).fetchone()
        if it:
            L.append(f"- **Compendium p.{it['compendium_page']}**: Table {t} {esc(it['name'])}, the table in the compendium - "
                     f"[open compendium]({comp}#page={it['compendium_page']})")
    return L or ["- No ATL105 sentence is attached to this finding - read the reason above."]


def change_ids(lines):
    """Defect ids of the validator's '// <ids>: note' comments on expected test data lines."""
    ids = set()
    for x in lines:
        if "  // " in x:
            for part in x.split("  // ", 1)[1].split("; "):
                head = part.split(":")[0].strip()
                if re.fullmatch(r"[A-Z]+-\d{2}(?:/[A-Z]+-\d{2})*", head):
                    ids |= set(head.split("/"))
    return ids


def excerpt_md(card):
    """Actual and expected lines of the example's test data. A line whose expected value also carries another finding of
    the test case that the AI review rejected is left out - its expected value would contradict that verdict."""
    own = card["f"]["defect_id"]
    ex = [x for x in card["d"].get("excerpt") or [] if not ((change_ids(x["expected"]) - {own}) & card["rejected"])]
    if not ex:
        return []
    L = [f"**The test data lines - actual, then expected** (`{ex[0]['file']}`):", "", "```jsonc"]
    for x in ex:
        if x["file"] != ex[0]["file"]:
            L.append(f"// ---- {x['file']}")
        L += ([f"// line {x['line']} - actual", x["actual"]] if x["actual"] is not None
              else [f"// not in the file - to add after line {x['line']}"])
        L += ["// expected"] + x["expected"]
    return L + ["```", ""]


def n_of(n, one, many=None):
    return f"{n:,} {one if n == 1 else many or one + 's'}"


def tcs_of(cards):
    return {x for c in cards for x in [c["f"]["tc_id"], *c["others"]] if x}


def review_cell(card, related):
    """AI review column of the overview: the card's own verdict, or the verdict on another test case of the same finding."""
    if card.get("new"):
        return "found by the AI review"
    if card["review"]:
        return card["review"]["verdict"].lower()
    seen = [c for c in related if c["review"]]
    return "not reviewed" + "".join(f" - the same finding was {VERDICT_PAST.get(c['review']['verdict'], c['review']['verdict'])}"
                                    f" on {c['f']['tc_id']}" for c in seen)


def others_md(card, run_dir, out, total):
    others = card["others"]
    if not others:
        return []
    tcs = card["tcs_all"]
    n = len(others)
    head = f"The other {n_of(n, 'test case')} with the same defect"
    if n + 1 >= 0.9 * total and total > 20:
        return [f"{head}: almost every test case of this part ({n + 1:,} of {total:,}) - see `Defects_in_the_run.csv` for "
                "the full list.", ""]
    ids = sorted(others, key=lambda i: (tcs.get(i)["line"] or 0) if tcs.get(i) else 0)
    reviewed = any(v - {None} for v in others.values())
    if n > 150:
        return [f"<details><summary>{head} (ids only - click to open)</summary>", "",
                ", ".join(f"{i} ({tcs[i]['display_id']})" if tcs.get(i) and tcs[i]["display_id"] else i for i in ids), "",
                "</details>", ""]
    L = [f"<details><summary>{head} (names only - click to open)</summary>", "",
         "| Test case | Scenario | Test name" + (" | AI review |" if reviewed else " |"), "|---|---|---|" + ("---|" if reviewed else "")]
    for i in ids:
        t = tcs.get(i)
        line = t["line"] if t else None
        cell = f"[{i}]({link(run_dir / 'test_cases' / 'test_cases.jsonl', out, f'#L{line}')})" if line else i
        L.append(f"| {cell} | {esc(t['display_id']) if t else ''} | {esc(short_name(t['name'])) if t else ''} |"
                 + (f" {', '.join(sorted(v for v in others[i] if v)) or 'not reviewed'} |" if reviewed else ""))
    return L + ["", "</details>", ""]


def notes_md(card, related, numbers):
    """What the AI review decided for other test cases with the same validator finding. Their cards are not in the
    defects-only sheet (or have another number), so the verdict and its reason are given here."""
    L = []
    if card["default"] and card["others"]:
        for c in related:
            rv = c["review"]
            if rv:
                where = f" (defect [{numbers[id(c)]}](#p{numbers[id(c)]}))" if id(c) in numbers else ""
                L += [f"**Note:** the AI review checked this same validator finding on {c['f']['tc_id']}{where} and "
                      f"{VERDICT_WORDS.get(rv['verdict'], rv['verdict'])} ({rv['confidence']} confidence): {esc(rv['why'])} "
                      "The test cases of this defect were not reviewed one by one - check whether that reason applies to "
                      "each of them.", ""]
    if not card["default"]:
        for c in related:
            if c["default"]:
                where = (f"they are under defect [{numbers[id(c)]}](#p{numbers[id(c)]})" if id(c) in numbers
                         else f"they are {HIDDEN[c['section']][1]} in the technical sheet")
                L += [f"The validator reports the same finding for {n_of(c['count'], 'more test case')}; they were not "
                      f"reviewed one by one, so {where}.", ""]
    return L


def card_md(con, k, card, run_dir, out, tech, tech_name, total, related=(), numbers=None, vrel=None):
    f, d, rv, tc = card["f"], card["d"], card["review"], card["tc"]
    if card.get("new"):
        how = "found by the AI review (not by the validator)"
    elif rv:
        how = f"AI review: {rv['verdict']} ({rv['confidence']} confidence)"
    else:
        how = "found by the validator - not reviewed by the AI"
    g = card["group"]
    tk = tech.get(g.get("title")) if g else None
    ids = f"{f['defect_id']}" + (f" / {card['rule']}" if card["rule"] else "")
    pages = (lambda s: re.sub(r"(?<!20\d\d-\d )\bPDF p\.(\d+)", rf"{vrel} PDF p.\1", s)) if vrel and vrel != MANUAL_SPEC \
        else (lambda s: s)
    L = [f'<a id="p{k}"></a>', "", f"### {k}. {esc(card['title'])}", "",
         f"**Result:** {RESULT} - {how} · **Test cases with this defect:** {card['count'] or 'see below'} · **Priority:** "
         f"{card['priority']} · **Defect id:** {ids}"
         + (f" · technical details: [{tech_name} - Defect {tk}]({link(out / tech_name, out, f'#d{tk}')})" if tk else ""), ""]
    plain = (g.get("ba") if g else None) or PLAIN.get(f["defect_id"])
    if plain:
        L += [f"**In simple words:** {esc(plain)}", ""]
    name = f"**{f['tc_id']}**" + (f" ({tc['display_id']})" if tc and tc["display_id"] else "") + (
        f" - {esc(short_name(tc['name']))}" if tc else "")
    if tc and tc["line"]:
        name += f" ([test case line {tc['line']}]({link(run_dir / 'test_cases' / 'test_cases.jsonl', out, '#L' + str(tc['line']))}))"
    actual = d.get("actual") or ((f["value"] if card.get("new") else f"`{f['value']}`") if f["value"] else "")
    actual = "(empty)" if actual.strip() in ("", "``") else actual
    expected = d.get("expected") or (f["fix"] or "-")
    L += ["| Example | |", "|---|---|", f"| **Test case** | {name} |", f"| **Test data** | {td_md(card, run_dir, out)} |",
          f"| **Where is the issue** | {where_md(card, run_dir, out)} |", f"| **Actual** | {esc(pages(actual))} |",
          f"| **Expected** | {esc(pages(expected))} |", f"| **What is the issue** | {esc(pages(f['why'] or f['title']))} |"]
    if rv and not card.get("new"):
        L.append(f"| **AI review** | **{rv['verdict']}** ({rv['confidence']}): {esc(rv['why'])} |")
    elif card.get("new"):
        L.append(f"| **AI review** | **NEW_DEFECT** ({rv['confidence']}) - recorded by {rv['reviewer']} |")
    L.append("")
    L += excerpt_md(card)
    L += ["**Check it by hand:**", ""] + spec_md(con, card, out) + [""]
    L += notes_md(card, related, numbers or {})
    if card.get("new") and not card["others"]:
        L += ["The other test cases with this defect are named in 'What is the issue'.", ""]
    else:
        L += others_md(card, run_dir, out, total) or ([] if related and not card["default"]
                                                       else ["Only this test case has this defect.", ""])
    return L


def render(con, run, cards, tcs, parts=None):
    """The defects-only sheet of one run part: the 'fix' cards, numbered; the other sections are only counted."""
    out = Path(run["sheet"]).parent
    run_dir = Path(run["run_folder"])
    tech_name = Path(run["sheet"]).name
    tech = technical_numbers(run["sheet"])
    title_line = next((x for x in Path(run["sheet"]).read_text(encoding="utf-8").splitlines() if x.startswith("# ")), "")
    title = re.sub(r":\s*defect.*$", "", title_line[2:]).strip() or run["run_name"]
    for c in cards:
        c["tcs_all"], c["con"] = tcs, con
    total = len(tcs)
    defects = [c for c in cards if c["section"] == "fix"]
    numbers = {id(c): k for k, c in enumerate(defects, 1)}
    fam = defaultdict(list)
    for c in cards:
        if c.get("family") is not None:
            fam[c["family"]].append(c)
    related = lambda c: [o for o in fam.get(c.get("family"), []) if o is not c]  # noqa: E731
    prio = Counter(c["priority"] for c in defects)
    pdf3 = MSGSPECS[MANUAL_SPEC][0]
    L = [f"# {title} - defects explained simply", "",
         f"This is the easy-read version of [{tech_name}]({link(out / tech_name, out)}) for manual validation. It lists only "
         "the **defects** - what the AI team must correct. Every defect is shown with **one example test case**: its test "
         "data file and line, **where** the issue is, the **actual** and the **expected** value, **what** is wrong, and "
         "**where to check it** in the ATL105 specification PDF and in the compendium. Other test cases with the same "
         "defect are listed by name only.", "",
         f"Run `{run['run_name']}`, {run['part'].replace('_', ' ')} part, {total:,} test cases · run key `{run['run_key']}` · "
         f"generated from the ATL105 knowledge base - nothing in this sheet is typed by hand.", "",
         "## How to check a defect yourself", "",
         "1. Open the example's **test data** file at the line given (the link opens it) and find the field named in **Where "
         "is the issue**. Its value is the **Actual**; the **Expected** says what it should be.",
         f"2. Open the ATL105 specification [{pdf3}]({link(MSGSPEC_DIR / pdf3, out)}) at the **PDF page** given - the page "
         "number your PDF viewer shows; the page number printed in the footer is in brackets - and read the quoted "
         "sentence or the field definition. Every quoted sentence was found word for word on that page by the tool.",
         f"3. Open the [compendium]({link(PDF_PATH, out)}) at the page given and read the rule.",
         "4. If the example is right, the other test cases listed under it have the same defect.", ""]
    vrel = (run["spec_text"] or "").split(" ")[0] if "spec_text" in run.keys() else None
    if vrel and vrel != MANUAL_SPEC:
        L += [f"Page numbers: the **Check it by hand** lines give pages of the {MANUAL_SPEC} PDF. The validator reads the "
              f"{vrel} release, so page numbers inside its own texts (Actual, Expected, What is the issue) are pages of the "
              f"{vrel} PDF and are marked '{vrel} PDF p.N'; the printed page in the footer is usually the same in both.", ""]
    L += ["<details><summary>Words used in this sheet (click to open)</summary>", "", "| Word | Meaning |", "|---|---|"]
    L += [f"| {w} | {m} |" for w, m in GLOSSARY] + ["", "</details>", "", "## Defects at a glance", ""]
    L += [f"**{n_of(len(defects), 'defect')}** in {n_of(len(tcs_of(defects)), 'test case')} of the {total:,} test cases of "
          "this part · priority " + " · ".join(f"{p} {prio[p]}" for p in ("High", "Medium", "Low") if prio[p]), ""]
    if parts:
        L += ["Other parts of this run set:", ""] + [
            f"- [{p['name']}]({link(p['path'], out)}): {n_of(p['defects'], 'defect')} in {n_of(p['tcs'], 'test case')}"
            for p in parts] + [""]
    if defects:
        L += ["| # | Defect | Priority | Example test case | Test cases | AI review |", "|---:|---|---|---|---:|---|"]
        L += [f"| {k} | [{esc(c['title'])}](#p{k}) | {c['priority']} | {c['f']['tc_id']} | "
              f"{c['count'] if c['count'] is not None else '-'} | {review_cell(c, related(c))} |"
              for k, c in enumerate(defects, 1)]
    L += ["", "## Defects", "", "The test case or its test data breaks ATL105 and must be corrected by the AI team.", ""]
    if not defects:
        L += ["No defects in this part.", ""]
    for k, c in enumerate(defects, 1):
        L += card_md(con, k, c, run_dir, out, tech, tech_name, total, related(c), numbers, vrel)
    hidden = con.execute("SELECT COUNT(*) FROM finding WHERE run_key = ? AND origin = 'validator' AND category IN (%s)"
                         % ",".join("?" * len(NOT_SHOWN)), (run["run_key"], *NOT_SHOWN)).fetchone()[0]
    left_out = [f"{n_of(len(cs), *HIDDEN[s])} ({n_of(len(tcs_of(cs)), 'test case')})"
                for s in HIDDEN for cs in [[c for c in cards if c["section"] == s]] if cs]
    L += ["## About this sheet", "",
          f"- Source: validator findings and AI / SME review results recorded in the ATL105 knowledge base for run key "
          f"`{run['run_key']}` (validated {str(run['validated_at'])[:16]}, status `{run['status']}`).",
          f"- Only defects are listed. Not listed here: " + ", ".join(left_out + [
              f"{hidden:,} validator notes that are not defects (the one rule a negative test breaks on purpose, and "
              "information)"]) + f" - they are in [{tech_name}]({link(out / tech_name, out)}) ('Defects in this sheet' and "
          "'AI review').",
          f"- PDF pages are pages of the ATL105 {MANUAL_SPEC} PDF (the page number the PDF viewer shows), located in the knowledge "
          "base by searching the exact sentence; a sentence that is only in a later release says so.",
          f"- Regenerate: `python knowledge_base/atl105_kb.py easy-sheet --run-key {run['run_key']}`", ""]
    return "\n".join(L)


def set_banner(sheet, easy):
    """One line under the technical sheet's title that points to its easy-read version (replaced in place on a rerun)."""
    sheet = Path(sheet)
    if not sheet.exists():
        return
    lines = sheet.read_text(encoding="utf-8").splitlines()
    banner = (f"> {EASY_MARK} **Easier to read:** [{easy.name}]({urlquote(easy.name)}) lists only the defects, each with one "
              "example test case - test data, where the issue is, actual and expected value, what is wrong, and the ATL105 "
              f"{MANUAL_SPEC} PDF page to check it by hand. This sheet keeps the full technical detail.")
    at = next((i for i, x in enumerate(lines) if EASY_MARK in x), None)
    if at is not None:
        lines[at] = banner
    else:
        at = next((i for i, x in enumerate(lines) if x.startswith("# ")), -1) + 1
        lines[at:at] = ["", banner]
    sheet.write_text("\n".join(lines) + "\n", encoding="utf-8")


def write_easy_sheets(con, batch):
    """Write the easy-read sheet of every part of a validated run set that has a sheet, filling in the details of a run
    recorded before they were stored. -> [paths]."""
    ensure_schema(con)
    runs = [r for r in con.execute("SELECT * FROM validation_run WHERE batch = ? ORDER BY part = 'main' DESC, part", (batch,))
            if r["sheet"] and Path(r["sheet"]).exists()]
    built = []
    for run in runs:
        if con.execute("SELECT 1 FROM finding WHERE run_key = ? AND origin = 'validator' AND detail IS NULL LIMIT 1",
                       (run["run_key"],)).fetchone() or not run["groups"]:
            done, missing, msg = backfill(con, run["run_key"])
            print(f"  {run['part']}: details of {done:,} finding(s) stored - {msg}", flush=True)
        run = con.execute("SELECT * FROM validation_run WHERE run_key = ?", (run["run_key"],)).fetchone()
        cards, tcs = build_cards(con, run)
        built.append((run, cards, tcs))
    summary = []
    for r, cards, _ in built:
        defects = [c for c in cards if c["section"] == "fix"]
        summary.append(dict(name=f"{r['part'].replace('_', ' ')} part", path=easy_path(r["sheet"]), defects=len(defects),
                            tcs=len(tcs_of(defects))))
    paths = []
    for i, (run, cards, tcs) in enumerate(built):
        path = easy_path(run["sheet"])
        parts = [p for j, p in enumerate(summary) if j != i] if run["part"] == "main" else None
        path.write_text(render(con, run, cards, tcs, parts), encoding="utf-8")
        set_banner(run["sheet"], path)
        paths.append(path)
    return paths


def easy_sheet_cmd(run_key):
    import kb_review
    from kb_runs import resolve_run_key
    with connect() as con:
        ensure_schema(con)
        key = resolve_run_key(con, run_key)
        if not key:
            print(f"No recorded run {run_key!r} - see 'atl105_kb.py history'")
            return 1
        batch = con.execute("SELECT batch FROM validation_run WHERE run_key = ?", (key,)).fetchone()["batch"]
        paths = write_easy_sheets(con, batch)
    if not paths:
        print(f"No defect sheet of {batch} exists - validate the run with an output folder first.")
        return 1
    problems = kb_review.check_citations(paths)
    for p in paths:
        print(f"Easy-read sheet: {p}")
    return 1 if problems else 0
