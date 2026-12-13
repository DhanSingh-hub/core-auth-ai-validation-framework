"""Pipeline orchestration for one BR: L0 + L1 + L3 classes -> data files, snapshots, ledger, run record."""

import collections
import csv
import datetime
import hashlib
import json
import platform
import shutil
from pathlib import Path

from . import ENGINE_NAME, ENGINE_VERSION, SPEC_VERSION, rulebook, spec_text
from .classes import ClassBuilder
from .defects import build_clusters, build_defects, diff_runs
from .engine import run_l1
from .model import Delivery
from .paths import DEFAULT_DELIVERY, DEFAULT_OUTPUT_ROOT, SPEC_PDF, SPEC_PDF_SHA256, guard_br


def utc_now():
    return datetime.datetime.now(datetime.timezone.utc)


def br_out(br: str, output_root=None) -> Path:
    return Path(output_root or DEFAULT_OUTPUT_ROOT) / br


def write_json(path: Path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False, indent=1, sort_keys=False) + "\n", encoding="utf-8")


def write_jsonl(path: Path, rows):
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8") as out:
        for row in rows:
            out.write(json.dumps(row, ensure_ascii=False, sort_keys=True) + "\n")


def read_json(path: Path, default=None):
    return json.loads(path.read_text(encoding="utf-8")) if path.is_file() else default


def read_jsonl(path: Path):
    if not path.is_file():
        return []
    with open(path, encoding="utf-8") as stream:
        return [json.loads(line) for line in stream if line.strip()]


def family_key(summary: dict) -> str:
    chain = [(s.get("role"), s.get("code"), s.get("td_message"), tuple(s.get("segments") or [])) for s in summary["steps"]]
    key = json.dumps([(summary.get("dimensions") or {}).get("entry_mode"), chain], sort_keys=True)
    return "F-" + hashlib.sha1(key.encode("utf-8")).hexdigest()[:8]


