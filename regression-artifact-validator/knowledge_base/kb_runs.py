"""Validate an AI-generated ATL105 run and remember everything.

1. The existing, deterministic ATL105 validator (scripts/validate-run-and-build-manual-validation.py) checks every test
   case and test data file of the run (and of its data-element and terminal/host parts).
2. Every run, test case and finding is recorded in the knowledge base and in the tracked ledger (history/runs/*.jsonl.gz).
3. The defect sheet(s) are written in the layout of MasterCard_Credit_Defect_Demo_Sheet.md. What the BA sheet needs from
   history - what changed since the previous run, which defects the BA logged earlier - comes from the knowledge base, and
   every defect kind is grounded in the ATL105 v2026-5 compendium rules.
4. An AI review worklist names the bounded checks the AI review (the fixed prompt) must do and record.
"""

import gzip
import hashlib
import importlib.util
import json
import re
import sys
import uuid
from collections import Counter, defaultdict
from datetime import datetime
from pathlib import Path

from kb_store import (DB_PATH, DECISIONS_LEDGER, KB_DEFECTS, MODULE_DIR, PDF_PATH, REVIEWS_LEDGER, RUNS_LEDGER_DIR,
                      SPEC_RELEASE, VALIDATOR_SCRIPT, atomic_write_bytes, connect, ensure_schema, jdump, jload, meta, now_iso,
                      sha256_file)

PARTS = [("main", ""), ("data_element_validation", "data_element_validation"),
         ("terminal_and_host_operations", "terminal_and_host_operations")]
PART_NAMES = {"main": "main run", "data_element_validation": "data element validation part",
              "terminal_and_host_operations": "terminal & host operations part"}
PART_PACKAGES = {"data_element_validation": ("Data_Element_Validation", "Data_Element_Validation_Defect_Sheet.md"),
                 "terminal_and_host_operations": ("Terminal_Host_Operations", "Terminal_Host_Operations_Defect_Sheet.md")}
AI_BEGIN, AI_END = "<!-- ATL105-KB:AI-REVIEW:BEGIN -->", "<!-- ATL105-KB:AI-REVIEW:END -->"
WORKLIST = "ATL105_AI_Review_Worklist.md"
K = {"High": 2, "Medium": 1, "Low": 1}
PER_RULE = {"D-09", "D-15", "D-11"}
NOT_DEFECT = ("INTENDED", "AI_NA", "INFO", "SCOPE")
_VR = None


# ------------------------------------------------------------------------------------------------------ helpers
def load_validator():
    global _VR
    if _VR is None:
        saved = sys.argv
        sys.argv = ["atl105_kb"]
        try:
            spec = importlib.util.spec_from_file_location("atl105_validator", VALIDATOR_SCRIPT)
            mod = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(mod)
        finally:
            sys.argv = saved
        for k, d in KB_DEFECTS.items():
            mod.DEFECTS.setdefault(k, d)
        _VR = mod
    return _VR


def resolve(path):
    """Absolute, or relative to the current folder, to regression-artifact-validator or to the workspace root (the Copilot
    paste command gives workspace-relative paths). A folder that does not exist yet (an output folder) goes where its
    parent folder exists."""
    p = Path(path)
    if p.is_absolute():
        return p.resolve()
    bases = (Path.cwd(), MODULE_DIR, MODULE_DIR.parent.parent)
    for found in (lambda q: q.exists(), lambda q: q.parent.is_dir()):
        for base in bases:
            if found(base / p):
                return (base / p).resolve()
    return (Path.cwd() / p).resolve()


def run_label(name):
    m = re.search(r"(?<!\d)(\d{1,2})[_-](\d{1,2})(?!\d)", name)
    return f"{m.group(1)}-{m.group(2)}" if m else name


def discover_parts(run_dir, wanted=None):
    out = []
    for part, sub in PARTS:
        d = run_dir / sub if sub else run_dir
        if (d / "test_cases" / "test_cases.jsonl").exists() and (not wanted or part in wanted):
            out.append((part, d))
    return out


def brand_of(env):
    names = Counter()
    for t in env.tcs[:400]:
        m = re.match(r"^BUYPASS ATL105 (.+?) (?:MERCHANT|POS|–|-)\b", t.rec.get("name") or "")
        if m:
            names[m.group(1).strip()] += 1
    return names.most_common(1)[0][0] if names else "ATL105"


def esc(text):
    return str(text or "").replace("|", "\\|").replace("\n", " ")


BRANDS = {  # brand -> words that name it in rule text
    "MasterCard": ("MasterCard", "Mastercard", "Maestro", "MC"), "Visa": ("Visa", "Interlink"),
    "Discover": ("Discover",), "Amex": ("Amex", "American Express", "AMEX"), "Moneris": ("Moneris",),
    "Voyager": ("Voyager",), "WEX": ("WEX",), "Accel": ("Accel",), "STAR": ("STAR",), "Blackhawk": ("Blackhawk",),
    "InComm": ("InComm",), "Comdata": ("Comdata",), "Fleetcor": ("Fleetcor", "FleetCor"),
    "ECA/TeleCheck": ("TeleCheck",), "Certegy": ("Certegy",), "Safeway": ("Safeway",),
}


def other_brand_only(text, run_brand):
    """True when a rule names card brands / networks, none of which is the run's (e.g. a Visa-only rule in a MasterCard run)."""
    own = next((b for b in BRANDS if b.lower() in (run_brand or "").lower()), None)
    named = {b for b, words in BRANDS.items() if any(re.search(rf"\b{re.escape(w)}\b", text) for w in words)}
    return bool(own and named and own not in named)


def resolve_run_key(con, key):
    if key and key.startswith("latest"):
        part = key.split(":", 1)[1] if ":" in key else "main"
        row = con.execute("SELECT run_key FROM validation_run WHERE part = ? ORDER BY validated_at DESC LIMIT 1", (part,)).fetchone()
        return row["run_key"] if row else None
    row = con.execute("SELECT run_key FROM validation_run WHERE run_key = ?", (key,)).fetchone()
    return row["run_key"] if row else None


def insert(con, table, row, strict=False):
    """strict: a duplicate key raises instead of being silently ignored (used when recording a new run)."""
    cols = list(row)
    con.execute(f"INSERT {'' if strict else 'OR IGNORE '}INTO {table}({', '.join(cols)}) VALUES ({', '.join('?' * len(cols))})",
                [row[c] for c in cols])


def element_index(con):
    return {re.sub(r"[^a-z0-9]", "", r["name"].lower()): r["element_no"]
            for r in con.execute("SELECT element_no, name FROM element") if "(" not in r["name"]}


def field_element(field, idx):
    if not field:
        return None
    last = re.sub(r"\(.*?\)", "", re.split(r"->|→", field)[-1]).split(",")[0].strip()
    return idx.get(re.sub(r"[^a-z0-9]", "", last.lower()))


def defect_map(con):
    return {r["defect_id"]: dict(jload(r["compendium_rules"], {}) or {}, title=r["title"], category=r["category"],
                                 category_label=r["category_label"]) for r in con.execute("SELECT * FROM defect_type")}


def grounding(f, dmap, eidx):
    m = dmap.get(f.get("defect"), {})
    basis = list(m.get("basis", []))
    for label, ids in (m.get("label_rules") or {}).items():
        if label in (f.get("label") or "") or label in (f.get("value") or ""):
            basis += [i for i in ids if i not in basis]
    return {"basis": basis, "element": field_element(f.get("field"), eidx)}


def as_int(x):
    try:
        return int(x)
    except (TypeError, ValueError):
        return None


# Validator checks whose result depends only on the value that the declared substitution replaces: the test data differs
# from the test case because the test case holds the placeholder and the test data its stand-in, or a follow-on value is
# compared with the original's. Format, presence, structure and test-design checks are never in this list - they stand.
SUBSTITUTION_DEPENDENT = {"X_TD_DIFFERS_FROM_TC", "TD_DIFFERS_FROM_TC"}


