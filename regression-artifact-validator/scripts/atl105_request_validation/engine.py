"""L0 intake + L1 deterministic rule engine for one BR, plus a developer harness.

Harness (used while authoring a rule family):
    python -m atl105_request_validation.engine --br mastercard_credit --family MSG --examples 3
"""

import argparse
import collections
import json
import sys
import time
import traceback

from . import checks as checks_pkg
from . import rulebook, spec_text
from .model import Delivery
from .paths import DEFAULT_DELIVERY, guard_br
from .registry import REGISTRY, Ctx


def br_applicable(rule: dict, delivery: Delivery) -> bool:
    a = rule.get("applies_to") or {}
    sel = delivery.br.get("selection") or {}
    for key, sel_key in (("programs", "program"), ("networks", "network")):
        wanted = a.get(key)
        if wanted and "*" not in wanted:
            have = {str(x).upper() for x in sel.get(sel_key) or []}
            if not have & {str(x).upper() for x in wanted}:
                return False
    return True


def step_applicable(rule: dict, step) -> bool:
    a = rule.get("applies_to") or {}
    td = step.td
    mts = a.get("message_types")
    if mts and "*" not in mts and td.message_name not in mts:
        return False
    roles = a.get("step_roles")
    if roles and "*" not in roles and step.role not in roles:
        return False
    segs = a.get("segments_present")
    if segs and "*" not in segs and not set(map(str, segs)) & set(td.segment_types()):
        return False
    return True


def suppression(finding, rule, tc, step):
    """Central guard G4: never report a declared negative target; respect the rule's value kinds. A DEV readiness status
    (pending_sme, needs_client_input, blocked_*) never exempts a test case or value. An awaiting-input placeholder is
    reported when the rule derives the required value from the message itself (finding.corrected, e.g. a length); only a
    placeholder whose value can come from the client alone is recorded as awaiting input."""
    if str(finding.actual).startswith("<AWAITING:") and finding.corrected is None:
        return "awaiting_input"
    if tc is not None and tc.is_negative:
        if step is not None and finding.segment:
            if finding.segment in step.negative_target_segments():
                return "negative_target_segment"
            targets = step.negative_target_elements()
            for name in (finding.sub_field, finding.element):
                if name and (finding.segment, name) in targets:
                    return "negative_target_element"
        exempt = rule.get("negative_classes_exempt") or []
        if tc.negative_class and (tc.negative_class in exempt or "*" in exempt):
            return f"negative_class_exempt:{tc.negative_class}"
    kinds = (rule.get("applies_to") or {}).get("value_kinds")
    if kinds and "*" not in kinds and finding.value_kind and finding.value_kind not in kinds:
        return f"value_kind:{finding.value_kind}"
    return None


def tc_summary(tc) -> dict:
    steps = []
    for st in tc.steps:
        td = st.td
        steps.append({
            "step": st.index, "role": st.role, "code": st.txn_code, "entry_code": st.entry_code,
            "leg_message": st.leg_message, "td_file": td.rel if td else None,
            "td_message": td.message_name if td and not td.error else None,
            "segments": td.segment_types() if td and not td.error else [],
            "td_error": td.error if td else "no test data file",
            "negative_targets": sorted("/".join(t) for t in st.negative_target_elements()),
            "negative_target_segments": sorted(st.negative_target_segments()),
        })
    raw = tc.raw
    return {
        "tc_id": tc.id, "display_id": tc.display_id, "name": tc.name, "polarity": tc.polarity,
        "test_type": tc.test_type, "negative_class": tc.negative_class, "scenario_id": tc.scenario_id,
        "status": raw.get("status"), "status_reasons": sorted({str(r).split(":")[0] for r in raw.get("status_reasons") or []}),
        "line_no": tc.line_no, "dimensions": tc.dimensions,
        "transaction_type": raw.get("transaction_type"), "message_chain": raw.get("message_chain"),
        "td_files": tc.td_refs, "steps": steps, "parse_error": raw.get("_parse_error"),
        "violated_element_name": raw.get("violated_element_name"),
        "violated_rule_ids": raw.get("violated_rule_ids"),
    }


