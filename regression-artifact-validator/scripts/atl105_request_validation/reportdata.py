"""Everything a report needs, recomputed from the findings store, ledger and rule book (never typed by an AI)."""

import collections
import csv
import json
import os
from pathlib import Path

from . import rulebook, spec_text
from .defects import build_defects, defect_id
from .jsonio import load_json, resolve_pointer
from .paths import DEFAULT_DELIVERY, SPEC_PDF
from .pipeline import read_json, read_jsonl

EXCLUDED_SOURCES = ("ATL105 Reference Compendium; other ATL105 versions (2026-3, 2026-4) and addenda (incl. TransArmor); "
                    "network, EMV and other product guides (incl. IIN, Petroleum, Conexxus, InComm); earlier defect reports and "
                    "earlier runs; MANIFEST.json, build_manifest.json, run_set.json, DELIVERY_CONTRACT.md, coverage\\, reports\\, "
                    "test_data_meta\\ and the generator's own validation/coverage/readiness files")
SCOPE_STATEMENT = ("Request level only: BR, scenarios, test cases and test data JSON. Not in scope: response codes and expected "
                   "responses, wire conversion by the Provo converter, coverage gaps, the generator's open questions (open items, "
                   "fact tickets) and a readiness status as a defect in itself (pending/blocked status, awaiting inputs, test cases "
                   "without test data). Test cases and values that carry a DEV readiness status (pending_sme, needs_client_input, "
                   "requires_review, blocked_verification) are validated like all others and their defects are reported.")
DEV_REASON_ORDER = ("pending_sme", "needs_client_input", "requires_review", "blocked_verification", "blocked_no_test_data")