def substitution_dependent(rule):
    return rule in SUBSTITUTION_DEPENDENT or rule.startswith("LINK_")


def apply_stand_ins(vr, env, run_dir):
    """Runs whose DELIVERY_CONTRACT declares run-time links and client values in test_data_meta/<file>.meta.json
    (valueSubstitutions) send them as format-valid stand-ins. A finding of a substitution-dependent check whose value IS
    the declared stand-in is reported as I-11 (runtime_link) or I-12 (awaiting_client_value) - an awaiting value, not a
    defect (guardrail G-06) - and keeps the validator's reasoning in its text. Every other finding on a declared field is
    kept as it is, with a note (the AI review checks those). -> (moved, kept): Counter((defect, rule, new id or kind))."""
    meta_dir = run_dir / "test_data_meta"
    if not meta_dir.is_dir():
        return Counter(), Counter()
    cache = {}

    def subs_of(fname):
        if fname not in cache:
            try:
                cache[fname] = json.loads((meta_dir / (Path(fname).stem + ".meta.json")).read_text(encoding="utf-8")).get(
                    "valueSubstitutions") or []
            except (OSError, ValueError):
                cache[fname] = []
        return cache[fname]

    moved, kept = Counter(), Counter()
    for t in env.tcs:
        changed = False
        for f in t.findings:
            if f["cat"] not in ("TD", "TC", "TCR", "SME"):
                continue
            step = f.get("step") if isinstance(f.get("step"), int) else None
            field = f.get("field") or ""
            named = re.match(r"(TD-\S+\.json)\s*->", field)
            if named and named.group(1) in t.files.values():
                files = [named.group(1)]
            else:
                files = [t.files[step]] if step in t.files else list(t.files.values())
            last = re.sub(r"\(.*?\)", "", re.split(r"->|→", field)[-1]).strip()
            hit = next(((fn, s) for fn in files for s in subs_of(fn)
                        if s.get("wireKey") and (s["wireKey"] == last or f"-> {s['wireKey']}" in field)), None)
            if not hit:
                continue
            fn, s = hit
            sidecar = f"test_data_meta/{Path(fn).stem}.meta.json"
            if not (substitution_dependent(f["rule"]) and str(f.get("value") or "") == str(s.get("sentValue"))):
                kept[(f["defect"], f["rule"], s.get("kind"))] += 1
                f["kb_declared"] = s.get("kind")
                f["why"] = (f"Note: {sidecar} declares {s['wireKey']} as a {s.get('kind')} stand-in, but this check does not "
                            "depend on the substituted value, so the finding stands (the delivery contract requires stand-ins "
                            f"to be format-valid). {f['why']}")
                continue
            new = "I-11" if s.get("kind") == "runtime_link" else "I-12"
            moved[(f["defect"], f["rule"], new)] += 1
            f["kb_original"] = f"{f['defect']} {f['rule']}"
            f["why"] = (f"Declared stand-in: {sidecar} lists {s['wireKey']} = '{s.get('sentValue')}' as {s.get('kind')}"
                        + (f" (replaced by {s['replaceWith']})" if s.get("replaceWith") else "") + ". The validator reported "
                        f"{f['defect']} {f['rule']}: {f['title']} - {f['why']}")
            f["title"] = f"Declared stand-in ({s.get('kind')}): {s.get('element') or s['wireKey']}"
            f["fix"] = KB_DEFECTS[new]["fix"]
            f["cat"], f["defect"], f["rule"], f["label"] = "INPUT", new, "KB_DECLARED_STAND_IN", s["wireKey"]
            changed = True
        if changed:
            t.verdict = vr.verdict(t)
    return moved, kept


# ------------------------------------------------------------------------------------------------------ records
def tc_row(run_key, t):
    r = t.rec
    return dict(run_key=run_key, tc_id=t.id, display_id=r.get("display_id"), scenario_id=r.get("scenario_id"),
                name=r.get("name"), objective=r.get("test_objective"), status=r.get("status"), polarity=r.get("polarity"),
                verdict=t.verdict, line=t.line, td_files=jdump([t.files[k] for k in sorted(t.files)]))


def finding_uid(run_key, t, i, f):
    """Stable id of the i-th validator finding of a test case in a run (the same validator on the same files gives it again)."""
    return hashlib.sha1(f"{run_key}|{t.id}|{t.line}|{i}|{f.get('defect')}|{f.get('rule')}|{f.get('field')}".encode()).hexdigest()


def finding_rows(run_key, t, dmap, eidx, created, detail=None):
    """detail(t, f) -> dict: where / actual / expected / test data lines / ATL105 text of the finding (kb_easy)."""
    out = []
    for i, f in enumerate(t.findings):
        out.append(dict(uid=finding_uid(run_key, t, i, f), run_key=run_key, tc_id=t.id, step=as_int(f.get("step")),
                        origin="validator", defect_id=f.get("defect"), category=f.get("cat"), rule=f.get("rule"),
                        severity=f.get("severity"), title=f.get("title"), label=f.get("label"), field=f.get("field"),
                        value=str(f.get("value") or ""), why=f.get("why"), fix=f.get("fix"), refs=jdump(f.get("refs") or []),
                        compendium_rules=jdump(grounding(f, dmap, eidx)), quote=None, verdict=None, confidence=None,
                        reviewer=None, reviewer_status="unreviewed", created_at=created,
                        detail=jdump(detail(t, f)) if detail else None))
    return out


def run_row(run_key, batch, part, run_dir, run_set, env, label, created, kb_sha, groups=None):
    tcs = env.tcs
    by = defaultdict(set)
    for t in tcs:
        for f in t.findings:
            by[f.get("defect")].add(t.id)
    builds = Counter(t.rec.get("build_id") for t in tcs if t.rec.get("build_id"))
    spec = getattr(env, "spec", None)
    return dict(run_key=run_key, batch=batch, run_folder=str(run_dir), run_name=run_set.name, part=part, label=label,
                build_id=builds.most_common(1)[0][0] if builds else None, validated_at=created,
                validator=VALIDATOR_SCRIPT.name, validator_sha256=sha256_file(VALIDATOR_SCRIPT),
                spec_text=f"{getattr(spec, 'version', '?')} ({getattr(spec, 'date', '?')})", kb_source_sha256=kb_sha,
                tc_count=len(tcs), td_file_count=sum(len(t.files) for t in tcs),
                verdicts=jdump(dict(Counter(t.verdict for t in tcs))), defect_tc_counts=jdump({d: len(s) for d, s in by.items()}),
                test_cases_sha256=sha256_file(run_dir / "test_cases" / "test_cases.jsonl"), output_folder=None, sheet=None,
                refs_unverified=None, status="recorded", notes=None, groups=jdump(groups) if groups is not None else None)


def ledger_path(run_key):
    return RUNS_LEDGER_DIR / (re.sub(r"[^A-Za-z0-9_.-]+", "_", run_key) + ".jsonl.gz")


def write_ledger_rows(run_key, run, tcs, findings):
    """Snapshot of one run part: published atomically, so an interrupted rewrite keeps the previous snapshot."""
    lines = [json.dumps({"type": "run", **run}, ensure_ascii=False)]
    lines += [json.dumps({"type": "tc", **r}, ensure_ascii=False) for r in tcs]
    lines += [json.dumps({"type": "finding", **{k: v for k, v in r.items() if k != "id"}}, ensure_ascii=False) for r in findings]
    atomic_write_bytes(ledger_path(run_key), gzip.compress(("\n".join(lines) + "\n").encode("utf-8")))


def write_ledger(con, run_key):
    run = dict(con.execute("SELECT * FROM validation_run WHERE run_key = ?", (run_key,)).fetchone())
    tcs = [dict(r) for r in con.execute("SELECT * FROM run_test_case WHERE run_key = ?", (run_key,))]
    findings = [dict(r) for r in con.execute("SELECT * FROM finding WHERE run_key = ? AND origin = 'validator' ORDER BY id",
                                             (run_key,))]
    write_ledger_rows(run_key, run, tcs, findings)


