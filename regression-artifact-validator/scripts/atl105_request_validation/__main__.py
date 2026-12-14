"""Command line: python -m atl105_request_validation <command> [--br <folder> | --all]

  all            run + review + report + crosscheck for the BR(s), then the run-level outputs (total_Consildated_BR_Defect,
                 complete_Defect_Report, Pending_Review.md, RULEBOOK-REVIEW.md, Run_Summary.md)
  run            L0 + L1 + L3 classes on 100% of the BR(s); writes <output>/<br>/data
  refresh        review + report + crosscheck + run-level outputs (after review_decisions.json changed; no L1 re-run)
  verify-quotes  verify every rule-book quote on its 2026-5 page
  selftest       unit tests + seeded mutants
  import-notes   import a tester's verification notes (optional)
  compile        complete_Defect_Report.md / .html from the per-BR sheets of an output folder (nothing else is touched)
  total          total_Consildated_BR_Defect.md / .html of an output folder, rebuilt from its per-BR results
  seal           mark a finished run folder as delivered (SEALED.json; only with every standard report present, 0 pending
                 patterns and every cross-check PASS). No command writes into a sealed folder; the default output folder
                 then becomes <delivery>_<date>_run2

Output: regression-artifact-validator/test-output/<delivery>_<YYYY-MM-DD>/ (per BR: Defect_Report.md / .html and data/).
"""

import argparse
import json
import multiprocessing
import sys
import time
import unittest
from pathlib import Path

from . import rulebook
from .paths import DEFAULT_DELIVERY, PACKAGE_DIR, SEAL_FILE, guard_br, is_sealed, list_brs, output_root

WRITING_COMMANDS = ("all", "run", "refresh", "compile", "total", "import-notes", "selftest")
# The standard run-level reports of every run folder (besides the BR folders); `seal` requires all of them.
RUN_LEVEL_FILES = ("total_Consildated_BR_Defect.md", "total_Consildated_BR_Defect.html", "complete_Defect_Report.md",
                   "complete_Defect_Report.html", "RULEBOOK-REVIEW.md", "RULEBOOK-REVIEW.html", "Pending_Review.md",
                   "pending_clusters.json", "Run_Summary.md", "run_summary.json")


def seal(root: Path) -> int:
    """Write SEALED.json into a finished run folder: BR folders and every standard report present, 0 pending patterns,
    every cross-check PASS."""
    import datetime
    from .jsonio import sha256_file
    from .pipeline import read_json
    if is_sealed(root):
        print(f"already sealed: {root / SEAL_FILE}")
        return 0
    brs = sorted(p for p in root.iterdir() if (p / "data" / "run_record.json").is_file()) if root.is_dir() else []
    missing = [n for n in RUN_LEVEL_FILES if not (root / n).is_file()]
    if not brs or missing:
        print(f"not sealed: {root} is not a finished run folder (BR results: {len(brs)}; missing reports: {missing})")
        return 1
    pending = read_json(root / "pending_clusters.json", [])
    not_pass = [p.name for p in brs if read_json(p / "data" / "crosscheck.json", {}).get("status") != "PASS"]
    if pending or not_pass:
        print(f"not sealed: {len(pending)} pending failure pattern(s); cross-check not PASS for {len(not_pass)} BR(s) {not_pass[:10]}")
        return 1
    record = {
        "sealed_at": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "output_root": root.name, "brs": len(brs), "pending_patterns": 0, "crosscheck": f"PASS {len(brs)}/{len(brs)}",
        "rulebook_sha256": sorted({(read_json(p / "data" / "run_record.json", {}).get("rulebook") or {}).get("sha256") or "?"
                                   for p in brs}),
        "run_level_files_sha256": {p.name: sha256_file(p) for p in sorted(root.iterdir()) if p.is_file()},
        "note": "Delivered run: the validator does not write into this folder. Validate again into a new --output-root; "
                "delete this file only to reopen the folder on purpose.",
    }
    (root / SEAL_FILE).write_text(json.dumps(record, indent=1), encoding="utf-8")
    print(json.dumps({k: v for k, v in record.items() if k != "run_level_files_sha256"}, indent=1))
    return 0


