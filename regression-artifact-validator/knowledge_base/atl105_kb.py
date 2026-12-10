#!/usr/bin/env python3
"""ATL105 knowledge base - one command line for building, querying, validating runs and exporting training data.

Run from the regression-artifact-validator folder, for example:
  python knowledge_base/atl105_kb.py build                 (re)build the knowledge base from ATL105_Reference_Compendium.pdf
  python knowledge_base/atl105_kb.py rule SEG-RULE-012     verbatim rule text with its citation
  python knowledge_base/atl105_kb.py search "partial approval indicator"
  python knowledge_base/atl105_kb.py validate-run --run run_set_24_11_mastercard
See knowledge_base/README.md for every command.
"""

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from kb_store import MANUAL_SPEC, MSGSPECS, utf8_stdout  # noqa: E402


def main(argv=None):
    utf8_stdout()
    ap = argparse.ArgumentParser(prog="atl105_kb.py", description=__doc__.splitlines()[0])
    sub = ap.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("build", help="(re)build the knowledge base from the compendium PDF and verify it is complete")
    p.add_argument("--pdf", help="compendium PDF (default: ATL105_Reference_Compendium.pdf of this module)")
    sub.add_parser("verify", help="re-run the completeness checks on the existing knowledge base")
    sub.add_parser("stats", help="what the knowledge base contains")

    p = sub.add_parser("rule", help="verbatim text of one or more rules, e.g. SEG-RULE-012 VARINFO-RULE-044")
    p.add_argument("ids", nargs="+")
    p.add_argument("--json", action="store_true")

    p = sub.add_parser("rules", help="list rules by family / change status / segment / element / table / appendix / spec page")
    p.add_argument("--family")
    p.add_argument("--status", choices=["new", "updated", "retired", "unchanged"])
    p.add_argument("--segment")
    p.add_argument("--element")
    p.add_argument("--table", help="Appendix I/K table, e.g. I-049 or K-030")
    p.add_argument("--appendix")
    p.add_argument("--spec-ref", help="spec page reference as printed, e.g. p12-6 or pI-26")
    p.add_argument("--limit", type=int, default=60)
    p.add_argument("--json", action="store_true")

    p = sub.add_parser("search", help="full-text search over rules, sections and pages")
    p.add_argument("text")
    p.add_argument("--scope", choices=["all", "rules", "sections", "pages"], default="all")
    p.add_argument("--family")
    p.add_argument("--limit", type=int, default=10)
    p.add_argument("--json", action="store_true")

    p = sub.add_parser("page", help="text of compendium page N (or N..M)")
    p.add_argument("first", type=int)
    p.add_argument("last", type=int, nargs="?")
    p = sub.add_parser("segment", help="segment section, field table and rules, e.g. 100 or 153")
    p.add_argument("seg_no")
    p = sub.add_parser("element", help="element description and rules, e.g. 121")
    p.add_argument("no")
    p = sub.add_parser("table", help="Appendix I/K table layout and rules, e.g. I-049, K-030 or 049")
    p.add_argument("key")
    p = sub.add_parser("code", help="code lists: C, E-2a, E-2b, E-2c, G, H, J-PAN, J-PIN, Q-TT, F")
    p.add_argument("code_set", nargs="?")
    p.add_argument("code", nargs="?")
    p = sub.add_parser("changes", help="what changed in v2026-5 (change notes and new / updated / retired rules)")
    p.add_argument("--family")
    p = sub.add_parser("flags", help="spec ambiguity flags ([extraction unclear], [SPEC NOTE], [sic], ...)")
    p.add_argument("--page", type=int)
    sub.add_parser("defects", help="defect taxonomy of the validator with the compendium rules behind each defect")
    sub.add_parser("guardrails", help="the validation guardrails (from the fixed prompt)")

    p = sub.add_parser("validate-run", help="validate a run folder, write the defect sheet(s) and record everything")
    p.add_argument("--run", required=True, help="run (set) folder with test_cases/test_cases.jsonl and test_data/")
    p.add_argument("--out", help="output folder (default: <run>_kb_output next to the run)")
    p.add_argument("--label", help="short run label used in the sheet, e.g. 24-11")
    p.add_argument("--parts", help="comma-separated parts to validate: main,data_element_validation,"
                                   "terminal_and_host_operations (default: every part present)")
    p.add_argument("--compare-to", help="run key to compare with (default: the latest recorded run of another folder)")
    p.add_argument("--tcs", help="comma-separated test case ids that must be shown in the main sheet")
    p.add_argument("--guides", help="comma-separated test case ids for the step-by-step manual guides")
    p.add_argument("--sheet", help="file name of the main defect sheet")
    p.add_argument("--title", help="title of the main defect sheet")
    p.add_argument("--overwrite", action="store_true", help="allow writing into an output folder that has a sheet already")
    p.add_argument("--no-record", action="store_true", help="do not record the run in the knowledge base (dry run)")
    p.add_argument("--record-only", action="store_true", help="validate and record the run without writing any sheet "
                                                               "(to add an earlier run to the history)")

    p = sub.add_parser("add-finding", help="record an AI / SME review finding (citations are checked; invented ones are refused)")
    p.add_argument("--run-key", required=True)
    p.add_argument("--tc", help="test case id (omit for a run-level finding)")
    p.add_argument("--step", type=int)
    p.add_argument("--defect", required=True, help="validator defect id (e.g. D-16), NEW for a defect kind not in the "
                                                     "taxonomy, NONE for a rule check without a defect")
    p.add_argument("--verdict", required=True,
                   choices=["CONFIRMED", "REJECTED", "NEW_DEFECT", "COMPLIANT", "NEEDS_SME", "RESOLVED_BY_V2026_5",
                            "NOT_IN_COMPENDIUM"])
    p.add_argument("--rules", default="", help="comma-separated compendium rule ids that ground the finding")
    p.add_argument("--quote", default="", help="words copied from one of the cited rules (or from the --quote-page)")
    p.add_argument("--quote-page", type=int, help="compendium page the --quote is copied from, for section text that is not "
                                                  "a rule (e.g. a table layout)")
    p.add_argument("--spec-page", type=int, help=f"page of the ATL105 {MANUAL_SPEC} PDF the --quote is copied from, for a "
                                                 "point the compendium does not cover (e.g. Chapter 10); see 'spec-find'")
    p.add_argument("--supersedes", help="id of an earlier result of this run set that this one corrects (first 8+ "
                                        "characters, see 'history --run-key'); the earlier one is kept but no longer shown")
    p.add_argument("--rule", help="validator rule of the one finding the result is about (e.g. X_PIN_BLOCK_FORMAT), when the "
                                  "test case has several findings of the defect id; only that finding gets the label")
    p.add_argument("--also-tcs", help="comma-separated other test cases you checked that have the same finding for the same "
                                      "reason: each gets its own result (same verdict, rules and quote; checked the same way)")
    p.add_argument("--field", default="")
    p.add_argument("--observed", default="")
    p.add_argument("--expected", default="")
    p.add_argument("--rationale", required=True)
    p.add_argument("--confidence", choices=["high", "medium", "low"], required=True)
    p.add_argument("--reviewer", default="copilot")

    p = sub.add_parser("add-decision", help="record a BA / SME / AI decision that future validations must respect")
    p.add_argument("--scope", required=True, choices=["ba_logged", "ba_dev_filter", "sme_answer", "not_a_defect", "guidance"])
    p.add_argument("--defect", help="defect id the decision is about")
    p.add_argument("--pattern", help="label / value text the decision applies to")
    p.add_argument("--decision", required=True)
    p.add_argument("--rationale", required=True)
    p.add_argument("--rules", default="", help="comma-separated compendium rule ids behind the decision")
    p.add_argument("--by", required=True, help="who decided (BA name, SME, copilot)")
    p.add_argument("--run-key")

    p = sub.add_parser("finalize", help="put the recorded AI review into the sheet(s), check citations, export training data")
    p.add_argument("--run-key", required=True)

    p = sub.add_parser("easy-sheet", help="(re)write the easy-read sheet(s) of a validated run: one example test case per "
                                          "problem with test data, where, actual, expected and the ATL105 "
                                          f"{MANUAL_SPEC} PDF page")
    p.add_argument("--run-key", required=True, help="run key of any part of the run set (or latest)")

    p = sub.add_parser("spec-find", help=f"on which page of the ATL105 {MANUAL_SPEC} PDF a text, element, segment or table is")
    p.add_argument("text", nargs="?", help="words to find, e.g. \"Storage format\"")
    p.add_argument("--element", help="element number, e.g. 12")
    p.add_argument("--segment", help="segment number, e.g. 100")
    p.add_argument("--table", help="Appendix I table, e.g. 005")
    p.add_argument("--release", default=MANUAL_SPEC, choices=sorted(MSGSPECS))

    p = sub.add_parser("check-citations", help="fail if a document cites a rule id, quote or compendium page that does not exist")
    p.add_argument("files", nargs="+")

    p = sub.add_parser("history", help="recorded validation runs and their defect counts")
    p.add_argument("--run-key")
    p.add_argument("--defect")

    p = sub.add_parser("export-training", help="write JSONL training data from the knowledge base and every recorded run")
    p.add_argument("--out", help="folder (default: knowledge_base/training)")

    sub.add_parser("rebuild-history", help="reload recorded runs, reviews and decisions from the history/ ledger")

    a = ap.parse_args(argv)
    if a.cmd == "build":
        import kb_build
        from pathlib import Path as P
        report = kb_build.build(pdf=P(a.pdf) if a.pdf else kb_build.PDF_PATH)
        import kb_runs
        kb_runs.import_ledger(quiet=True)
        return 0 if not report["errors"] else 1
    if a.cmd == "verify":
        import kb_build
        from kb_store import connect
        with connect() as con:
            report = kb_build.verify(con)
        kb_build.print_report(report)
        return 0 if not report["errors"] else 1
    import kb_query as q
    if a.cmd == "stats":
        return q.cmd_stats()
    if a.cmd == "rule":
        return q.cmd_rule(a.ids, a.json)
    if a.cmd == "rules":
        return q.cmd_rules(a.family, a.status, a.segment, a.element, a.table, a.appendix, a.spec_ref, a.limit, a.json)
    if a.cmd == "search":
        return q.cmd_search(a.text, a.scope, a.limit, a.family, a.json)
    if a.cmd == "page":
        return q.cmd_page(a.first, a.last)
    if a.cmd == "segment":
        return q.cmd_segment(a.seg_no)
    if a.cmd == "element":
        return q.cmd_element(a.no)
    if a.cmd == "table":
        return q.cmd_table(a.key)
    if a.cmd == "code":
        return q.cmd_code(a.code_set, a.code)
    if a.cmd == "changes":
        return q.cmd_changes(a.family)
    if a.cmd == "flags":
        return q.cmd_flags(a.page)
    if a.cmd == "defects":
        return q.cmd_defects()
    if a.cmd == "guardrails":
        return q.cmd_guardrails()
    import kb_runs
    import kb_review
    if a.cmd == "validate-run":
        return kb_runs.validate_run_cmd(a)
    if a.cmd == "history":
        return kb_runs.history_cmd(a.run_key, a.defect)
    if a.cmd == "rebuild-history":
        return kb_runs.import_ledger()
    if a.cmd == "add-finding":
        return kb_review.add_finding_cmd(a)
    if a.cmd == "add-decision":
        return kb_review.add_decision_cmd(a)
    if a.cmd == "finalize":
        return kb_review.finalize_cmd(a.run_key)
    if a.cmd in ("easy-sheet", "spec-find"):
        import kb_easy
        if a.cmd == "easy-sheet":
            return kb_easy.easy_sheet_cmd(a.run_key)
        if not (a.text or a.element or a.segment or a.table):
            ap.error("spec-find needs a text, --element, --segment or --table")
        return kb_easy.spec_find_cmd(a.text, a.release, a.element, a.segment, a.table)
    if a.cmd == "check-citations":
        return kb_review.check_citations_cmd(a.files)
    if a.cmd == "export-training":
        return kb_review.export_training_cmd(a.out)
    return 2


if __name__ == "__main__":
    sys.exit(main())