REVIEW_STATUS = {"CONFIRMED": "confirmed", "REJECTED": "rejected", "NEEDS_SME": "needs_sme",
                 "RESOLVED_BY_V2026_5": "resolved_by_v2026_5"}


def refresh_status(con, run_key, tc_id, defect_id):
    """Training label of each validator finding of one test case and defect = the latest active (not superseded) AI / SME
    verdict that applies to it - one about the whole defect id, or one about the finding's own validator rule (--rule) -
    or 'unreviewed' when there is none."""
    if not (tc_id and defect_id):
        return
    reviews = con.execute("SELECT verdict, reviewer, rule FROM finding WHERE run_key = ? AND tc_id = ? AND defect_id = ? AND "
                          "origin != 'validator' AND reviewer_status != 'superseded' AND verdict IN (%s) ORDER BY id DESC"
                          % ",".join("?" * len(REVIEW_STATUS)), (run_key, tc_id, defect_id, *REVIEW_STATUS)).fetchall()
    for f in con.execute("SELECT id, rule FROM finding WHERE run_key = ? AND tc_id = ? AND defect_id = ? AND origin = "
                         "'validator'", (run_key, tc_id, defect_id)).fetchall():
        r = next((x for x in reviews if not x["rule"] or x["rule"] == f["rule"]), None)
        con.execute("UPDATE finding SET reviewer_status = ?, reviewer = ? WHERE id = ?",
                    (REVIEW_STATUS[r["verdict"]] if r else "unreviewed", r["reviewer"] if r else None, f["id"]))


def apply_review(con, row):
    """Insert an AI / SME review result (already in the ledger) and update what it supersedes and the training labels."""
    insert(con, "finding", row)
    if row.get("supersedes"):
        old = con.execute("SELECT run_key, tc_id, defect_id FROM finding WHERE uid = ?", (row["supersedes"],)).fetchone()
        con.execute("UPDATE finding SET reviewer_status = 'superseded' WHERE uid = ?", (row["supersedes"],))
        if old:
            refresh_status(con, old["run_key"], old["tc_id"], old["defect_id"])
    refresh_status(con, row["run_key"], row.get("tc_id"), row.get("defect_id"))


def import_ledger(quiet=False):
    """Load every recorded run, AI/SME review and decision of history/ that the database does not have yet, and refresh the
    run rows of known runs (a snapshot is rewritten when its sheet is written or the run is finalized)."""
    if not DB_PATH.exists():
        print("Knowledge base not built yet - run: python knowledge_base/atl105_kb.py build")
        return 1
    n = Counter()
    with connect() as con:
        ensure_schema(con)
        known = {r[0] for r in con.execute("SELECT run_key FROM validation_run")}
        for p in sorted(RUNS_LEDGER_DIR.glob("*.jsonl.gz")):
            with gzip.open(p, "rt", encoding="utf-8") as fh:
                rows = [json.loads(line) for line in fh if line.strip()]
            if not rows:
                continue
            run = {k: v for k, v in rows[0].items() if k != "type"}
            if run.get("run_key") in known:
                cols = [c for c in run if c != "run_key"]
                con.execute(f"UPDATE validation_run SET {', '.join(f'{c} = ?' for c in cols)} WHERE run_key = ?",
                            [run[c] for c in cols] + [run["run_key"]])
                continue
            for r in rows:
                kind = r.pop("type")
                insert(con, {"run": "validation_run", "tc": "run_test_case", "finding": "finding"}[kind], r)
                n[kind] += 1
        for path, table in ((REVIEWS_LEDGER, "finding"), (DECISIONS_LEDGER, "review_decision")):
            if path.exists():
                for line in path.read_text(encoding="utf-8").splitlines():
                    if line.strip():
                        r = json.loads(line)
                        if con.execute(f"SELECT 1 FROM {table} WHERE uid = ?", (r.get("uid"),)).fetchone():
                            continue
                        if table == "finding":
                            apply_review(con, r)
                        else:
                            insert(con, table, r)
                        n[table] += 1
    if not quiet or sum(n.values()):
        print("History loaded from the ledger: " + (", ".join(f"{k} {v:,}" for k, v in n.items()) or "nothing new"))
    return 0


# ------------------------------------------------------------------------------------------------------ comparison
def set_folder(row):
    return row["run_folder"] if row["part"] == "main" else str(Path(row["run_folder"]).parent)


def baseline_runs(con, run_dir, parts, explicit=None):
    """One baseline batch for every part, so that the parts of a run set are never compared with different runs: the batch
    of the explicit --compare-to run, else the latest recorded batch of another run set that has one of the parts.
    -> ({part: run row or None}, batch or None)."""
    if explicit:
        key = resolve_run_key(con, explicit)
        if not key:
            sys.exit(f"--compare-to: no recorded run {explicit!r} (see: atl105_kb.py history)")
        batch = con.execute("SELECT batch FROM validation_run WHERE run_key = ?", (key,)).fetchone()["batch"]
    else:
        batch = next((r["batch"] for r in con.execute("SELECT * FROM validation_run ORDER BY validated_at DESC")
                      if r["part"] in parts and set_folder(r) != str(run_dir)), None)
    if not batch:
        return {p: None for p in parts}, None
    by_part = {r["part"]: r for r in con.execute("SELECT * FROM validation_run WHERE batch = ?", (batch,))}
    missing = [p for p in parts if p not in by_part]
    if missing:
        print(f"  baseline {batch} has no {', '.join(PART_NAMES[p] for p in missing)} - not compared", flush=True)
    return {p: by_part.get(p) for p in parts}, batch


def assign_prev(groups, rows):
    """Same first-match assignment as the validator's sheet_groups, applied to an earlier run's recorded findings."""
    hits = [r for r in rows if r["category"] not in NOT_DEFECT]
    taken, out = set(), {}
    for i, g in enumerate(groups):
        sel = [r for r in hits if r["defect_id"] in g["ids"] and g.get("label_has", "") in (r["label"] or "")
               and (not g.get("rules") or r["rule"] in g["rules"]) and g.get("value_has", "") in (r["value"] or "")
               and r["id"] not in taken]
        taken |= {r["id"] for r in sel}
        by_label = defaultdict(set)
        for r in sel:
            by_label[r["label"]].add(r["tc_id"])
        out[i] = by_label
    rest = defaultdict(set)
    for r in hits:
        if r["id"] not in taken:
            rest[r["defect_id"]].add(r["tc_id"])
    return out, rest


def install_groups(vr, part, prev, prev_rows, decisions):
    """Group texts of the 20-11 sheet with registers computed from the knowledge base instead of hard-coded run names."""
    base = [dict(g) for g in vr.SHEET_GROUPS_2011]
    if part != "main":
        base = [dict(g, title=g["title"].replace("Other negative tests", "Negative tests")) for g in base]
    prev_name = (prev["label"] or prev["run_name"]) if prev else None
    assigned, rest = assign_prev(base, prev_rows) if prev else ({}, {})

    def reg(n):
        if prev_name is None:
            return None
        return f"also in {prev_name} ({n:,} test cases)" if n else f"new in this run (0 test cases in {prev_name})"

    logged = [d for d in decisions if d["scope"] == "ba_logged"]
    groups = []
    for i, g in enumerate(base):
        labels = assigned.get(i, {})
        if g.get("split"):
            by_label = {lab: reg(len(tcs)) for lab, tcs in labels.items()}
            for d in logged:
                if d["defect_id"] in g["ids"] and d["pattern"]:
                    n = len(labels.get(d["pattern"], ()))
                    by_label[d["pattern"]] = d["decision"] + (f"; {reg(n)}" if reg(n) else "")
            groups.append(dict(g, register=reg(0), register_by_label=by_label))
        else:
            n = len(set().union(*labels.values())) if labels else 0
            note = next((d["decision"] for d in logged if d["defect_id"] in g["ids"]
                         and (not d["pattern"] or d["pattern"] == g.get("value_has"))), None)
            r = reg(n)
            groups.append(dict(g, register="; ".join(x for x in (note, r) if x) or None, register_by_label={}))
    vr.GROUP_SETS["kb"] = groups
    vr.ACTIVE_GROUPS[0] = "kb"
    orig = getattr(vr, "_kb_orig_sheet_groups", None) or vr.sheet_groups
    vr._kb_orig_sheet_groups = orig

    def sheet_groups(tcs):
        out = []
        for g, label, fs in orig(tcs):
            if "register" not in g and prev_name is not None:
                g = dict(g, register=reg(len(set().union(*(rest.get(d, set()) for d in g["ids"])))))
            out.append((g, label, fs))
        return out
    vr.sheet_groups = sheet_groups
    return prev_name