class RunResult:
    def __init__(self):
        self.findings = []
        self.suppressed = []
        self.errors = []
        self.summaries = []
        self.ledger_tc = {}
        self.ledger_td = {}
        self.ledger_other = {}
        self.rule_stats = collections.defaultdict(lambda: collections.Counter())
        self.seconds = 0.0


def _emit(result, rule, produced, tc, step, entity_key):
    for finding in produced or ():
        finding.finalize()
        reason = suppression(finding, rule, tc, step)
        stats = result.rule_stats[rule["rule_id"]]
        if reason:
            finding.suppressed = reason
            result.suppressed.append(finding)
            stats["suppressed"] += 1
            stats[f"suppressed:{reason.split(':')[0]}"] += 1
        else:
            result.findings.append(finding)
            stats["findings"] += 1


def run_l1(delivery: Delivery, rules: list, tc_hooks=(), progress=None) -> RunResult:
    checks_pkg.load_all()
    spec = spec_text.load()
    result = RunResult()
    started = time.time()
    active = [r for r in rules if br_applicable(r, delivery)]
    missing = [r["rule_id"] for r in active if r["rule_id"] not in REGISTRY]
    for rid in missing:
        result.errors.append({"rule_id": rid, "error": "no check function registered"})
    active = [r for r in active if r["rule_id"] in REGISTRY]
    by_scope = collections.defaultdict(list)
    for r in active:
        by_scope[r["scope"]].append(r)

    def call(rule, ctx, tc, step, entity_key):
        stats = result.rule_stats[rule["rule_id"]]
        stats["evaluated"] += 1
        try:
            _emit(result, rule, list(REGISTRY[rule["rule_id"]](ctx) or ()), tc, step, entity_key)
        except Exception as exc:  # recorded as a named coverage exception, never swallowed
            stats["errors"] += 1
            result.errors.append({"rule_id": rule["rule_id"], "entity": entity_key,
                                  "error": f"{type(exc).__name__}: {exc}",
                                  "trace": traceback.format_exc(limit=4)})

    for n, tc in enumerate(delivery.iter_test_cases(), 1):
        if progress and n % 100 == 0:
            progress(n)
        tc_row = result.ledger_tc.setdefault(tc.id, {"tc_id": tc.id, "l0_parsed": not tc.raw.get("_parse_error"),
                                                     "l1_rules_evaluated": 0, "steps": len(tc.steps)})
        for step in tc.steps:
            td = step.td
            if td is None:
                continue
            td_row = result.ledger_td.setdefault(td.rel, {"td_file": td.rel, "tc_id": tc.id, "step": step.index,
                                                         "l0_parsed": td.error is None, "l0_error": td.error,
                                                         "l1_rules_evaluated": 0})
            if td.error:
                continue
            for rule in by_scope["td"]:
                if step_applicable(rule, step):
                    td_row["l1_rules_evaluated"] += 1
                    tc_row["l1_rules_evaluated"] += 1
                    call(rule, Ctx(rule, delivery, spec, tc=tc, step=step), tc, step, f"{tc.id}#{step.index}")
        if not tc.raw.get("_parse_error"):
            for rule in by_scope["tc"]:
                tc_row["l1_rules_evaluated"] += 1
                call(rule, Ctx(rule, delivery, spec, tc=tc), tc, None, tc.id)
        summary = tc_summary(tc)
        for hook in tc_hooks:
            hook(tc, summary)
        result.summaries.append(summary)

    for sc in delivery.scenarios:
        row = result.ledger_other.setdefault(("scenario", sc.get("id")), {"kind": "scenario", "id": sc.get("id"),
                                                                           "l1_rules_evaluated": 0})
        for rule in by_scope["scenario"]:
            row["l1_rules_evaluated"] += 1
            call(rule, Ctx(rule, delivery, spec, scenario=sc), None, None, sc.get("id"))
    br_row = result.ledger_other.setdefault(("br", delivery.br.get("id")), {"kind": "br", "id": delivery.br.get("id"),
                                                                            "l1_rules_evaluated": 0})
    for rule in by_scope["br"]:
        br_row["l1_rules_evaluated"] += 1
        call(rule, Ctx(rule, delivery, spec), None, None, delivery.br.get("id"))
    for rule in by_scope["tc_set"]:
        br_row["l1_rules_evaluated"] += 1
        call(rule, Ctx(rule, delivery, spec, tc_summaries=result.summaries), None, None, "tc_set")
    result.seconds = time.time() - started
    return result