def run_br(br: str, delivery_root=None, output_root=None, families=None) -> Path:
    delivery_root = Path(delivery_root or DEFAULT_DELIVERY)
    guard_br(br, delivery_root)
    out = br_out(br, output_root)
    data = out / "data"
    started = utc_now()
    run_id = "R" + started.strftime("%Y%m%dT%H%M%SZ")

    delivery = Delivery(delivery_root / br)
    all_rules = rulebook.load_rules()
    verification = rulebook.verify_quotes(all_rules)
    runnable, blocked = rulebook.runnable(all_rules, verification)
    if families:
        fams = {f.upper() for f in families}
        runnable = [r for r in runnable if r["family"] in fams]
    builder = ClassBuilder(br)
    result = run_l1(delivery, runnable, tc_hooks=[builder.hook])

    summaries = {s["tc_id"]: s for s in result.summaries}
    findings = [f.to_dict() for f in result.findings]
    suppressed = [f.to_dict() for f in result.suppressed]
    clusters = build_clusters(findings, summaries)

    proofs = builder.prove()
    picks = builder.pick_reviewed()
    classes = {}
    for cid, entry in builder.classes.items():
        fam = family_key(summaries[entry["members"][0]])
        classes[cid] = {"class_id": cid, "br": br, "family_id": fam, "members": entry["members"],
                        "representative": picks[cid]["representative"], "second_member": picks[cid]["second_member"],
                        "proof": proofs[cid], "signature": entry["signature"],
                        "l3_verdict": None, "l3_reviewer": None, "l3_candidates": []}
    for tc_id, s in summaries.items():
        s["class_id"] = builder.member_class.get(tc_id)
        s["family_id"] = classes[s["class_id"]]["family_id"] if s.get("class_id") else None

    # Coverage ledger: every TC, TD file, scenario and the BR.
    per_tc = collections.Counter(f["tc_id"] for f in findings if f.get("tc_id"))
    per_tc_sup = collections.Counter(f["tc_id"] for f in suppressed if f.get("tc_id"))
    per_file = collections.Counter(f["file"] for f in findings if f.get("file") and f.get("entity_kind") == "td")
    per_entity = collections.Counter(f["entity"] for f in findings if f.get("entity"))
    errors_by_entity = collections.defaultdict(list)
    for e in result.errors:
        errors_by_entity[str(e.get("entity"))].append(f"{e['rule_id']}: {e['error']}")
    ledger = []
    for tc_id, row in result.ledger_tc.items():
        s = summaries.get(tc_id, {})
        ledger.append({"kind": "tc", "id": tc_id, "tc_id": tc_id, "step": "", "l0_parsed": row["l0_parsed"],
                       "l0_error": s.get("parse_error") or "", "l1_rules_evaluated": row["l1_rules_evaluated"],
                       "l1_findings": per_tc[tc_id], "l1_suppressed": per_tc_sup[tc_id],
                       "l3_class_id": s.get("class_id") or "", "l3_family_id": s.get("family_id") or "",
                       "exceptions": "; ".join(errors_by_entity.get(tc_id, []))})
    for rel in delivery.td_rel:
        row = result.ledger_td.get(rel)
        if row is None:
            ledger.append({"kind": "td", "id": rel, "tc_id": "", "step": "", "l0_parsed": False,
                           "l0_error": "not referenced by any test case", "l1_rules_evaluated": 0, "l1_findings": 0,
                           "l1_suppressed": 0, "l3_class_id": "", "l3_family_id": "", "exceptions": "unreferenced"})
            continue
        s = summaries.get(row["tc_id"], {})
        ledger.append({"kind": "td", "id": rel, "tc_id": row["tc_id"], "step": row["step"], "l0_parsed": row["l0_parsed"],
                       "l0_error": row["l0_error"] or "", "l1_rules_evaluated": row["l1_rules_evaluated"],
                       "l1_findings": per_file[rel], "l1_suppressed": 0, "l3_class_id": s.get("class_id") or "",
                       "l3_family_id": s.get("family_id") or "",
                       "exceptions": "; ".join(errors_by_entity.get(f"{row['tc_id']}#{row['step']}", []))})
    for (kind, eid), row in result.ledger_other.items():
        ledger.append({"kind": kind, "id": eid, "tc_id": "", "step": "", "l0_parsed": True, "l0_error": "",
                       "l1_rules_evaluated": row["l1_rules_evaluated"], "l1_findings": per_entity[eid],
                       "l1_suppressed": 0, "l3_class_id": "", "l3_family_id": "",
                       "exceptions": "; ".join(errors_by_entity.get(str(eid), []))})

    rules_by_id = {r["rule_id"]: r for r in all_rules}
    previous_dir = _latest_snapshot(out, delivery_root)
    previous = read_jsonl(previous_dir / "findings.jsonl") if previous_dir else []
    diff = diff_runs(findings, previous) if previous_dir else None
    defects = build_defects(findings, rules_by_id, clusters)

    counts = _counts(delivery, result, summaries, findings, suppressed, clusters, classes, ledger)
    record = {
        "run_id": run_id, "br": br, "engine": ENGINE_NAME, "engine_version": ENGINE_VERSION,
        "started_at": started.isoformat(), "finished_at": utc_now().isoformat(), "l1_seconds": round(result.seconds, 1),
        "python": platform.python_version(),
        "spec": {"version": SPEC_VERSION, "pdf": SPEC_PDF.name, "pdf_sha256_pinned": SPEC_PDF_SHA256,
                 "pdf_sha256_actual": spec_text.pdf_sha256(), "text_sha256": spec_text.load().text_sha256,
                 "pages": spec_text.load().page_count},
        "rulebook": {"sha256": rulebook.rulebook_sha(), "files": [p.name for p in rulebook.rule_files()],
                     "rules_total": len(all_rules), "rules_run": len(runnable),
                     "rules_by_status": dict(collections.Counter(r.get("status") for r in all_rules)),
                     "blocked": [{"rule_id": r.get("rule_id"), "problems": p} for r, p in blocked],
                     "approval": "PENDING - rules are proposed and await user approval"},
        "delivery": {"root": str(delivery.root), "build_id": (delivery.br_doc or {}).get("meta", {}).get("build_id"),
                     "selection": delivery.br.get("selection") or (delivery.br_doc or {}).get("meta", {}).get("selection") or {},
                     "inventory": delivery.inventory, "td_files": len(delivery.td_rel), "load_errors": delivery.errors},
        "counts": counts, "engine_errors": len(result.errors),
        "previous_run": previous_dir.name if previous_dir else None,
        "stages": {"L0": "executed", "L1": "executed", "L2": "review decisions applied from rulebook/review_decisions.json",
                   "L3": "classes built (identity proof); AI class review not executed", "L4": "not executed",
                   "L5": "automated cross-check (data/crosscheck.json)"},
    }
    write_jsonl(data / "findings.jsonl", findings)
    write_jsonl(data / "suppressed.jsonl", suppressed)
    write_json(data / "clusters.json", clusters)
    write_json(data / "classes.json", classes)
    write_jsonl(data / "tc_summaries.jsonl", summaries.values())
    write_json(data / "defects.json", defects)
    write_json(data / "diff.json", diff)
    write_json(data / "engine_errors.json", result.errors)
    write_json(data / "rule_verification.json", verification)
    write_json(data / "rule_stats.json", {k: dict(v) for k, v in result.rule_stats.items()})
    write_json(data / "run_record.json", record)
    with open(data / "coverage_ledger.csv", "w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(ledger[0].keys()))
        writer.writeheader()
        writer.writerows(ledger)
    snapshot = out / "runs" / run_id
    snapshot.mkdir(parents=True, exist_ok=True)
    shutil.copy2(data / "findings.jsonl", snapshot / "findings.jsonl")
    return data


def _latest_snapshot(out: Path, delivery_root: Path):
    """Most recent earlier snapshot of this BR: in this output folder, else in an earlier dated folder of the delivery."""
    runs = sorted((out / "runs").glob("R*")) if (out / "runs").is_dir() else []
    if runs:
        return runs[-1]
    parent = out.parent.parent
    earlier = sorted(p for p in parent.glob(f"{Path(delivery_root).parent.name}_*") if p.is_dir() and p != out.parent)
    for folder in reversed(earlier):
        snaps = sorted((folder / out.name / "runs").glob("R*")) if (folder / out.name / "runs").is_dir() else []
        if snaps:
            return snaps[-1]
    return None


def _counts(delivery, result, summaries, findings, suppressed, clusters, classes, ledger):
    tcs = list(summaries.values())
    td_rows = [r for r in ledger if r["kind"] == "td"]
    return {
        "br": 1, "scenarios": len(delivery.scenarios), "test_cases": len(tcs),
        "test_cases_positive": sum(1 for s in tcs if str(s.get("polarity")).lower() == "positive"),
        "test_cases_negative": sum(1 for s in tcs if str(s.get("polarity")).lower() == "negative"),
        "test_cases_multi_step": sum(1 for s in tcs if len(s["steps"]) > 1),
        "test_data_files": len(delivery.td_rel),
        "l0_td_parsed": sum(1 for r in td_rows if r["l0_parsed"]),
        "l0_tc_parsed": sum(1 for s in tcs if not s.get("parse_error")),
        "l1_td_evaluated": sum(1 for r in td_rows if r["l1_rules_evaluated"] > 0),
        "l1_tc_evaluated": sum(1 for r in ledger if r["kind"] == "tc" and r["l1_rules_evaluated"] > 0),
        "l1_findings": len(findings), "l1_suppressed": len(suppressed),
        "l1_suppressed_by_reason": dict(collections.Counter((f.get("suppressed") or "").split(":")[0] for f in suppressed)),
        "clusters": len(clusters), "classes": len(classes),
        "families": len({c["family_id"] for c in classes.values()}),
        "classes_proven": sum(1 for c in classes.values() if c["proof"]["proven"]),
        "tcs_without_td": sum(1 for s in tcs if not s.get("td_files")),
        "tcs_with_findings": len({f["tc_id"] for f in findings if f.get("tc_id")}),
        "td_with_findings": len({f["file"] for f in findings if f.get("file") and f.get("entity_kind") == "td"}),
    }
