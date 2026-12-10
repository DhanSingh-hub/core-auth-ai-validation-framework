"""Shared storage for the ATL105 knowledge base: paths, SQLite schema, connection and citation helpers.

The database is a cache that can always be rebuilt: the specification part from the compendium PDF
(kb_build.py) and the validation history from the tracked ledger in history/ (kb_runs.py).
"""

import hashlib
import json
import os
import re
import sqlite3
import sys
import unicodedata
from contextlib import contextmanager
from datetime import datetime, timezone
from pathlib import Path

KB_DIR = Path(__file__).resolve().parent
MODULE_DIR = KB_DIR.parent
DB_PATH = KB_DIR / "atl105_knowledge.db"
PDF_PATH = MODULE_DIR / "ATL105_Reference_Compendium.pdf"
SOURCE_DIR = KB_DIR / "source"
TEXT_PATH = SOURCE_DIR / "ATL105_Reference_Compendium_v2026-5.txt"
RULES_JSONL = SOURCE_DIR / "atl105_rules_v2026-5.jsonl"
HISTORY_DIR = KB_DIR / "history"
RUNS_LEDGER_DIR = HISTORY_DIR / "runs"
REVIEWS_LEDGER = HISTORY_DIR / "reviews.jsonl"
DECISIONS_LEDGER = HISTORY_DIR / "decisions.jsonl"
TRAINING_DIR = KB_DIR / "training"
PROMPT_PATH = KB_DIR / "prompts" / "ATL105_VALIDATION_PROMPT.md"
DEFECT_MAP_PATH = KB_DIR / "defect_rule_map.json"
VALIDATOR_SCRIPT = MODULE_DIR / "scripts" / "validate-run-and-build-manual-validation.py"
MSGSPEC_DIR = MODULE_DIR / "specifications" / "ATL105" / "docs" / "specs"
# The ATL105 Message Format Specifications release that new runs are validated against and that the BA checks findings in by
# hand (MANUAL_SPEC): the one pinned in atl105-spec-version.json. Only its PDF is stored (release -> (file, PDF pages)), so a
# sheet can never point to a retired release.
SPEC_PIN = json.loads((MSGSPEC_DIR / "atl105-spec-version.json").read_text(encoding="utf-8"))
MANUAL_SPEC = SPEC_PIN["release"]
MSGSPECS = {MANUAL_SPEC: (SPEC_PIN["pdf"]["file"], SPEC_PIN["pdf"]["pages"])}
RETIRED_SPECS = tuple(SPEC_PIN["retiredReleases"])

SPEC_RELEASE = "2026-5"
SCHEMA_VERSION = 1
FAMILIES = {  # family -> expected rule count in the compendium (p1: 847 atomic rules)
    "SEG-RULE": 254, "ELEM-A-RULE": 127, "ELEM-B-RULE": 141,
    "VARINFO-RULE": 197, "ADDINFO-RULE": 63, "CODE-RULE": 65,
}
EXPECTED_RULES = sum(FAMILIES.values())
EXPECTED_STATUS = {"new": 96, "updated": 14, "retired": 2}  # change notes on compendium p9, p47, p84, p218, p268
EXPECTED_PAGES = 294
RULE_ID_RE = re.compile(r"\b(SEG-RULE|ELEM-A-RULE|ELEM-B-RULE|VARINFO-RULE|ADDINFO-RULE|CODE-RULE)-(\d{3})\b")
# Defect kinds added by the knowledge base on top of the validator's taxonomy (runs with test_data_meta sidecars)
KB_DEFECTS = {
    "I-11": dict(cat="INPUT", rules=set(), refs=[],
                 title="Declared run-time link: a format-valid stand-in the test harness replaces with a value of the previous "
                       "response (test_data_meta valueSubstitutions, kind runtime_link)",
                 check="Open the step's test_data_meta/<file>.meta.json: valueSubstitutions lists the field with kind "
                       "runtime_link and the replaceWith expression.",
                 fix="No change in the test data - the harness substitutes the value at run time (replaceWith); recalculate "
                     "the segment length after the substitution."),
    "I-12": dict(cat="INPUT", rules=set(), refs=[],
                 title="Declared client value: a provisional stand-in in the element's own layout until the client supplies "
                       "the real value (test_data_meta valueSubstitutions, kind awaiting_client_value)",
                 check="Open the step's test_data_meta/<file>.meta.json: valueSubstitutions lists the field with kind "
                       "awaiting_client_value; the test case lists it in awaiting_inputs.",
                 fix="Client to supply the value; recalculate the segment length when it is filled in."),
}

