"""Rule book loading, structural validation and quote verification."""

import hashlib
import json
from pathlib import Path

from .paths import RULEBOOK_DIR
from . import spec_text

FAMILIES = ("MSG", "FLD", "PRS", "VI", "EMV", "PRD", "TOT", "LIF", "PRG", "DSN", "CIT", "BRS")
CATEGORIES = ("TEST_DATA", "TEST_DESIGN", "BR_SCENARIO")
SEVERITIES = ("High", "Medium", "Low")
SCOPES = ("td", "tc", "scenario", "br", "tc_set")
RUNNABLE_STATUSES = ("proposed", "active")
TEXT_KEYS = ("headline", "rule", "why", "effect", "fix")
CATEGORY_LABELS = {"TEST_DATA": "Test data defect", "TEST_DESIGN": "Test design defect",
                   "BR_SCENARIO": "BR / scenario defect"}


def rule_files(directory: Path = RULEBOOK_DIR) -> list:
    return sorted(Path(directory).glob("rules_*.json"))


def load_rules(directory: Path = RULEBOOK_DIR) -> list:
    rules = []
    for path in rule_files(directory):
        doc = json.loads(path.read_text(encoding="utf-8-sig"))
        for rule in doc.get("rules", []):
            rule["_file"] = path.name
            rules.append(rule)
    return rules


def rulebook_sha(directory: Path = RULEBOOK_DIR) -> str:
    h = hashlib.sha256()
    for path in rule_files(directory):
        h.update(path.name.encode())
        h.update(path.read_bytes())
    return h.hexdigest().upper()


def validate_rule(rule: dict) -> list:
    problems = []
    rid = rule.get("rule_id", "<no id>")
    for key in ("rule_id", "family", "category", "severity", "scope", "check", "quotes", "texts", "status"):
        if key not in rule:
            problems.append(f"{rid}: missing '{key}'")
    if rule.get("family") not in FAMILIES:
        problems.append(f"{rid}: family {rule.get('family')!r} not in {FAMILIES}")
    if rule.get("category") not in CATEGORIES:
        problems.append(f"{rid}: category {rule.get('category')!r} not in {CATEGORIES}")
    if rule.get("severity") not in SEVERITIES:
        problems.append(f"{rid}: severity {rule.get('severity')!r} not in {SEVERITIES}")
    if rule.get("scope") not in SCOPES:
        problems.append(f"{rid}: scope {rule.get('scope')!r} not in {SCOPES}")
    if not rule.get("quotes"):
        problems.append(f"{rid}: at least one verbatim ATL105 2026-5 quote is required")
    for key in TEXT_KEYS:
        if not (rule.get("texts") or {}).get(key):
            problems.append(f"{rid}: texts.{key} is empty")
    return problems


def verify_quotes(rules: list) -> dict:
    """rule_id -> list of verification results (one per quote)."""
    spec = spec_text.load()
    out = {}
    for rule in rules:
        results = []
        for q in rule.get("quotes", []):
            r = spec.verify(q.get("text", ""), q.get("pdf_page"))
            r["section"] = q.get("section")
            results.append(r)
        out[rule["rule_id"]] = results
    return out


def runnable(rules: list, verification: dict) -> tuple:
    """Split rules into (runnable, blocked) - blocked when invalid, not runnable status or a quote fails."""
    ok, blocked = [], []
    for rule in rules:
        problems = validate_rule(rule)
        if rule.get("status") not in RUNNABLE_STATUSES:
            problems.append(f"{rule.get('rule_id')}: status {rule.get('status')!r} is not runnable")
        bad = [r for r in verification.get(rule.get("rule_id"), []) if not r["found"]]
        if bad:
            problems.append(f"{rule.get('rule_id')}: {len(bad)} quote(s) not found on the cited 2026-5 page")
        (blocked if problems else ok).append((rule, problems))
    return [r for r, _ in ok], blocked
