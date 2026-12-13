"""L5 automated cross-check of a rendered BR defect sheet and its data (independent code path from the renderer)."""

import collections
import csv
import html
import json
import random
import re
from pathlib import Path

from . import spec_text
from .jsonio import load_json, resolve_pointer, sha256_file
from .pipeline import read_json, read_jsonl, write_json

LEAK_TERMS = ("Compendium", "run_set", "MANIFEST.json", "build_manifest", "test_data_meta", "2026-4", "2026-3", "TransArmor",
              "Conexxus", "PIPS", "response code", "Response Code", " SME", "SME ", "Agree", "Disagree")
ROOT_ALLOWED = {"Consolidated_Defect_Report.md", "Consolidated_Defect_Report.html", "RULEBOOK-REVIEW.md", "RULEBOOK-REVIEW.html",
                "Pending_Review.md", "pending_clusters.json", "Run_Summary.md", "run_summary.json",
                "complete_Defect_Report.md", "complete_Defect_Report.html",
                "total_Consildated_BR_Defect.md", "total_Consildated_BR_Defect.html", "SEALED.json"}


def crosscheck(br_dir: Path, delivery_root: Path, sample: int = 40, seed: int = 20261213) -> dict:
    br = br_dir.name
    data = br_dir / "data"
    results = []

    def add(check, ok, detail, status=None):
        results.append({"check": check, "status": status or ("PASS" if ok else "FAIL"), "detail": detail})

    clusters = read_json(data / "clusters.json", {})
    confirmed = {cid for cid, c in clusters.items() if c.get("l2_verdict") == "CONFIRMED"}
    reported_path = data / "findings_reported.jsonl"
    findings = [f for f in read_jsonl(reported_path if reported_path.is_file() else data / "findings.jsonl")
                if f.get("cluster_id") in confirmed]
    record = read_json(data / "run_record.json", {})
    md_path = br_dir / "Defect_Report.md"
    md = md_path.read_text(encoding="utf-8") if md_path.is_file() else ""

    # 1. Recount per defect from the confirmed findings and compare with "Defect numbers in this sheet".
    per = collections.defaultdict(lambda: [set(), set()])
    for f in findings:
        did = "D-" + f["rule_id"].replace("REQ-", "", 1)
        if f.get("tc_id"):
            per[did][0].add(f["tc_id"])
        if f.get("file") and f.get("entity_kind") == "td":
            per[did][1].add(f["file"])
    table = {m.group(1): (int(m.group(2).replace(",", "")), int(m.group(3).replace(",", "")))
             for m in re.finditer(r"<tr><td>\d+</td><td><code>(D-[A-Z]+-\d+)</code>.*?</td><td>(?:High|Medium|Low)</td>"
                                  r"<td>([\d,]+)</td><td>([\d,]+)</td></tr>", md)}
    mismatch = [d for d in per if table.get(d) != (len(per[d][0]), len(per[d][1]))]
    extra = [d for d in table if d not in per]
    add("recount: defects, test cases and test data files per defect", bool(md) and not mismatch and not extra,
        f"{len(per)} defects recomputed; mismatches {mismatch}; in sheet but not in data {extra}")

    # 2. Re-verify every quote printed in the sheet.
    spec = spec_text.load()
    quotes = re.findall(r"PDF p\.(\d+) \([^)]*\)\*\*(?:, [^\n]*?)?: \"(.*?)\" (✅|❌ not verified)", md)
    bad = [(p, q[:60]) for p, q, mark in quotes if mark != "✅" or not spec.verify(html.unescape(q), int(p))["found"]]
    add("quotes: every printed quote re-verified on its 2026-5 page", (bool(quotes) or not per) and not bad,
        f"{len(quotes)} quotes checked; failures {bad[:5]}")

    # 3. Re-open a seeded random sample of reported findings and re-read the value at the JSON pointer.
    rng = random.Random(seed)
    td_findings = [f for f in findings if f.get("entity_kind") == "td" and str(f.get("file", "")).startswith("test_data/")]
    wrong = []
    for f in rng.sample(td_findings, min(sample, len(td_findings))):
        value, _, _ = load_json(delivery_root.joinpath(*f["file"].split("/")))
        try:
            v = resolve_pointer(value, f["json_pointer"])
            actual = v if isinstance(v, str) else json.dumps(v, ensure_ascii=False, sort_keys=True)
        except (KeyError, IndexError, TypeError, ValueError):
            actual = "(absent)"
        if actual != f["actual"]:
            wrong.append((f["instance_id"], f["actual"][:30], actual[:30]))
    add("examples: re-read actual values at their JSON pointers", not wrong,
        f"{min(sample, len(td_findings))} sampled; mismatches {wrong[:5]}")

    # 4. Coverage ledger completeness.
    with open(data / "coverage_ledger.csv", encoding="utf-8") as stream:
        ledger = list(csv.DictReader(stream))
    td_rows = {r["id"]: r for r in ledger if r["kind"] == "td"}
    td_on_disk = {"test_data/" + p.name for p in (delivery_root / "test_data").glob("*.json")}
    missing = sorted(td_on_disk - set(td_rows))
    not_eval = sorted(k for k, r in td_rows.items() if r["l0_parsed"] != "True" or int(r["l1_rules_evaluated"]) == 0)
    add("ledger: every test data file parsed and evaluated", not missing and not not_eval,
        f"{len(td_on_disk)} TD files on disk; missing rows {missing[:5]}; not evaluated {not_eval[:5]}")
    tc_rows = [r for r in ledger if r["kind"] == "tc"]
    with open(delivery_root / "test_cases" / "test_cases.jsonl", encoding="utf-8-sig") as stream:
        n_lines = sum(1 for line in stream if line.strip())
    classes = read_json(data / "classes.json", {})
    unproven = [c for c, v in classes.items() if not v["proof"]["proven"]]
    in_class = sum(len(v["members"]) for v in classes.values())
    add("ledger: every test case evaluated and assigned to a proven class",
        len(tc_rows) == n_lines and in_class == n_lines and not unproven,
        f"{n_lines} TC lines; {len(tc_rows)} ledger rows; {in_class} class members; unproven classes {unproven[:5]}")
    reviewed = sum(1 for c in clusters.values() if c.get("l2_verdict"))
    add("AI review: every failure pattern has a verdict (unreviewed patterns are held back)", True,
        f"{reviewed}/{len(clusters)} patterns reviewed; {len(clusters) - reviewed} pending (not in the sheet)",
        status="PASS" if reviewed == len(clusters) else "PENDING")

    # 5. Leak scan of the defect sections; delivery text (test case names, test data) is removed first.
    body = md.split("## Defect numbers in this sheet", 1)[-1]
    body = re.sub(r"<details><summary>All [\d,]+ test cases \(ID - name\)</summary>.*?</details>", "", body, flags=re.S)
    body = re.sub(r"\*\*Name:\*\* \*.*?\*<br>", "", body)
    body = re.sub(r"```jsonc.*?```", "", body, flags=re.S)
    leaks = [t for t in LEAK_TERMS if t in body]
    add("leak scan: no excluded source, artifact, response-code or verdict wording", not leaks, f"terms found: {leaks}")

    # 6. Scope and read-only inputs.
    allowed = {p.name for p in delivery_root.parent.iterdir() if p.is_dir()}
    others = [p.name for p in br_dir.parent.iterdir() if p.name not in allowed and p.name not in ROOT_ALLOWED]
    add("scope: output root holds only BR folders of this delivery and run-level reports", not others, f"other entries: {others}")
    changed = [i["rel"] for i in (record.get("delivery") or {}).get("inventory", [])
               if i.get("sha256") and (delivery_root / i["rel"]).is_file() and sha256_file(delivery_root / i["rel"]) != i["sha256"]]
    add("inputs: in-scope delivery files unchanged since the run (read-only)", not changed, f"changed: {changed}")

    status = "FAIL" if any(r["status"] == "FAIL" for r in results) else (
        "PASS" if all(r["status"] == "PASS" for r in results) else "PASS (with pending review)")
    summary = {"br": br, "run_id": record.get("run_id"), "results": results, "status": status}
    write_json(data / "crosscheck.json", summary)
    return summary