def pick(vr, env, must=()):
    """Representative test cases: per defect group 2 (High) or 1 (Medium/Low), one per rule kind for D-09/D-11/D-15,
    'ready' ones and different scenarios first."""
    chosen = [i for i in must if i]
    for g, label, fs in vr.sheet_groups(env.tcs):
        tcs = vr.tdv.uniq([t for t, _ in fs])
        k, picked = K[g["priority"]], []
        if {f["defect"] for _, f in fs} & PER_RULE:
            seen = set()
            for t, f in sorted(fs, key=lambda x: x[0].line):
                if f["rule"] not in seen and len(picked) < 5:
                    seen.add(f["rule"])
                    picked.append(t)
        need = 0 if picked else max(0, k - sum(t.id in chosen for t in tcs))
        scen = {t.rec.get("scenario_id") for t in tcs if t.id in chosen}
        for strict in (True, False):
            for t in sorted(tcs, key=lambda t: (t.rec.get("status") != "ready", t.line)):
                if need <= 0:
                    break
                if t.id in chosen or t in picked or (strict and t.rec.get("scenario_id") in scen):
                    continue
                picked.append(t)
                scen.add(t.rec.get("scenario_id"))
                need -= 1
        for t in picked:
            if t.id not in chosen:
                chosen.append(t.id)
    return chosen


def verdict_text(v, keys=("FAIL", "BLOCKED", "REVIEW", "PASS", "DEVICE", "NOT CHECKED")):
    return " · ".join(f"{k} {v[k]:,}" for k in keys if v.get(k))


def defect_counts(env):
    by = defaultdict(set)
    for t in env.tcs:
        for f in t.findings:
            by[f["defect"]].add(t.id)
    return {d: len(s) for d, s in by.items()}


# ------------------------------------------------------------------------------------------------------ sheet text
def intro_md(vr, part, env, prev, decisions, label, run_key, prev_key, stand_ins=None):
    cur = defect_counts(env)
    v = Counter(t.verdict for t in env.tcs)
    L = []
    if prev:
        old = jload(prev["defect_tc_counts"], {})
        pname = prev["label"] or prev["run_name"]
        L += [f"## What changed since the {pname} run", "",
              f"The same validator (same ATL105 rules) was run on the {pname} run (`{prev['run_name']}`, "
              f"{prev['tc_count']:,} test cases, {prev['td_file_count']:,} test data files: "
              f"{verdict_text(jload(prev['verdicts'], {}))}) and on this run ({len(env.tcs):,} test cases, "
              f"{sum(len(t.files) for t in env.tcs):,} test data files: {verdict_text(v)}), so the counts below can be "
              f"compared. Both runs are recorded in the ATL105 knowledge base (run keys `{prev_key}` and `{run_key}`). A "
              "regenerated run changes test case ids, names and scenario numbers, so the defects are compared by kind.", ""]
        logged = [d for d in decisions if d["scope"] == "ba_logged"]
        if logged and part == "main":
            L += ["### Defects the BA logged in earlier runs", "",
                  "| Logged defect | Defect id | What this run does | Status |", "|---|---|---|---|"]
            for d in logged:
                tcs = {t.id for t in env.tcs for f in t.findings
                       if f["defect"] == d["defect_id"] and (not d["pattern"] or d["pattern"] in (f["label"] or "")
                                                            or d["pattern"] in (f["value"] or ""))}
                what = (f"{len(tcs):,} test case(s) still have {d['defect_id']}" + (f" for '{d['pattern']}'" if d["pattern"] else "")
                        if tcs else f"no {d['defect_id']}" + (f" for '{d['pattern']}'" if d["pattern"] else "") + " in this run")
                cat = (vr.DEFECTS.get(d["defect_id"]) or {}).get("cat")
                open_txt = {"SME": "**To confirm with BUYPASS / SME**", "INPUT": "**Waiting for the client / run-time value**",
                            "CIT": "**Citation issue still present**"}.get(cat, "**Still open**")
                L.append(f"| {esc(d['decision'])} - {esc(d['rationale'])} | {d['defect_id']} | {what} | "
                         + (open_txt if tcs else "**Not found in this run** - confirm it is fixed") + " |")
            L.append("")
        L += [f"### Every defect kind - {pname} run against this run (test cases with the finding)", "",
              f"| Id | Defect | Kind | {pname} ({prev['tc_count']:,} TCs) | this run ({len(env.tcs):,} TCs) | Change |",
              "|---|---|---|---:|---:|---|"]
        rows = []
        for d in list(vr.DEFECTS) + sorted((set(cur) | set(old)) - set(vr.DEFECTS)):
            a, b = old.get(d, 0), cur.get(d, 0)
            x = vr.DEFECTS.get(d)
            if (not a and not b) or not x:
                continue
            change = "**fixed**" if a and not b else "**new**" if b and not a else "fewer" if b < a else "more" if b > a else "same"
            rows.append((vr.CAT_ORDER.index(x["cat"]), d, f"| {d} | {esc(x['title'])} | {vr.CATS[x['cat']][0]} | {a:,} | {b:,} | "
                                                          f"{change} |"))
        L += [r for _, _, r in sorted(rows)]
        new = [d for d in cur if d in vr.DEFECTS and not old.get(d)]
        gone = [d for d in old if d in vr.DEFECTS and not cur.get(d)]
        L += ["", f"New in this run: {', '.join(f'**{d}**' for d in new) or 'none'}. Gone: {', '.join(gone) or 'none'}.", ""]
    else:
        L += ["## Validation history", "",
              f"This is the first {PART_NAMES[part]} recorded in the ATL105 knowledge base (run key `{run_key}`). The next run "
              "validated with the knowledge base will be compared with it defect kind by defect kind.", ""]
    moved, kept = stand_ins or (Counter(), Counter())
    if moved or kept:
        text = ("This run declares its run-time links and client values in `test_data_meta/<file>.meta.json` "
                "(`valueSubstitutions`), as its DELIVERY_CONTRACT.md describes: the test data carries a format-valid stand-in "
                "and the sidecar names what replaces it.")
        if moved:
            text += (f" {sum(moved.values()):,} findings of checks that only compare the declared stand-in with the test "
                     "case's placeholder (or with the original step) are reported as I-11 (run-time link) or I-12 (client "
                     "value) - awaiting values, not defects (decision recorded in the knowledge base); each keeps the "
                     "validator's own text.")
        if kept:
            text += (f" {sum(kept.values()):,} findings on declared fields are kept as they are, because their check (format, "
                     "presence, structure or test design) does not depend on the substituted value.")
        L += ["### Declared stand-in values", "", text + f" The AI review checks one example of each kind ([{WORKLIST}]"
              f"({WORKLIST}), part E).", "",
              "| Validator finding | Rule | Declared as | Reported as | Findings |", "|---|---|---|---|---:|"]
        L += [f"| {d} | `{r}` | {'runtime_link' if n == 'I-11' else 'awaiting_client_value'} | {n} | {c:,} |"
              for (d, r, n), c in moved.most_common()]
        L += [f"| {d} | `{r}` | {k} | {d} (kept) | {c:,} |" for (d, r, k), c in kept.most_common()]
        L.append("")
    scope = Counter(f["value"] for t in env.tcs for f in t.findings if f["cat"] == "SCOPE")
    if scope and part != "main":
        L += ["### Not checked field by field", "",
              f"{sum(scope.values()):,} of the {len(env.tcs):,} test cases of this part send request types the validator has no "
              f"trained ATL105 rules for: {', '.join(f'{r} ({c})' for r, c in scope.most_common())}. For these only the test "
              "case level was checked (status, expected response, citations, identical requests); their test data must be "
              "reviewed against their Chapter 11 / 12 layouts by hand.", ""]
    return "\n".join(L)