def _render_br(br_dir: Path, delivery: Path):
    from .reportdata import ReportData
    from .sheet import HT, MD, render_br
    rd = ReportData(br_dir, delivery)
    (br_dir / "Defect_Report.md").write_text(render_br(rd, MD), encoding="utf-8")
    (br_dir / "Defect_Report.html").write_text(render_br(rd, HT), encoding="utf-8")
    return rd


def process_br(args):
    """Worker: one BR end to end (run is optional). Returns a summary row."""
    br, delivery, root, do_run = args
    started = time.time()
    from .crosscheck import crosscheck
    from .pipeline import read_json, run_br
    from .review import apply_reviews
    br_dir = Path(root) / br
    if do_run:
        run_br(br, delivery, root)
    review = apply_reviews(br_dir, Path(delivery) / br)
    rd = _render_br(br_dir, Path(delivery))
    cc = crosscheck(br_dir, Path(delivery) / br)
    rec = read_json(br_dir / "data" / "run_record.json", {})
    return {"br": br, "program": ",".join((rec.get("delivery") or {}).get("selection", {}).get("program") or []),
            "tcs": rd.counts.get("test_cases", 0), "tds": rd.counts.get("test_data_files", 0),
            "rules_run": rec.get("rulebook", {}).get("rules_run", 0), "defects": len(rd.defects),
            "defect_ids": [d["defect_id"] for d in rd.defects],
            "tcs_with_defects": len({t for d in rd.defects for t in d["tcs"]}), "pending": review.get("pending", 0),
            "rejected": len(review.get("l2_rejected", [])), "crosscheck": cc["status"], "seconds": round(time.time() - started, 1)}


def run_level(root: Path, delivery: Path, brs: list, rows: list):
    from .complete import write_complete
    from .mdlite import to_html
    from .reportdata import ReportData
    from .runlevel import render_rulebook_review, write_pending, write_summary
    from .total import write_total
    rds = [ReportData(root / br, delivery) for br in brs if (root / br / "data" / "run_record.json").is_file()]
    write_total(root, delivery, rds)
    rules = rulebook.load_rules()
    review = render_rulebook_review(rules, rulebook.verify_quotes(rules))
    (root / "RULEBOOK-REVIEW.md").write_text(review, encoding="utf-8")
    (root / "RULEBOOK-REVIEW.html").write_text(to_html(review, "Rule book review"), encoding="utf-8")
    pending = write_pending(root, Path(delivery), [rd.br for rd in rds])
    write_complete(root)
    old = {}
    if (root / "run_summary.json").is_file():
        old = {r["br"]: r for r in json.loads((root / "run_summary.json").read_text(encoding="utf-8"))}
    old.update({r["br"]: r for r in rows})
    write_summary(root, list(old.values()))
    return pending