SCHEMA = """
CREATE TABLE IF NOT EXISTS kb_meta (key TEXT PRIMARY KEY, value TEXT);

-- ---------------------------------------------------------------- specification (rebuilt from the PDF)
CREATE TABLE IF NOT EXISTS spec_page (
  page INTEGER PRIMARY KEY, part TEXT NOT NULL, text TEXT NOT NULL, raw_text TEXT NOT NULL,
  char_count INTEGER NOT NULL, sha256 TEXT NOT NULL);
CREATE VIRTUAL TABLE IF NOT EXISTS spec_page_fts USING fts5(text, content='spec_page', content_rowid='page',
  tokenize='porter unicode61');

CREATE TABLE IF NOT EXISTS spec_section (
  id INTEGER PRIMARY KEY, part TEXT NOT NULL, kind TEXT NOT NULL, key TEXT, heading TEXT NOT NULL,
  spec_refs TEXT, page_start INTEGER NOT NULL, page_end INTEGER NOT NULL, text TEXT NOT NULL);
CREATE INDEX IF NOT EXISTS ix_section_kind_key ON spec_section(kind, key);
CREATE VIRTUAL TABLE IF NOT EXISTS spec_section_fts USING fts5(heading, text, content='spec_section', content_rowid='id',
  tokenize='porter unicode61');

CREATE TABLE IF NOT EXISTS spec_rule (
  rule_id TEXT PRIMARY KEY, family TEXT NOT NULL, num INTEGER NOT NULL, text TEXT NOT NULL, body TEXT NOT NULL,
  condition TEXT, expected TEXT, spec_refs TEXT NOT NULL, compendium_page INTEGER NOT NULL,
  change_status TEXT NOT NULL, is_retired INTEGER NOT NULL DEFAULT 0);
CREATE VIRTUAL TABLE IF NOT EXISTS spec_rule_fts USING fts5(rule_id, text, content='spec_rule', content_rowid='rowid',
  tokenize='porter unicode61');
CREATE TABLE IF NOT EXISTS spec_rule_link (
  rule_id TEXT NOT NULL, link_type TEXT NOT NULL, link_key TEXT NOT NULL, PRIMARY KEY (rule_id, link_type, link_key));
CREATE INDEX IF NOT EXISTS ix_rule_link_key ON spec_rule_link(link_type, link_key);

CREATE TABLE IF NOT EXISTS segment (
  seg_no TEXT PRIMARY KEY, name TEXT NOT NULL, heading TEXT NOT NULL, spec_refs TEXT, direction TEXT, max_length TEXT,
  compendium_page INTEGER NOT NULL, section_id INTEGER NOT NULL);
CREATE TABLE IF NOT EXISTS segment_field (
  seg_no TEXT NOT NULL, seq INTEGER NOT NULL, field_no TEXT, element_no TEXT, name TEXT NOT NULL, length TEXT,
  roc TEXT, description TEXT, compendium_page INTEGER NOT NULL, PRIMARY KEY (seg_no, seq));
CREATE TABLE IF NOT EXISTS element (
  element_no TEXT PRIMARY KEY, name TEXT NOT NULL, heading TEXT NOT NULL, spec_refs TEXT, format TEXT,
  part TEXT NOT NULL, compendium_page INTEGER NOT NULL, section_id INTEGER NOT NULL);
CREATE TABLE IF NOT EXISTS info_table (
  table_key TEXT PRIMARY KEY, appendix TEXT NOT NULL, table_id TEXT NOT NULL, name TEXT NOT NULL, heading TEXT NOT NULL,
  spec_refs TEXT, compendium_page INTEGER NOT NULL, section_id INTEGER NOT NULL);
CREATE TABLE IF NOT EXISTS code_value (
  code_set TEXT NOT NULL, code TEXT NOT NULL, description TEXT NOT NULL, compendium_page INTEGER NOT NULL,
  PRIMARY KEY (code_set, code, description));
CREATE TABLE IF NOT EXISTS spec_flag (
  id INTEGER PRIMARY KEY, flag TEXT NOT NULL, page INTEGER NOT NULL, context TEXT NOT NULL);

-- ---------------------------------------------------------------- ATL105 Message Format Specifications PDFs (rebuilt)
-- Every page of the pinned ATL105 PDF (atl105-spec-version.json) with its printed page label, and where each element, segment
-- and Appendix I table is defined, so that a sheet can say on which PDF page a finding can be checked by hand.
CREATE TABLE IF NOT EXISTS msgspec_page (
  release TEXT NOT NULL, page INTEGER NOT NULL, printed TEXT, text TEXT NOT NULL, sq TEXT NOT NULL,
  PRIMARY KEY (release, page));
CREATE TABLE IF NOT EXISTS msgspec_anchor (
  release TEXT NOT NULL, kind TEXT NOT NULL, key TEXT NOT NULL, name TEXT NOT NULL, page INTEGER NOT NULL, printed TEXT,
  PRIMARY KEY (release, kind, key));

-- ---------------------------------------------------------------- validation knowledge (taxonomy and guardrails)
CREATE TABLE IF NOT EXISTS defect_type (
  defect_id TEXT PRIMARY KEY, category TEXT NOT NULL, category_label TEXT NOT NULL, verdict_effect TEXT,
  title TEXT NOT NULL, check_how TEXT, fix TEXT, compendium_rules TEXT, source TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS guardrail (id TEXT PRIMARY KEY, text TEXT NOT NULL, source TEXT NOT NULL);

-- ---------------------------------------------------------------- validation history (rebuilt from history/)
CREATE TABLE IF NOT EXISTS validation_run (
  run_key TEXT PRIMARY KEY, batch TEXT NOT NULL, run_folder TEXT NOT NULL, run_name TEXT NOT NULL, part TEXT NOT NULL,
  label TEXT, build_id TEXT, validated_at TEXT NOT NULL, validator TEXT, validator_sha256 TEXT, spec_text TEXT,
  kb_source_sha256 TEXT, tc_count INTEGER, td_file_count INTEGER, verdicts TEXT, defect_tc_counts TEXT,
  test_cases_sha256 TEXT, output_folder TEXT, sheet TEXT, refs_unverified TEXT, status TEXT, notes TEXT, groups TEXT);
CREATE TABLE IF NOT EXISTS run_test_case (
  run_key TEXT NOT NULL, tc_id TEXT NOT NULL, display_id TEXT, scenario_id TEXT, name TEXT, objective TEXT,
  status TEXT, polarity TEXT, verdict TEXT, line INTEGER, td_files TEXT, PRIMARY KEY (run_key, tc_id));
CREATE TABLE IF NOT EXISTS finding (
  id INTEGER PRIMARY KEY, uid TEXT UNIQUE, run_key TEXT NOT NULL, tc_id TEXT, step INTEGER, origin TEXT NOT NULL,
  defect_id TEXT, category TEXT, rule TEXT, severity TEXT, title TEXT, label TEXT, field TEXT, value TEXT,
  why TEXT, fix TEXT, refs TEXT, compendium_rules TEXT, quote TEXT, verdict TEXT, confidence TEXT,
  reviewer TEXT, reviewer_status TEXT NOT NULL DEFAULT 'unreviewed', created_at TEXT NOT NULL, supersedes TEXT,
  detail TEXT);
CREATE INDEX IF NOT EXISTS ix_finding_run ON finding(run_key, defect_id);
CREATE INDEX IF NOT EXISTS ix_finding_tc ON finding(run_key, tc_id);
CREATE TABLE IF NOT EXISTS review_decision (
  id INTEGER PRIMARY KEY, uid TEXT UNIQUE, decided_at TEXT NOT NULL, decided_by TEXT NOT NULL, scope TEXT NOT NULL,
  defect_id TEXT, pattern TEXT, decision TEXT NOT NULL, rationale TEXT NOT NULL, compendium_rules TEXT, run_key TEXT,
  active INTEGER NOT NULL DEFAULT 1);
"""


