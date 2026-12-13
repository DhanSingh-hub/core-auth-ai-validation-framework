"""Import the tester's exported verification notes and compute agreement metrics for the next run."""

import math
import re
from pathlib import Path

from .pipeline import read_json, read_jsonl, write_json

ROW = re.compile(r"^\|\s*(defect|finding|test_case)\s*\|\s*(.+?)\s*\|\s*(Agree|Disagree|Unsure)?\s*\|\s*(.*?)\s*\|\s*$")


def wilson(agree: int, total: int, z: float = 1.96):
    if total == 0:
        return None
    p = agree / total
    denom = 1 + z * z / total
    centre = (p + z * z / (2 * total)) / denom
    half = z * math.sqrt(p * (1 - p) / total + z * z / (4 * total * total)) / denom
    return [round(centre - half, 4), round(centre + half, 4)]


def parse_notes(path: Path) -> list:
    rows = []
    for line in path.read_text(encoding="utf-8-sig").splitlines():
        m = ROW.match(line)
        if m:
            rows.append({"kind": m.group(1), "id": m.group(2), "verdict": m.group(3) or "", "note": m.group(4).replace("\\|", "|"),
                         "file": path.name})
    return rows


def import_notes(br_dir: Path) -> dict:
    notes_dir = br_dir / "verification-notes"
    rows = []
    for path in sorted(notes_dir.glob("*.md")) if notes_dir.is_dir() else []:
        rows.extend(parse_notes(path))
    latest = {}
    for r in rows:
        latest[(r["kind"], r["id"])] = r
    data = br_dir / "data"
    findings = {f["instance_id"]: f for f in read_jsonl(data / "findings.jsonl")}
    defects = {d["defect_id"] for d in read_json(data / "defects.json", [])}
    tc_with_findings = {f["tc_id"] for f in findings.values() if f.get("tc_id")}
    out = {"files": sorted({r["file"] for r in rows}), "verdicts": len(latest)}
    for kind in ("defect", "finding", "test_case"):
        vs = [r for (k, _), r in latest.items() if k == kind]
        agree = sum(1 for r in vs if r["verdict"] == "Agree")
        disagree = sum(1 for r in vs if r["verdict"] == "Disagree")
        out[kind] = {"agree": agree, "disagree": disagree, "unsure": sum(1 for r in vs if r["verdict"] == "Unsure"),
                     "agreement": round(agree / (agree + disagree), 4) if agree + disagree else None,
                     "wilson95": wilson(agree, agree + disagree)}
    out["unknown_ids"] = [f"{k}:{i}" for (k, i) in latest if (k == "finding" and i not in findings)
                          or (k == "defect" and i not in defects)]
    out["possible_misses"] = [{"tc_id": i, "note": r["note"]} for (k, i), r in latest.items()
                              if k == "test_case" and r["verdict"] == "Disagree" and i not in tc_with_findings]
    out["disagreements"] = [{"kind": k, "id": i, "note": r["note"]} for (k, i), r in latest.items() if r["verdict"] == "Disagree"]
    write_json(data / "manual_metrics.json", out)
    return out