def rule_line(con, rid):
    r = con.execute("SELECT * FROM spec_rule WHERE rule_id = ?", (rid,)).fetchone()
    status = {"new": " [new in v2026-5]", "updated": " [updated in v2026-5]", "retired": " [RETIRED in v2026-5]"}.get(
        r["change_status"], "")
    return (f"- **{rid}** (compendium p.{r['compendium_page']}; spec {', '.join(jload(r['spec_refs'], []))}){status}: "
            f"\"{r['text']}\"")


def run_usage(env):
    segs, tables, where = Counter(), Counter(), defaultdict(list)

    def walk(x, t):
        if isinstance(x, dict):
            st, vi = x.get("SegmentType"), x.get("VariableInformationIndicator")
            if isinstance(st, str) and re.fullmatch(r"\d{3}", st):
                segs[st] += 1
                where[("segment", st)].append(t.id)
            if isinstance(vi, str) and re.fullmatch(r"\d{3}", vi):
                tables[vi] += 1
                where[("info_table", f"I-{vi}")].append(t.id)
            for v in x.values():
                walk(v, t)
        elif isinstance(x, list):
            for v in x:
                walk(v, t)
    for t in env.tcs:
        for m in t.msgs.values():
            walk(m, t)
    return segs, tables, where


def delta_rules(con, segs, tables):
    """New / updated v2026-5 rules about the segments and Appendix I tables the run's requests use."""
    keys = [("segment", s) for s in segs] + [("info_table", f"I-{t}") for t in tables]
    out, seen = [], set()
    for lt, lk in keys:
        for r in con.execute("SELECT r.* FROM spec_rule r JOIN spec_rule_link l ON l.rule_id = r.rule_id WHERE l.link_type = ? "
                             "AND l.link_key = ? AND r.change_status IN ('new', 'updated') ORDER BY r.family, r.num", (lt, lk)):
            if r["rule_id"] not in seen:
                seen.add(r["rule_id"])
                out.append((lt, lk, r))
    return out


def grounding_md(con, vr, env, dmap, run_key, segs, tables):
    groups = vr.sheet_groups(env.tcs)
    present = []
    for g, _, fs in groups:
        for d in sorted({f["defect"] for _, f in fs}):
            if d not in present:
                present.append(d)
    cur = defect_counts(env)
    rel = env.spec.version
    L = ["## ATL105 v2026-5 compendium grounding", "",
         f"The validator quotes the ATL105 specification text of release {rel} (above). Every defect kind of this sheet is also "
         f"linked to the rules of the BUYPASS ATL105 v{SPEC_RELEASE} Reference Compendium (847 rules, recorded in "
         "`knowledge_base/atl105_knowledge.db`). **Basis** = the compendium rule states the requirement the defect checks; "
         "**related** = rules to read with the finding; **outside the compendium** = the requirement is in a chapter the "
         f"compendium does not cover, so the {rel} text quoted above is the only basis. Each rule id below was checked against "
         "the knowledge base when this sheet was written.", "",
         "| Defect id | Defect | Test cases in the run | Compendium basis (v2026-5) | Related rules | Outside the compendium |",
         "|---|---|---:|---|---|---|"]
    quoted = []
    for d in present:
        m = dmap.get(d, {})
        basis = list(m.get("basis", []))
        for ids in (m.get("label_rules") or {}).values():
            basis += [i for i in ids if i not in basis]
        quoted += [i for i in basis if i not in quoted]
        L.append(f"| {d} | {esc(m.get('title', d))} | {cur.get(d, 0):,} | {', '.join(basis) or '-'} | "
                 f"{', '.join(m.get('related', [])) or '-'} | {esc(m.get('outside_compendium') or '-')} |")
    if quoted:
        L += ["", "Basis rules, word for word from the compendium:", ""] + [rule_line(con, rid) for rid in quoted]
    notes = [(d, dmap[d]["note"]) for d in present if dmap.get(d, {}).get("note") and "v2026-5" in dmap[d]["note"]]
    if notes:
        L += ["", "What v2026-5 changes for these defects:", ""] + [f"- **{d}**: {esc(n)}" for d, n in notes]
    deltas, skipped = [], []
    for lt, lk, r in delta_rules(con, segs, tables):
        (skipped if other_brand_only(r["text"], brand_of(env)) else deltas).append((lt, lk, r))
    L += ["", "### v2026-5 rule changes that touch this run", "",
          "Segments sent by the run's requests: " + (", ".join(f"{s} ({n:,})" for s, n in sorted(segs.items())) or "none")
          + ". Appendix I tables sent in Segment 111: " + (", ".join(f"{t} ({n:,})" for t, n in sorted(tables.items())) or "none")
          + ".", ""]
    if deltas:
        L += [f"{len(deltas)} rule(s) of these segments / tables are new or updated in v2026-5 - the AI review checks each one "
              f"against the test data ([{WORKLIST}]({WORKLIST}), part A):", ""]
        L += [rule_line(con, r["rule_id"]) + f" - about {lt.replace('_', ' ')} {lk}" for lt, lk, r in deltas]
    else:
        L.append("None of these segments or tables has a new or updated v2026-5 rule.")
    if skipped:
        L += ["", f"Also new or updated, but about other card brands or networks only (not checked for a {brand_of(env)} run): "
                  + ", ".join(r["rule_id"] for _, _, r in skipped) + "."]
    retired = [r["rule_id"] for r in con.execute("SELECT rule_id FROM spec_rule WHERE is_retired = 1 ORDER BY rule_id")]
    L += ["", f"Retired in v2026-5 and never used as a basis: {', '.join(retired)} (Online Refund - Table 032 sub-table 11 and "
              "Appendix X are Reserved).", ""]
    return "\n".join(L)


def ai_block_md(run_key, rows=None):
    L = ["## AI review (Copilot) - recorded in the ATL105 knowledge base", "", AI_BEGIN]
    if not rows:
        L += [f"No AI review recorded yet for run key `{run_key}`. Follow `knowledge_base/prompts/ATL105_VALIDATION_PROMPT.md`: "
              f"work through [{WORKLIST}]({WORKLIST}), record each result with `add-finding`, then run `finalize`.", ""]
    else:
        L += rows
    L += [AI_END, ""]
    return "\n".join(L)


def parts_md(vr, envs, sheets, main_pkg):
    L = ["## The other parts of the run set", "",
         "The run set also contains separately built parts. Each has its own defect sheet in the same layout (defects, every "
         "affected test case, actual and expected test data of representative test cases):", "",
         "| Part | Build | Test cases | Test data files | AI result | Largest defect groups | Defect sheet |",
         "|---|---|---:|---:|---|---|---|"]
    scope = Counter()
    for part, env in envs.items():
        if part == "main":
            continue
        by = Counter()
        for t in env.tcs:
            for d in {f["defect"] for f in t.findings if f["cat"] in ("TD", "TC", "TCR", "SME")}:
                by[d] += 1
            for f in t.findings:
                if f["cat"] == "SCOPE":
                    scope[f["value"]] += 1
        sheet = sheets.get(part)
        link = f"[{sheet.name}]({sheet.parent.name}/{sheet.name})" if sheet else "not written"
        L.append(f"| {PART_NAMES[part].capitalize()} | `{env.tcs[0].rec.get('build_id') if env.tcs else '-'}` | {len(env.tcs):,} | "
                 f"{sum(len(t.files) for t in env.tcs):,} | {verdict_text(Counter(t.verdict for t in env.tcs))} | "
                 + ", ".join(f"{d} {n:,}" for d, n in by.most_common(6)) + f" | {link} |")
    if scope:
        L += ["", f"Not checked field by field: {sum(scope.values()):,} requests of request types the validator has no trained "
                  f"ATL105 rules for - {', '.join(f'{r} ({c})' for r, c in scope.most_common())}. For these the validator checked "
                  "only the test case level (status, expected response, citations, identical requests); their test data must be "
                  "reviewed against their Chapter 11 / 12 layouts by hand."]
    return "\n".join(L) + "\n"