class ReportData:
    def __init__(self, br_dir: Path, delivery_root: Path = None):
        self.br_dir = Path(br_dir)
        self.br = self.br_dir.name
        self.delivery_root = Path(delivery_root or DEFAULT_DELIVERY) / self.br
        data = self.br_dir / "data"
        self.record = read_json(data / "run_record.json", {})
        reported = data / "findings_reported.jsonl"
        not_rejected = read_jsonl(reported if reported.is_file() else data / "findings.jsonl")
        self.rejected = read_jsonl(data / "rejected.jsonl")
        self.suppressed = read_jsonl(data / "suppressed.jsonl")
        self.suppressed_count = len(self.suppressed)
        self.clusters = read_json(data / "clusters.json", {})
        confirmed = {cid for cid, c in self.clusters.items() if c.get("l2_verdict") == "CONFIRMED"}
        # Only AI-confirmed failure patterns are reported; unreviewed patterns wait in Pending_Review.md.
        self.findings = [f for f in not_rejected if f.get("cluster_id") in confirmed]
        self.pending = [f for f in not_rejected if f.get("cluster_id") not in confirmed]
        self.classes = read_json(data / "classes.json", {})
        self.summaries = read_jsonl(data / "tc_summaries.jsonl")
        self.summary_by_id = {s["tc_id"]: s for s in self.summaries}
        self.diff = read_json(data / "diff.json")
        self.review_import = read_json(data / "review_import.json", {})
        self.candidates = read_json(data / "ai_candidates.json", [])
        self.verification = read_json(data / "rule_verification.json", {})
        self.rules = {r["rule_id"]: r for r in rulebook.load_rules()}
        self.defects = build_defects(self.findings, self.rules, self.clusters)
        self.by_defect = collections.defaultdict(list)
        for f in self.findings:
            self.by_defect[defect_id(f["rule_id"])].append(f)
        self.by_tc = collections.defaultdict(list)
        for f in self.findings:
            if f.get("tc_id"):
                self.by_tc[f["tc_id"]].append(f)
        with open(data / "coverage_ledger.csv", encoding="utf-8") as stream:
            self.ledger = list(csv.DictReader(stream))
        self.spec = spec_text.load()
        self._td_cache = {}
        self._tc_cache = {}
        brdoc, _, _ = load_json(self.delivery_root / "requirements_scenarios" / "business_requirements.json")
        self.br_meta = ((brdoc or {}).get("business_requirements") or [{}])[0]
        self.build_id = (self.record.get("delivery") or {}).get("build_id") or ((brdoc or {}).get("meta") or {}).get("build_id")

    def reported_defects(self):
        return self.defects

    def tc_raw(self, tc_id):
        if tc_id not in self._tc_cache:
            line_no = (self.summary_by_id.get(tc_id) or {}).get("line_no")
            value = None
            with open(self.delivery_root / "test_cases" / "test_cases.jsonl", encoding="utf-8-sig") as stream:
                for n, line in enumerate(stream, 1):
                    if n == line_no:
                        value = json.loads(line)
                        break
            self._tc_cache[tc_id] = value or {}
        return self._tc_cache[tc_id]

    # --- facts ------------------------------------------------------------------------------------------
    @property
    def counts(self):
        return self.record.get("counts", {})

    def l3_reviewed_tcs(self) -> int:
        return sum(len(c["members"]) for c in self.classes.values() if c.get("l3_verdict"))

    def l2_reviewed_clusters(self) -> int:
        return sum(1 for c in self.clusters.values() if c.get("l2_verdict"))

    def dev_status(self, tc_ids=None):
        """DEV readiness markers (status values, status_reasons codes) of the given test cases; all test cases when None."""
        ids = list(self.summary_by_id) if tc_ids is None else tc_ids
        status, reasons = collections.Counter(), collections.Counter()
        for t in ids:
            s = self.summary_by_id.get(t) or {}
            status[s.get("status") or "(none)"] += 1
            reasons.update(s.get("status_reasons") or [])
        return status, reasons

    def td(self, rel: str):
        if rel not in self._td_cache:
            value, _, error = load_json(self.delivery_root.joinpath(*rel.split("/")))
            self._td_cache[rel] = value if error is None else None
        return self._td_cache[rel]

    def value_at(self, rel: str, ptr: str):
        doc = self.td(rel)
        try:
            return resolve_pointer(doc, ptr) if doc is not None else None
        except (KeyError, IndexError, ValueError, TypeError):
            return None

    def quote_results(self, rule_id: str):
        rule = self.rules[rule_id]
        out = []
        for q, v in zip(rule.get("quotes", []), self.verification.get(rule_id, [])):
            out.append({**q, "found": v.get("found"), "match_mode": v.get("match_mode"),
                        "printed": v.get("printed_page") or self.spec.label(q.get("pdf_page"))})
        return out

    def example_for(self, defect: dict) -> dict:
        """Worked example: first instance of the largest cluster, preferring positive test cases."""
        items = self.by_defect[defect["defect_id"]]
        sizes = collections.Counter(f["cluster_id"] for f in items)
        def key(f):
            s = self.summary_by_id.get(f.get("tc_id")) or {}
            return (-sizes[f["cluster_id"]], 0 if str(s.get("polarity")).lower() == "positive" else 1,
                    s.get("line_no") or 0, f.get("step") or 0)
        return sorted(items, key=key)[0]

    # --- links ----------------------------------------------------------------------------------------------
    def rel_link(self, target: Path) -> str:
        return os.path.relpath(target, self.br_dir).replace("\\", "/")

    def file_link(self, rel: str) -> str:
        return self.rel_link(self.delivery_root.joinpath(*rel.split("/")))

    def file_uri(self, rel: str) -> str:
        return self.delivery_root.joinpath(*rel.split("/")).as_uri()

    def pdf_link(self, page: int) -> str:
        return self.rel_link(SPEC_PDF) + f"#page={page}"

    def pdf_uri(self, page: int) -> str:
        return SPEC_PDF.as_uri() + f"#page={page}"


def tc_ranges(tc_ids) -> str:
    """'TC-001415, TC-001416, TC-001417, TC-001420' -> 'TC-001415..TC-001417, TC-001420'."""
    def split(t):
        head = t.rstrip("0123456789")
        tail = t[len(head):]
        return head, (int(tail) if tail else None), len(tail)
    out, run = [], []
    for t in sorted(set(tc_ids), key=lambda x: (split(x)[0], split(x)[1] or 0)):
        if run and split(t)[0] == split(run[-1])[0] and split(t)[1] is not None and split(run[-1])[1] is not None \
                and split(t)[1] == split(run[-1])[1] + 1:
            run.append(t)
            continue
        if run:
            out.append(run[0] if len(run) == 1 else f"{run[0]}..{run[-1]}")
        run = [t]
    if run:
        out.append(run[0] if len(run) == 1 else f"{run[0]}..{run[-1]}")
    return ", ".join(out)