def _select(rules, families, rule_ids):
    if families:
        fams = {f.strip().upper() for f in families.split(",")}
        rules = [r for r in rules if r.get("family") in fams]
    if rule_ids:
        ids = {x.strip() for x in rule_ids.split(",")}
        rules = [r for r in rules if r.get("rule_id") in ids]
    return rules


def main(argv=None) -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description="L1 developer harness (Stage A: mastercard_credit only)")
    ap.add_argument("--br", default="mastercard_credit")
    ap.add_argument("--delivery", default=str(DEFAULT_DELIVERY))
    ap.add_argument("--family", help="comma-separated families, e.g. MSG,FLD")
    ap.add_argument("--rules", help="comma-separated rule ids")
    ap.add_argument("--examples", type=int, default=3)
    ap.add_argument("--json", help="write all findings (reported + suppressed) to this JSON file")
    ap.add_argument("--skip-quote-check", action="store_true",
                    help="run rules even if a quote is not yet verified (authoring only)")
    args = ap.parse_args(argv)
    guard_br(args.br)
    from pathlib import Path
    delivery = Delivery(Path(args.delivery) / args.br)
    rules = _select(rulebook.load_rules(), args.family, args.rules)
    verification = rulebook.verify_quotes(rules)
    ok, blocked = rulebook.runnable(rules, verification)
    for rule, problems in blocked:
        print("BLOCKED", "; ".join(problems))
    if args.skip_quote_check:
        ok = [r for r in rules if not rulebook.validate_rule(r)]
    result = run_l1(delivery, ok, progress=lambda n: print(f"  .. {n} test cases", file=sys.stderr))
    print(f"L1 on {args.br}: {len(ok)} rules, {len(result.summaries)} test cases, {len(result.ledger_td)} TD files, "
          f"{result.seconds:.1f}s")
    by_rule = collections.defaultdict(list)
    for f in result.findings:
        by_rule[f.rule_id].append(f)
    for rule in ok:
        rid = rule["rule_id"]
        stats = result.rule_stats[rid]
        tcs = len({f.tc_id for f in by_rule[rid]})
        print(f"\n{rid} [{rule['scope']}] evaluated={stats['evaluated']} findings={stats['findings']} TCs={tcs} "
              f"suppressed={stats['suppressed']} errors={stats['errors']} :: {rule['texts']['headline'][:80]}")
        for key, value in sorted(stats.items()):
            if key.startswith("suppressed:"):
                print(f"   {key}={value}")
        for f in by_rule[rid][:args.examples]:
            print(f"   - {f.tc_id} step {f.step} {f.file} {f.json_pointer} actual={f.actual!r} expected={f.expected!r}"
                  + (f" note={f.note}" if f.note else ""))
    for err in result.errors[:20]:
        print("ERROR", err["rule_id"], err.get("entity"), err["error"])
        if err.get("trace"):
            print(err["trace"])
    if args.json:
        with open(args.json, "w", encoding="utf-8") as out:
            json.dump({"findings": [f.to_dict() for f in result.findings],
                       "suppressed": [f.to_dict() for f in result.suppressed],
                       "errors": result.errors}, out, ensure_ascii=False, indent=1)
    return 1 if result.errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