def main(argv=None) -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(prog="atl105_request_validation", description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("command", choices=["all", "run", "refresh", "verify-quotes", "selftest", "import-notes", "compile", "total",
                                        "seal"])
    ap.add_argument("--br", help="one BR folder (default mastercard_credit)")
    ap.add_argument("--all", action="store_true", help="every BR folder of the delivery")
    ap.add_argument("--delivery", default=str(DEFAULT_DELIVERY))
    ap.add_argument("--output-root", help="default: test-output/<delivery>_<today>")
    ap.add_argument("--workers", type=int, default=max(1, min(4, multiprocessing.cpu_count())))
    args = ap.parse_args(argv)
    # Absolute paths: the report links (file:/// URIs and relative links) need them, e.g. for --delivery 17Brs_14_Dec.
    delivery = Path(args.delivery).absolute()
    root = Path(args.output_root).absolute() if args.output_root else output_root(delivery)
    if args.command == "seal":
        return seal(root)
    if args.command in WRITING_COMMANDS and is_sealed(root):
        ap.error(f"{root} is sealed ({SEAL_FILE}: a delivered run). Validate into a new folder with --output-root, "
                 f"or delete {SEAL_FILE} to reopen it on purpose.")
    if args.command in ("refresh", "compile", "total", "import-notes") and not root.is_dir():
        ap.error(f"no output folder {root}; pass the folder of the run with --output-root")

    if args.command == "verify-quotes":
        rules = rulebook.load_rules()
        ver = rulebook.verify_quotes(rules)
        bad = [(rid, r["quote"][:70], r["pdf_page"]) for rid, rs in ver.items() for r in rs if not r["found"]]
        problems = [p for r in rules for p in rulebook.validate_rule(r)]
        print(f"{len(rules)} rules, {sum(len(v) for v in ver.values())} quotes, {len(bad)} not verified, {len(problems)} structural problems")
        for b in bad + problems:
            print("  -", b)
        return 1 if bad or problems else 0
    if args.command == "selftest":
        suite = unittest.defaultTestLoader.discover(str(PACKAGE_DIR / "tests"), top_level_dir=str(PACKAGE_DIR.parent))
        result = unittest.TextTestRunner(verbosity=1).run(suite)
        from .selftest import run_mutants
        mutants = run_mutants(delivery / guard_br(args.br or "mastercard_credit", delivery), root)
        print(json.dumps(mutants["summary"], indent=1))
        return 0 if result.wasSuccessful() and mutants["summary"]["all_families_at_target"] else 1
    if args.command == "import-notes":
        from .manual import import_notes
        print(json.dumps(import_notes(root / guard_br(args.br or "mastercard_credit", delivery)), indent=1))
        return 0
    if args.command == "compile":
        from .complete import write_complete
        print(json.dumps(write_complete(root), indent=1))
        return 0
    if args.command == "total":
        from .total import write_total
        print(json.dumps(write_total(root, delivery), indent=1))
        return 0

    brs = list_brs(delivery) if args.all else [guard_br(args.br or "mastercard_credit", delivery)]
    # A delivery folder without requirements_scenarios/business_requirements.json (for example one still being copied) is
    # not a BR folder and is not validated; say so instead of skipping it silently.
    skipped = sorted(p.name for p in delivery.iterdir() if p.is_dir() and p.name not in brs) if args.all and \
        args.command in ("all", "run") else []
    if skipped:
        print(f"WARNING: {len(skipped)} folder(s) of the delivery have no requirements_scenarios/business_requirements.json "
              f"and are NOT validated: {', '.join(skipped)}", flush=True)
    root.mkdir(parents=True, exist_ok=True)
    if args.command == "run":
        from .pipeline import run_br
        for br in brs:
            run_br(br, delivery, root)
            print("ran", br, flush=True)
        return 0
    if args.command == "refresh":
        brs = [br for br in brs if (root / br / "data" / "run_record.json").is_file()] if args.all else brs
    jobs = [(br, str(delivery), str(root), args.command == "all") for br in brs]
    rows = []
    started = time.time()

    def show(row):
        rows.append(row)
        print(f"[{len(rows)}/{len(jobs)}] {row['br']}: {row['defects']} defects, {row['pending']} pending, "
              f"cross-check {row['crosscheck']} ({row['seconds']}s)", flush=True)

    if len(jobs) > 1 and args.workers > 1:
        with multiprocessing.Pool(args.workers) as pool:
            for row in pool.imap_unordered(process_br, jobs):
                show(row)
    else:
        for job in jobs:
            show(process_br(job))
    done = sorted(p.name for p in root.iterdir() if (p / "data" / "run_record.json").is_file())
    pending = run_level(root, delivery, done, rows)
    print(f"done in {time.time() - started:.0f}s; BRs in output: {len(done)}; pending patterns: {pending}; "
          + (f"NOT validated (no BR file): {len(skipped)}; " if skipped else "") + f"output: {root}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