def now_iso():
    return datetime.now(timezone.utc).astimezone().isoformat(timespec="seconds")


def sha256_file(path, chunk=1 << 20):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for block in iter(lambda: fh.read(chunk), b""):
            h.update(block)
    return h.hexdigest()


def sha256_text(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def atomic_write_bytes(path, data):
    """Write to a temporary file in the same folder, then replace: an interrupted write never destroys the previous file."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(path.name + ".tmp")
    with open(tmp, "wb") as fh:
        fh.write(data)
        fh.flush()
        os.fsync(fh.fileno())
    os.replace(tmp, path)


def append_jsonl(path, row):
    """Append one record to a ledger and force it to disk before the caller touches the database."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "a", encoding="utf-8", newline="\n") as fh:
        fh.write(json.dumps(row, ensure_ascii=False) + "\n")
        fh.flush()
        os.fsync(fh.fileno())


def utf8_stdout():
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8")
        except (AttributeError, ValueError):
            pass


@contextmanager
def connect(path=DB_PATH, must_exist=True):
    """Open the knowledge base. journal_mode=DELETE avoids WAL side files that OneDrive may lock or sync half-written."""
    path = Path(path)
    if must_exist and not path.exists():
        sys.exit(f"Knowledge base not found: {path}\nBuild it first:  python knowledge_base/atl105_kb.py build")
    con = sqlite3.connect(str(path))
    con.row_factory = sqlite3.Row
    con.execute("PRAGMA journal_mode=DELETE")
    con.execute("PRAGMA foreign_keys=ON")
    try:
        yield con
        con.commit()
    finally:
        con.close()


def ensure_schema(con):
    con.executescript(SCHEMA)
    migrate(con)
    con.execute("INSERT OR REPLACE INTO kb_meta(key, value) VALUES ('schema_version', ?)", (str(SCHEMA_VERSION),))


# columns added after a table was first created. finding.detail: where / actual / expected / test data lines / ATL105 text
# of a validator finding (JSON); validation_run.groups: the defect groups of the run's sheet (JSON).
MIGRATIONS = {"finding": {"supersedes": "TEXT", "detail": "TEXT"}, "validation_run": {"groups": "TEXT"}}


def migrate(con):
    for table, cols in MIGRATIONS.items():
        have = {r[1] for r in con.execute(f"PRAGMA table_info({table})")}
        for col, typ in cols.items():
            if col not in have:
                con.execute(f"ALTER TABLE {table} ADD COLUMN {col} {typ}")


def meta(con, key, default=None):
    row = con.execute("SELECT value FROM kb_meta WHERE key = ?", (key,)).fetchone()
    return row["value"] if row else default


def set_meta(con, key, value):
    con.execute("INSERT OR REPLACE INTO kb_meta(key, value) VALUES (?, ?)",
                (key, value if isinstance(value, str) else json.dumps(value, ensure_ascii=False)))


def jdump(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True)


def jload(text, default=None):
    if text in (None, ""):
        return default
    try:
        return json.loads(text)
    except (TypeError, ValueError):
        return default


def squash(text):
    """Whitespace- and dash-insensitive form used to compare quotes with rule text."""
    text = (text or "").replace("\u2013", "-").replace("\u2014", "-").replace("\u2192", "->").replace("\u2026", "...")
    text = text.replace("\u201c", '"').replace("\u201d", '"').replace("\u2018", "'").replace("\u2019", "'")
    return re.sub(r"\s+", " ", text).strip().lower()


def spec_sq(text):
    """Letters and digits only (lower case, NFKC): how a quote is found on an ATL105 PDF page whatever the line breaks,
    hyphenation, dashes and quote marks of the extraction."""
    return re.sub(r"[^a-z0-9]", "", unicodedata.normalize("NFKC", text or "").lower())


def rule_ids_in(text):
    return [f"{m.group(1)}-{m.group(2)}" for m in RULE_ID_RE.finditer(text or "")]


# Anything that looks like a rule id, in any case and with any number of digits, so that SEG-RULE-9999, seg-rule-12 or an
# invented family (ELEM-RULE-001, ELEM-C-RULE-001) is caught instead of silently ignored.
RULE_TOKEN_RE = re.compile(r"(?i)\b(SEG|ELEM(?:-[A-Z])?|VARINFO|ADDINFO|CODE)[-_]RULE[-_](\d+)\b")


def rule_tokens(text):
    """-> [(token as written, canonical id or None when malformed)]."""
    out = []
    for m in RULE_TOKEN_RE.finditer(text or ""):
        fam, num = m.group(1).upper(), m.group(2)
        out.append((m.group(0), f"{fam}-RULE-{num}" if len(num) == 3 else None))
    return out


def check_rule_ids(con, rule_ids, allow_retired=False):
    """-> (ok, problems). Every id must exist in the compendium; retired rules are rejected unless allowed."""
    problems = []
    for rid in rule_ids:
        rid = rid.strip().upper()
        if not RULE_ID_RE.fullmatch(rid):
            problems.append(f"{rid}: not a valid rule id (FAMILY-RULE-NNN, e.g. SEG-RULE-012)")
            continue
        row = con.execute("SELECT is_retired FROM spec_rule WHERE rule_id = ?", (rid,)).fetchone()
        if row is None:
            problems.append(f"{rid}: not a rule of the ATL105 v{SPEC_RELEASE} compendium (invented or mistyped id)")
        elif row["is_retired"] and not allow_retired:
            problems.append(f"{rid}: RETIRED in v{SPEC_RELEASE} - do not use it as the basis of a finding")
    return not problems, problems


def check_quote(con, quote, rule_ids=(), page=None):
    """-> (ok, source). The quote must appear word for word (whitespace / dash / quote-insensitive) in one of the cited
    rules, or on the cited compendium page (a sentence may run on to the next page). There is no fallback to other rules or
    pages, so a quote can never be attributed to a source it does not come from."""
    q = squash(quote).strip(' "')
    if not q:
        return True, None
    for rid in rule_ids:
        row = con.execute("SELECT text FROM spec_rule WHERE rule_id = ?", (rid.strip().upper(),)).fetchone()
        if row and q in squash(row["text"]):
            return True, rid.strip().upper()
    if page is not None:
        text = " ".join(r["text"] for r in con.execute("SELECT text FROM spec_page WHERE page IN (?, ?) ORDER BY page",
                                                       (int(page), int(page) + 1)))
        if q in squash(text):
            return True, f"compendium p.{int(page)}"
    return False, None


def check_spec_quote(con, quote, page, release=MANUAL_SPEC):
    """-> (ok, source). The quote must be word for word (letters and digits) on that page of the ATL105 PDF of the release,
    or run on to the next page - for points in chapters the compendium does not cover (guardrail G-09)."""
    key = spec_sq(quote)
    rows = dict(con.execute("SELECT page, sq FROM msgspec_page WHERE release = ? AND page IN (?, ?)",
                            (release, int(page), int(page) + 1)).fetchall())
    if key and int(page) in rows and (key in rows[int(page)] or key in rows[int(page)] + rows.get(int(page) + 1, "")):
        return True, f"ATL105 {release}, PDF p.{int(page)}"
    return False, None