# ------------------------------------------------------------------------------------------------------ worklist
SHORT = {"main": "main", "data_element_validation": "DE", "terminal_and_host_operations": "TH"}
REVIEWABLE = ("TD", "TC", "TCR", "SME")


def c_items_for(vr, env, shown, dmap, eidx):
    """One reviewable finding per defect group of a part's sheet - call while that part's groups are installed."""
    out = []
    for g, label, fs in vr.sheet_groups(env.tcs):
        rev = [(t, f) for t, f in fs if f["cat"] in REVIEWABLE]
        if not rev:
            continue
        t, f = next(((t, f) for t, f in rev if t.id in shown), rev[0])
        out.append(dict(group=vr.group_title(g, label), defect=f["defect"], tc=t.id, title=f["title"], value=f["value"],
                        basis=grounding(f, dmap, eidx)["basis"]))
    return out


def part_heading(part, keys):
    return [f"### {PART_NAMES[part].capitalize()} ({SHORT[part]}) - run key `{keys[part]}`", ""]


def worklist_md(con, vr, out_dir, run_name, keys, envs, dmap, usage, decisions, c_items, recorded):
    main_part = "main" if "main" in keys else next(iter(keys))
    L = [f"# ATL105 AI review worklist - {run_name}", "",
         f"Written {now_iso()} by `knowledge_base/atl105_kb.py validate-run`. Work through parts A, B, C and E as step 4 of "
         "`knowledge_base/prompts/ATL105_VALIDATION_PROMPT.md` and respect part D. Record each result with `add-finding` "
         "against the run key of the part named in the row (it refuses rule ids and quotes that are not in the compendium), "
         f"then run `finalize` once with the {PART_NAMES[main_part]} run key - it finalizes every part of the run set.", ""]
    if not recorded:
        L += ["**Dry run (`--no-record`): nothing was recorded, so `add-finding` and `finalize` refuse these run keys. Validate "
              "again without `--no-record` before the review.**", ""]
    L += ["| Part | Short name | Run key |", "|---|---|---|"]
    L += [f"| {PART_NAMES[p]} | {SHORT[p]} | `{k}` |" for p, k in keys.items()] + [""]
    counts = {p: defect_counts(env) for p, env in envs.items()}

    rows, skipped = {}, {}
    for part, env in envs.items():
        segs, tables, where = usage[part]
        own = brand_of(env)
        for lt, lk, r in delta_rules(con, segs, tables):
            if other_brand_only(r["text"], own):
                skipped[r["rule_id"]] = r
                continue
            e = rows.setdefault(r["rule_id"], dict(about=f"{lt.replace('_', ' ')} {lk}", r=r, ex={}))
            e["ex"].setdefault(part, vr.tdv.uniq(where.get((lt, lk), []))[:3])
    L += ["## A. v2026-5 rule changes that touch this run", "",
          "For each rule: run `atl105_kb.py rule <id>`, open an example's test data (and its `test_data_meta` sidecar when "
          "there is one), and record against the part in 'Record in': COMPLIANT (the requests meet the rule), NEW_DEFECT (the "
          "test data breaks it - give --tc), or NEEDS_SME / NOT_IN_COMPENDIUM when the rule does not decide it.", ""]
    if rows:
        L += ["| # | Rule | Status | About | Rule text | Example test cases | Record in |", "|---|---|---|---|---|---|---|"]
        for i, (rid, e) in enumerate(rows.items(), 1):
            ex = "; ".join(f"{SHORT[p]}: {', '.join(tcs)}" for p, tcs in e["ex"].items())
            L.append(f"| A{i} | {rid} | {e['r']['change_status']} | {e['about']} | {esc(e['r']['text'])} | {ex} | "
                     f"{SHORT[next(iter(e['ex']))]} |")
    else:
        L.append("None - no segment or table used by this run has a new or updated v2026-5 rule.")
    skipped = [rid for rid in skipped if rid not in rows]
    if skipped:
        L += ["", "Not to check - these new / updated rules name other card brands or networks only: " + ", ".join(skipped) + "."]

    L += ["", "## B. Points 'to confirm with BUYPASS / SME' that the v2026-5 compendium may answer", ""]
    items = []
    for d, m in dmap.items():
        if m.get("category") != "SME" or not (m.get("basis") or "v2026-5" in (m.get("note") or "")):
            continue
        per = []
        for part, env in envs.items():
            if not counts[part].get(d):
                continue
            kinds = {}
            for t in env.tcs:
                for f in t.findings:
                    if f["defect"] == d and f["title"] not in kinds:
                        kinds[f["title"]] = t.id
            per.append(f"{SHORT[part]}: {counts[part][d]:,} test cases, e.g. "
                       + "; ".join(f"{tc} ({esc(title)})" for title, tc in list(kinds.items())[:3]))
        if per:
            items.append(f"- **{d}** - {esc(m['title'])}. " + " | ".join(per) + f". Compendium: "
                         f"{', '.join(m.get('basis') or m.get('related') or [])}. {esc(m.get('note') or '')} Record "
                         "RESOLVED_BY_V2026_5 (quote the rule) only for the kinds the rule covers; NEEDS_SME for the others.")
    L += items or ["None in this run."]

    L += ["", "## C. Confirm or reject one shown test case per defect group (training labels)", "",
          "Read the finding in the part's sheet, open the test data at the stated line, and record CONFIRMED (the finding as "
          "reported is right) or REJECTED (it is wrong) for that test case, with the defect id of the row and the part's run "
          "key. When the row names a compendium basis, cite it with a quote; otherwise cite nothing and explain in --rationale "
          "(test design, or a requirement outside the compendium). Groups of awaited client / run-time values (I-xx) and "
          "citation checks (Q-xx) are deterministic and need no AI confirmation.", ""]
    for part in keys:
        if not c_items.get(part):
            continue
        L += part_heading(part, keys) + ["| # | Defect group | Defect id | Test case | Finding | Compendium basis |",
                                         "|---|---|---|---|---|---|"]
        L += [f"| C{i} | {esc(c['group'])} | {c['defect']} | {c['tc']} | {esc(c['title'])}: `{esc(c['value'])[:80]}` | "
              f"{', '.join(c['basis']) or '-'} |" for i, c in enumerate(c_items[part], 1)] + [""]

    active = [d for d in decisions if d["active"]]
    L += ["## D. Decisions recorded in earlier runs - respect them", ""]
    L += [f"- [{d['scope']}] " + " ".join(x for x in (d["defect_id"], f"({d['pattern']})" if d["pattern"] else None) if x)
          + f": {esc(d['decision'])} - {esc(d['rationale'])} ({d['decided_by']}, {d['decided_at'][:10]})" for d in active] or ["- none"]

    part_e = []
    for part, env in envs.items():
        kinds = {}
        for t in env.tcs:
            for f in t.findings:
                if f.get("kb_original"):
                    k_ = (f["kb_original"], "runtime_link" if f["defect"] == "I-11" else "awaiting_client_value", f["defect"])
                elif f.get("kb_declared"):
                    k_ = (f"{f['defect']} {f['rule']}", f["kb_declared"], f"{f['defect']} (kept)")
                else:
                    continue
                kinds.setdefault(k_, [t, f, 0])[2] += 1
        if not kinds:
            continue
        part_e += part_heading(part, keys) + ["| # | Validator finding | Declared as | Reported as | Findings | Example test case "
                                              "| Field |", "|---|---|---|---|---:|---|---|"]
        part_e += [f"| E{i} | {orig} | {kind} | {rep} | {n:,} | {t.id} | {esc(f.get('field'))} |"
                   for i, ((orig, kind, rep), (t, f, n)) in enumerate(sorted(kinds.items(), key=lambda kv: -kv[1][2]), 1)]
        part_e.append("")
    if part_e:
        L += ["", "## E. Findings on declared stand-ins (one example per kind)", "",
              "Open the example's test data and its `test_data_meta` sidecar. 'Reported as I-11 / I-12': the finding only "
              "compares the declared stand-in with the test case's placeholder or the original step - record CONFIRMED "
              "(--defect I-11 / I-12) when the sidecar declares that field and value, REJECTED when it does not. 'Kept': the "
              "check does not depend on the substituted value - record CONFIRMED or REJECTED with the original defect id.", ""]
        L += part_e
    L += ["", "## Commands", "", "```powershell",
          "python knowledge_base/atl105_kb.py add-finding --run-key <RUN KEY OF THE PART> --tc <TC-ID> --defect <ID|NEW|NONE> "
          "--verdict <VERDICT> --rules <RULE-ID> --quote \"<words copied from the rule>\" --field \"<segment -> field>\" "
          "--observed \"<value>\" --expected \"<value>\" --confidence <high|medium|low> --rationale \"<why, in one or two "
          "sentences>\"",
          "python knowledge_base/atl105_kb.py history --run-key <RUN KEY OF THE PART>   # results recorded so far, with their ids",
          f"python knowledge_base/atl105_kb.py finalize --run-key {keys[main_part]}", "```", ""]
    path = out_dir / WORKLIST
    path.write_text("\n".join(L), encoding="utf-8")
    return path


# ------------------------------------------------------------------------------------------------------ command
def validate_run_cmd(a):
    run_dir = resolve(a.run)
    if not run_dir.is_dir():
        sys.exit(f"Run folder not found: {run_dir}")
    parts = discover_parts(run_dir, set(a.parts.split(",")) if a.parts else None)
    if not parts:
        sys.exit(f"No test_cases/test_cases.jsonl in {run_dir} (or in its data_element_validation / "
                 "terminal_and_host_operations parts).")
    record_only = getattr(a, "record_only", False)
    record = not a.no_record
    out_dir = None if record_only else (resolve(a.out) if a.out else run_dir.parent / f"{run_dir.name}_output")
    label = a.label or run_label(run_dir.name)
    with connect() as con:
        ensure_schema(con)
        kb_sha = meta(con, "source_sha256")
    if PDF_PATH.exists() and kb_sha and sha256_file(PDF_PATH) != kb_sha:
        print("WARNING: ATL105_Reference_Compendium.pdf changed since the knowledge base was built - run 'build' first.")
    if out_dir:
        existing = [p for p in [out_dir / (a.sheet or "")] + list(out_dir.glob("*_Defect_Demo_Sheet.md")) if p.is_file()]
        if existing and not a.overwrite:
            sys.exit(f"{out_dir} already has a defect sheet ({existing[0].name}). Use --out <new folder> or --overwrite.")
    vr = load_validator()
    stamp = datetime.now().strftime("%Y%m%d-%H%M%S") + "-" + uuid.uuid4().hex[:6]
    batch = f"{run_dir.name}@{stamp}"
    keys = {part: f"{run_dir.name}:{part}:{stamp}" + ("" if record else ":dry-run") for part, _ in parts}
    envs, stand_ins = {}, {}
    for part, d in parts:
        print(f"Validating {PART_NAMES[part]}: {d}", flush=True)
        envs[part] = vr.validate_run(d)
        stand_ins[part] = apply_stand_ins(vr, envs[part], d)
        v = Counter(t.verdict for t in envs[part].tcs)
        print(f"  {len(envs[part].tcs):,} test cases, {sum(len(t.files) for t in envs[part].tcs):,} test data files: "
              f"{verdict_text(v)}", flush=True)
        moved, kept = stand_ins[part]
        if moved:
            print(f"  {sum(moved.values()):,} findings that only compare a declared stand-in (test_data_meta) reported as "
                  "I-11 / I-12: " + ", ".join(f"{d_} {r} -> {n_} ({c})" for (d_, r, n_), c in moved.most_common(6)), flush=True)
        if kept:
            print(f"  {sum(kept.values()):,} findings on declared stand-ins kept (check independent of the substituted value): "
                  + ", ".join(f"{d_} {r} ({c})" for (d_, r, _), c in kept.most_common(6)), flush=True)
    created = now_iso()
    with connect() as con:
        dmap, eidx = defect_map(con), element_index(con)
        decisions = [dict(r) for r in con.execute("SELECT * FROM review_decision WHERE active = 1 ORDER BY id")]
        prevs, base_batch = baseline_runs(con, run_dir, [p for p, _ in parts], a.compare_to)
        prev_rows = {part: (con.execute("SELECT id, tc_id, defect_id, category, rule, label, value FROM finding WHERE run_key = ? "
                                        "AND origin = 'validator'", (p["run_key"],)).fetchall() if p else [])
                     for part, p in prevs.items()}
        if record:
            import kb_easy
            staged = {}
            for part, d in parts:
                env = envs[part]
                install_groups(vr, part, prevs[part], prev_rows[part], decisions)
                groups, detail = kb_easy.detail_fn(vr, env)
                tcs_rows = [tc_row(keys[part], t) for t in env.tcs]
                dup = [i for i, n in Counter(r["tc_id"] for r in tcs_rows).items() if n > 1]
                if dup:
                    print(f"  WARNING: {len(dup)} test case id(s) used twice in {PART_NAMES[part]} (e.g. {dup[:3]}); the test "
                          "case row is recorded once, every finding is kept", flush=True)
                staged[part] = (run_row(keys[part], batch, part, d, run_dir, env, label, created, kb_sha, groups), tcs_rows,
                                [r for t in env.tcs for r in finding_rows(keys[part], t, dmap, eidx, created, detail)])
                write_ledger_rows(keys[part], *staged[part])  # the durable record first; the database is a cache of it
            for part, (rrow, tcs_rows, f_rows) in staged.items():
                insert(con, "validation_run", rrow, strict=True)
                for r in tcs_rows:
                    insert(con, "run_test_case", r)
                for r in f_rows:
                    insert(con, "finding", r, strict=True)
            con.commit()
        sheets, c_items, usage = {}, {}, {p: run_usage(envs[p]) for p in envs}
        if out_dir:
            brand = brand_of(envs.get("main") or next(iter(envs.values())))
            order = [p for p, _ in parts if p != "main"] + (["main"] if "main" in envs else [])
            for part in order:
                env, prev = envs[part], prevs[part]
                install_groups(vr, part, prev, prev_rows[part], decisions)
                if part == "main":
                    pkg = out_dir
                    must = [i.strip() for i in (a.tcs or "").split(",") if i.strip()]
                    sheet = a.sheet or f"{brand.replace(' ', '_')}_Defect_Demo_Sheet.md"
                    title = a.title or f"{brand} run {label}: defect demo sheet for the BA review"
                    scope_txt = (f"This sheet validates the AI-generated run `{run_dir.name}` ({PART_NAMES[part]}, "
                                 f"{len(env.tcs):,} test cases) with the ATL105 validator and the ATL105 v{SPEC_RELEASE} knowledge "
                                 "base. It shows what changed since the previous recorded run, every defect the validator finds "
                                 "with all affected test cases, and the actual and expected test data of representative test "
                                 "cases. Every finding was produced by the ATL105 validator from the test case definitions and "
                                 "their test data files, every ATL105 text quoted here was found word for word on its PDF page, "
                                 "and every compendium rule cited was checked against the knowledge base.")
                else:
                    sub, sheet = PART_PACKAGES[part]
                    pkg, must = out_dir / sub, []
                    title = f"Run {label}, {PART_NAMES[part]}: defect sheet for the BA review"
                    scope_txt = (f"{PART_NAMES[part].capitalize()} of the run set `{run_dir.name}`. The sheet shows every "
                                 "defect the validator finds in this part, with all affected test cases, and the actual and "
                                 "expected test data of representative test cases.")
                ids = pick(vr, env, must)
                unknown = [i for i in must if i not in {t.id for t in env.tcs}]
                if unknown:
                    sys.exit(f"--tcs: not in the run: {unknown}")
                if not ids:
                    ids = [t.id for t in env.tcs[:3]]
                gids = [i.strip() for i in (a.guides or "").split(",") if i.strip()] if part == "main" else []
                by_id = {t.id: t for t in env.tcs}
                guideable = {t.id for t in env.tcs if t.msgs and all(
                    isinstance(m, dict) and "Standard Message Data Segment" in m for m in t.msgs.values())}
                skipped = [i for i in gids if i not in guideable]
                if skipped:
                    print(f"  no step-by-step guide for {skipped}: a step without Segment 100", flush=True)
                gids = [i for i in gids if i in guideable and i in ids]
                if not gids:
                    gids = sorted([i for i in ids if i in guideable],
                                  key=lambda i: (by_id[i].verdict != "FAIL", ids.index(i)))[:5 if part == "main" else 2]
                gids = gids or ["-"]  # write_package treats an empty list as 'all'; '-' matches no test case
                c_items[part] = c_items_for(vr, env, set(ids), dmap, eidx)
                prev = prevs[part]
                intro = intro_md(vr, part, env, prev, decisions, label, keys[part], prev["run_key"] if prev else None,
                                 stand_ins.get(part))
                outro = ((parts_md(vr, envs, sheets, out_dir) + "\n") if part == "main" and len(envs) > 1 else "")
                outro += grounding_md(con, vr, env, dmap, keys[part], *usage[part][:2]) + "\n" + ai_block_md(keys[part])
                command = "python knowledge_base/atl105_kb.py " + " ".join(
                    f'"{x}"' if " " in x else x for x in sys.argv[1:]) if sys.argv[1:] else "atl105_kb.py validate-run"
                print(f"Writing {PART_NAMES[part]} sheet ({len(ids)} test cases shown) ...", flush=True)
                view, guides, overview = vr.write_package(pkg, env, ids, command, gids, sheet, title, scope_txt, intro, outro)
                sheets[part] = overview
            for part in envs:
                if out_dir and part in sheets and record:
                    unverified = {k: s for k, s in envs[part].refs.status.items() if s != "verified"}
                    con.execute("UPDATE validation_run SET output_folder = ?, sheet = ?, refs_unverified = ? WHERE run_key = ?",
                                (str(sheets[part].parent), str(sheets[part]), jdump(unverified), keys[part]))
            worklist = worklist_md(con, vr, out_dir, run_dir.name, keys, envs, dmap, usage, decisions, c_items, record)
        else:
            worklist = None
        if record and out_dir:
            con.commit()
            for part in envs:  # snapshot again with the sheet paths (atomic: the first snapshot survives a failure here)
                write_ledger(con, keys[part])
        easy = []
        if record and sheets:
            import kb_easy
            easy = kb_easy.write_easy_sheets(con, batch)
    problems = 0
    if sheets:
        import kb_review
        problems = kb_review.check_citations(list(sheets.values()) + easy + ([worklist] if worklist else []), quiet=True)
    print("")
    for part, env in envs.items():
        v = Counter(t.verdict for t in env.tcs)
        top = Counter()
        for t in env.tcs:
            for d in {f["defect"] for f in t.findings if f["cat"] in ("TD", "TC")}:
                top[d] += 1
        print(f"{PART_NAMES[part]}: run key {keys[part]}  {verdict_text(v)}")
        print(f"   test data / test case defects: " + (", ".join(f"{d} {n:,}" for d, n in top.most_common(10)) or "none"))
        if prevs.get(part):
            print(f"   compared with {prevs[part]['run_key']}")
        if part in sheets:
            print(f"   sheet: {sheets[part]}")
            unverified = {k: s for k, s in env.refs.status.items() if s != "verified"}
            print(f"   ATL105 references used: {len(env.refs.used)}; not verified: {unverified or 'none'}")
    if worklist:
        print(f"AI review worklist: {worklist}")
    for p in easy:
        print(f"Easy-read sheet (one example per problem, for manual validation): {p}")
    if sheets and not record:
        print("No easy-read sheet: it is written from the knowledge base, and this run was not recorded (--no-record).")
    print(f"Recorded in the knowledge base: {'yes' if record else 'no (--no-record)'}; compendium citations in the sheets: "
          + ("all valid" if not problems else f"{problems} problem(s) - see check-citations"))
    return 1 if problems else 0


def history_cmd(run_key=None, defect=None):
    with connect() as con:
        if run_key:
            key = resolve_run_key(con, run_key)
            r = con.execute("SELECT * FROM validation_run WHERE run_key = ?", (key,)).fetchone() if key else None
            if not r:
                print(f"No recorded run {run_key!r}.")
                return 1
            print(f"{r['run_key']} ({r['label']}, {PART_NAMES.get(r['part'], r['part'])}) validated {r['validated_at']} - "
                  f"{r['tc_count']:,} test cases, {r['td_file_count']:,} test data files - {verdict_text(jload(r['verdicts'], {}))}")
            print(f"  folder {r['run_folder']}\n  build {r['build_id']}; validator {r['validator']} sha256 {r['validator_sha256'][:12]}; "
                  f"ATL105 text release {r['spec_text']}\n  sheet {r['sheet'] or '-'}; status {r['status']}")
            for d, n in sorted(jload(r["defect_tc_counts"], {}).items(), key=lambda kv: -kv[1]):
                print(f"   {d:<6} {n:>6,} test cases")
            ai = con.execute("SELECT verdict, COUNT(*) n FROM finding WHERE run_key = ? AND origin != 'validator' AND "
                             "reviewer_status != 'superseded' GROUP BY verdict", (key,)).fetchall()
            print("  AI / SME review: " + (", ".join(f"{x['verdict']} {x['n']}" for x in ai) or "none recorded"))
            for x in con.execute("SELECT uid, verdict, tc_id, defect_id, reviewer_status, why FROM finding WHERE run_key = ? AND "
                                 "origin != 'validator' ORDER BY id", (key,)):
                print(f"   {x['uid'][:8]}  {x['verdict']:<20} {x['tc_id'] or '(run)':<10} {x['defect_id']:<5} "
                      + ("SUPERSEDED  " if x["reviewer_status"] == "superseded" else "") + (x["why"] or "")[:70])
            return 0
        runs = con.execute("SELECT * FROM validation_run ORDER BY validated_at").fetchall()
        if not runs:
            print("No validation run recorded yet.")
            return 0
        if defect:
            print(f"Test cases with {defect} per recorded run:")
            for r in runs:
                print(f"  {r['run_key']:<70} {jload(r['defect_tc_counts'], {}).get(defect, 0):>7,} of {r['tc_count']:,}")
            return 0
        for r in runs:
            ai = con.execute("SELECT COUNT(*) FROM finding WHERE run_key = ? AND origin != 'validator' AND reviewer_status != "
                             "'superseded'", (r["run_key"],)).fetchone()[0]
            print(f"{r['run_key']:<70} {r['label'] or '':<8} {r['tc_count']:>6,} TCs  {verdict_text(jload(r['verdicts'], {}))}  "
                  f"AI review {ai}  [{r['status']}]")
    return 0
