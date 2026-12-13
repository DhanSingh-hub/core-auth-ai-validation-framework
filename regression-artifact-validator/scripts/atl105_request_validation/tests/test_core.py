import unittest
from pathlib import Path

from atl105_request_validation import spec_text
from atl105_request_validation.classes import ClassBuilder, descriptor, luhn_ok, signature_id
from atl105_request_validation.defects import build_clusters, defect_id, diff_runs
from atl105_request_validation.engine import suppression
from atl105_request_validation.manual import parse_notes, wilson
from atl105_request_validation.model import Step, TDFile, TestCase, method_kind, td_key
from atl105_request_validation.registry import Ctx, Finding
from atl105_request_validation.reportdata import tc_ranges


def make_step(request, td_data, polarity="Positive", negative_class=None):
    tc = TestCase({"id": "TC-1", "display_id": "D1", "polarity": polarity, "negative_class": negative_class}, 1)
    td = TDFile(rel="test_data/TD-1.json", path=None, data=td_data)
    step = Step(tc, 1, {"step": 1, "role": "purchase"}, request, None, td, "")
    tc.steps = [step]
    return tc, step


class Delivery:
    folder = "br_x"
    br = {"id": "BR-1"}
    scenarios = []


TD = {"Financial Transaction Request": {"MessageFormatVersionIdentifier": "ATL105", "NumberofSegments": "02",
      "Standard Message Data Segment": {"SegmentType": "100", "PumpLaneNumber": "01", "AccountNumber": "4111111111111111"},
      "Variable Information Data Segment": {"SegmentType": "111", "VariableInformationSection": [
          {"VariableInformationIndicator": "005", "VariableInformationLength": "003", "VariableInformation": "051"},
          {"VariableInformationIndicator": "031", "VariableInformationLength": "002", "VariableInformation": "12"}]}}}
REQUEST = {
    "Standard Message Data Segment": {"Pump/Lane Number": {"method": "qe_example_value"},
                                      "Account Number": {"method": "realistic_pan"}},
    "Variable Information Data Segment": {"Variable Information Indicator": {"method": "fixed_value"},
                                          "Variable Information Length [2]": {"method": "awaiting_client_value"}},
}


class SpecTextTest(unittest.TestCase):
    def test_exact_and_false_quotes(self):
        spec = spec_text.load()
        self.assertTrue(spec.verify("Purpose: Identifies the assigned Approval Number.", 368)["found"])
        self.assertFalse(spec.verify("Purpose: Identifies the assigned Approval Code.", 368)["found"])

    def test_quote_spanning_next_page(self):
        r = spec_text.load().verify("If any debit transaction requesting authorization for purchase with cashback is partially "
                                    "approved, then the partially approved amount will be for the purchase only", 97)
        self.assertTrue(r["found"])
        self.assertTrue(r["spans_next_page"])

    def test_wrong_page_reports_other_pages(self):
        r = spec_text.load().verify("Purpose: Identifies the assigned Approval Number.", 369)
        self.assertFalse(r["found"])
        self.assertIn(368, [h["pdf_page"] for h in r["found_on_other_pages"]])


class ModelTest(unittest.TestCase):
    def test_td_key_and_kinds(self):
        self.assertEqual(td_key("Pump/Lane Number"), "PumpLaneNumber")
        self.assertEqual(method_kind("realistic_pan"), "stand_in")
        self.assertEqual(method_kind("flow_response_runtime_value"), "runtime_link")
        self.assertEqual(method_kind("derived_from_linked_field"), "derived")
        self.assertEqual(method_kind("deliberate_violation_length"), "negative_target")
        self.assertEqual(method_kind(None), "undeclared")

    def test_element_mapping_including_indexed_vi_items(self):
        _, step = make_step(REQUEST, TD)
        seg = "Standard Message Data Segment"
        self.assertEqual(step.element(seg, "PumpLaneNumber")[0], "Pump/Lane Number")
        self.assertEqual(step.value_kind(seg, "AccountNumber"), "stand_in")
        vi = "Variable Information Data Segment"
        self.assertEqual(step.value_kind(vi, "VariableInformationSection", 0, "VariableInformationIndicator"), "literal")
        self.assertEqual(step.value_kind(vi, "VariableInformationSection", 1, "VariableInformationLength"), "stand_in")


class SuppressionTest(unittest.TestCase):
    def rule(self, **kw):
        return dict({"rule_id": "REQ-FLD-001", "scope": "td", "applies_to": {}}, **kw)

    def test_negative_target_never_reported(self):
        req = {"Standard Message Data Segment": {"Pump/Lane Number": {"method": "deliberate_violation_length"}}}
        tc, step = make_step(req, TD, polarity="Negative", negative_class="length_exceeded")
        f = Ctx(self.rule(), Delivery(), None, tc=tc, step=step).finding(
            pointer="/x", actual="1", expected="2", segment="Standard Message Data Segment", element="PumpLaneNumber")
        self.assertEqual(suppression(f, self.rule(), tc, step), "negative_target_element")

    def test_same_field_reported_on_positive_test(self):
        tc, step = make_step({"Standard Message Data Segment": {"Pump/Lane Number": {"method": "qe_example_value"}}}, TD)
        f = Ctx(self.rule(), Delivery(), None, tc=tc, step=step).finding(
            pointer="/x", actual="1", expected="2", segment="Standard Message Data Segment", element="PumpLaneNumber")
        self.assertIsNone(suppression(f, self.rule(), tc, step))

    def test_stand_in_excluded_from_content_rules(self):
        tc, step = make_step(REQUEST, TD)
        rule = self.rule(applies_to={"value_kinds": ["literal", "derived"]})
        f = Ctx(rule, Delivery(), None, tc=tc, step=step).finding(
            pointer="/x", actual="4111", expected="y", segment="Standard Message Data Segment", element="AccountNumber")
        self.assertEqual(suppression(f, rule, tc, step), "value_kind:stand_in")

    def test_placeholder_reported_only_when_the_message_determines_the_value(self):
        tc, step = make_step(REQUEST, TD)
        rule = self.rule(applies_to={"value_kinds": ["*"]})
        ctx = Ctx(rule, Delivery(), None, tc=tc, step=step)
        derived = ctx.finding(pointer="/x", actual="<AWAITING:VariableInformationLength[2]>", expected="002", corrected="002")
        client_only = ctx.finding(pointer="/y", actual="<AWAITING:TerminalID>", expected="6 alphanumeric characters")
        self.assertIsNone(suppression(derived, rule, tc, step))
        self.assertEqual(suppression(client_only, rule, tc, step), "awaiting_input")

    def test_negative_class_exemption(self):
        tc, step = make_step(REQUEST, TD, polarity="Negative", negative_class="invalid_state_transition")
        rule = self.rule(negative_classes_exempt=["invalid_state_transition"])
        f = Ctx(rule, Delivery(), None, tc=tc).finding(pointer="/steps", actual="a", expected="b", entity_kind="tc")
        self.assertEqual(suppression(f, rule, tc, None), "negative_class_exempt:invalid_state_transition")


class RuntimeCancellationTest(unittest.TestCase):
    """REQ-PRD-008 on a follow-up whose runtime-linked amounts are filled from one response value."""

    def run_prd008(self, product_amount):
        import json
        from atl105_request_validation import registry
        from atl105_request_validation.checks import prd_tot  # noqa: F401  (registers the checks)
        from atl105_request_validation.paths import RULEBOOK_DIR
        rule = {r["rule_id"]: r for r in json.loads((RULEBOOK_DIR / "rules_prd_tot.json").read_text(encoding="utf-8"))["rules"]}["REQ-PRD-008"]
        flag = "FLOW_LINK_NEEDS_RUNTIME_VALUE: 'Nonfuel Amount' comes from step 1's RESPONSE, which is processor-generated"
        request = {"Standard Message Data Segment": {"Fuel Purchase Amount": {"method": "qe_example_value"},
                                                     "Nonfuel Amount": {"method": "flow_response_runtime_value"},
                                                     "Tax Amount": {"method": "qe_example_value"},
                                                     "Cash Amount": {"method": "qe_example_value"}},
                   "Product Code Data Segment": {"Product Code": {"method": "spec_rule_value"},
                                                 "Product Amount": {"method": "flow_response_runtime_value", "flags": [flag]}}}
        data = {"Financial Transaction Request": {
            "Standard Message Data Segment": {"SegmentType": "100", "FuelPurchaseAmount": "1", "NonfuelAmount": "750",
                                              "TaxAmount": "1", "CashAmount": "1"},
            "Product Code Data Segment": {"SegmentType": "102", "NumberofProducts": "01", "ProductCode": "001",
                                          "UnitofMeasure": "G", "Quantity": "01", "UnitPrice": "750",
                                          "ProductAmount": product_amount}}}
        tc = TestCase({"id": "TC-1", "display_id": "D1", "polarity": "Positive"}, 1)
        raw = {"step": 2, "role": "void", "runtime_substitutions": [{"element": "Nonfuel Amount", "from_step": 1}]}
        step = Step(tc, 2, {"step": 2, "role": "void"}, request, raw, TDFile(rel="test_data/TD-1.json", path=None, data=data), "")
        tc.steps = [step]
        found = list(registry.REGISTRY["REQ-PRD-008"](Ctx(rule, Delivery(), None, tc=tc, step=step)) or ())
        return [(f, suppression(f, rule, tc, step)) for f in found]

    def test_mismatch_that_holds_for_any_runtime_value_is_reported(self):
        [(f, why)] = self.run_prd008("750")
        self.assertEqual((f.pattern, f.value_kind, why), ("delta=-3;runtime-values-cancel", "runtime_cancelled", None))

    def test_differing_provisional_values_stay_suppressed(self):
        [(_, why)] = self.run_prd008("700")
        self.assertEqual(why, "value_kind:runtime_link")


class ClassesTest(unittest.TestCase):
    def test_members_differ_only_in_stand_ins(self):
        builder = ClassBuilder("br_x")
        for i, pan in enumerate(("4111111111111111", "4012888888881881")):
            data = {"Financial Transaction Request": dict(TD["Financial Transaction Request"])}
            seg = dict(data["Financial Transaction Request"]["Standard Message Data Segment"], AccountNumber=pan)
            data["Financial Transaction Request"]["Standard Message Data Segment"] = seg
            tc, _ = make_step(REQUEST, data)
            tc.raw["id"] = f"TC-{i}"
            builder.hook(tc, {})
        self.assertEqual(len(builder.classes), 1)
        proof = next(iter(builder.prove().values()))
        self.assertTrue(proof["proven"])
        self.assertEqual(proof["identical_apart_from"], ["step1:Standard Message Data Segment/AccountNumber"])

    def test_literal_difference_splits_class(self):
        builder = ClassBuilder("br_x")
        for i, lane in enumerate(("01", "02")):
            data = {"Financial Transaction Request": dict(TD["Financial Transaction Request"])}
            seg = dict(data["Financial Transaction Request"]["Standard Message Data Segment"], PumpLaneNumber=lane)
            data["Financial Transaction Request"]["Standard Message Data Segment"] = seg
            tc, _ = make_step(REQUEST, data)
            tc.raw["id"] = f"TC-{i}"
            builder.hook(tc, {})
        self.assertEqual(len(builder.classes), 2)

    def test_descriptor_and_luhn(self):
        self.assertTrue(luhn_ok("4111111111111111"))
        self.assertEqual(descriptor("stand_in", "4111111111111111", "AccountNumber"), "<stand_in:N16:luhn-ok>")
        self.assertTrue(signature_id({"a": 1}).startswith("C-"))


class DefectsTest(unittest.TestCase):
    def finding(self, tc, ptr, rule="REQ-MSG-001"):
        f = Finding(rule_id=rule, br="br_x", json_pointer=ptr, actual="1", expected="2", tc_id=tc, step=1, file="f",
                    pattern="p").finalize()
        return f.to_dict()

    def test_stable_ids_clusters_and_diff(self):
        a = self.finding("TC-1", "/a")
        self.assertEqual(a["instance_id"], self.finding("TC-1", "/a")["instance_id"])
        clusters = build_clusters([a, self.finding("TC-2", "/a")], {})
        self.assertEqual(len(clusters), 1)
        self.assertEqual(defect_id("REQ-MSG-001"), "D-MSG-001")
        d = diff_runs([a], [self.finding("TC-3", "/a")])
        self.assertEqual(d["D-MSG-001"], {"new": 1, "still_present": 0, "fixed": 1})

    def test_tc_ranges(self):
        self.assertEqual(tc_ranges(["TC-000003", "TC-000001", "TC-000002", "TC-000007"]), "TC-000001..TC-000003, TC-000007")


class ManualTest(unittest.TestCase):
    def test_notes_parsing_and_wilson(self):
        import tempfile, pathlib
        with tempfile.TemporaryDirectory() as tmp:
            p = pathlib.Path(tmp) / "notes.md"
            p.write_text("| Kind | ID | Verdict | Note |\n|---|---|---|---|\n| finding | abc | Agree | ok \\| fine |\n"
                         "| test_case | TC-1 | Disagree | missed |\n", encoding="utf-8")
            rows = parse_notes(p)
        self.assertEqual([r["verdict"] for r in rows], ["Agree", "Disagree"])
        self.assertEqual(rows[0]["note"], "ok | fine")
        lo, hi = wilson(95, 100)
        self.assertTrue(0.88 < lo < 0.95 < hi < 0.99)


class SheetTest(unittest.TestCase):
    def test_json_lines_marks_actual_and_missing_and_keeps_json(self):
        import json
        from atl105_request_validation.sheet import json_lines
        doc = {"M": {"S": {"A": "1", "B": ""}}}
        lines = json_lines(doc, {"/M/S/A": ("ACTUAL 1 -> EXPECTED 2", "bad"), "/M/S/C": ("MISSING C", "bad")})
        by_text = {t.strip(): (c, s) for t, c, s in lines}
        self.assertEqual(by_text['"A": "1",'], ("ACTUAL 1 -> EXPECTED 2", "bad"))
        self.assertEqual(by_text['"S": {'][0], "MISSING C")
        self.assertEqual(json.loads("\n".join(t for t, _, _ in lines)), doc)

    def test_per_br_table_totals_add_up_to_the_br_sheets(self):
        from atl105_request_validation.sheet import per_br_table

        html_table, totals = per_br_table([_FakeBR("b_br", ["D-A", "D-B"]), _FakeBR("a_br", ["D-A"]), _FakeBR("c_br", [], tds=0)],
                                          Path("out"), True)
        self.assertEqual((totals["entries"], totals["brs_with"], totals["tcs"], len(totals["unique"])), (3, 2, 4, 2))
        self.assertIn("1 <code>D-A</code> · 2 <code>D-B</code>", html_table)
        self.assertIn("(this BR has no test data files)", html_table)
        self.assertIn("<b>2 unique defect numbers</b>", html_table)
        self.assertLess(html_table.index("a_br"), html_table.index("b_br"))

    def test_total_sheet_needs_the_extended_run_to_reproduce_the_consolidated_defects(self):
        from atl105_request_validation.sheet import consolidated_index_row, defects_by_id, per_br_table
        from atl105_request_validation.total import _reproduction_problems, _source_parts

        consolidated = [_FakeBR("a_br", ["D-AA-001"]), _FakeBR("b_br", ["D-AA-001", "D-BB-002"])]
        by_id, order = defects_by_id(consolidated)
        rows = "\n".join(consolidated_index_row(n, k, by_id[k], 2) for n, k in enumerate(order, 1))
        sections = "".join(f"\n---\n\n## Defect {n}: {k}\n\nbody {k}\n" for n, k in enumerate(order, 1))
        src = f"# T\n\n{rows}\n\n{per_br_table(consolidated, Path('out'), True)[0]}\n{sections}\nGenerated by x · y UTC\n"
        index_rows, block = _source_parts(src, "md")
        self.assertEqual(len(index_rows), 2)
        self.assertTrue(block.startswith("---\n\n## Defect 1: D-AA-001") and block.endswith("body D-BB-002"))

        extended = [_FakeBR("a_br", ["D-AA-001", "D-XX-003"]), _FakeBR("b_br", ["D-AA-001", "D-BB-002"])]
        self.assertEqual(_reproduction_problems(src, defects_by_id(extended)[0], extended), [])
        changed = [_FakeBR("a_br", ["D-AA-001"]), _FakeBR("b_br", ["D-AA-001"])]
        problems = _reproduction_problems(src, defects_by_id(changed)[0], changed)
        self.assertTrue(any(p.startswith("D-BB-002:") for p in problems), problems)
        self.assertTrue(any(p.startswith("b_br:") for p in problems), problems)


class _FakeBR:
    def __init__(self, br, ids, tds=10):
        self.br, self.br_dir = br, Path("out") / br
        self.counts = {"test_data_files": tds}
        self.record = {"delivery": {"selection": {"program": ["DEBIT"]}}}
        self._ds = [{"defect_id": i, "tcs": [f"{br}-TC-{n}" for n in range(2)], "headline": f"Headline {i}",
                     "category": "TEST_DATA", "severity": "High"} for i in ids]

    def reported_defects(self):
        return self._ds


class SealTest(unittest.TestCase):
    def test_sealed_run_folder_is_never_written_and_the_next_run_gets_a_new_folder(self):
        import contextlib
        import io
        import json
        import tempfile
        from atl105_request_validation import __main__ as cli, paths

        with tempfile.TemporaryDirectory() as tmp:
            old_parent, paths.OUTPUT_PARENT = paths.OUTPUT_PARENT, Path(tmp)
            try:
                root = paths.output_root(Path("Delivery-X"), "2026-12-13")
                self.assertEqual(root.name, "Delivery-X_2026-12-13")
                (root / "br_a" / "data").mkdir(parents=True)
                (root / "br_a" / "data" / "run_record.json").write_text("{}", encoding="utf-8")
                (root / "br_a" / "data" / "crosscheck.json").write_text(json.dumps({"status": "FAIL"}), encoding="utf-8")
                (root / "Consolidated_Defect_Report.md").write_text("# sheet\n", encoding="utf-8")
                (root / "pending_clusters.json").write_text("[]", encoding="utf-8")
                with contextlib.redirect_stdout(io.StringIO()):
                    self.assertEqual(cli.seal(root), 1)
                    self.assertFalse(paths.is_sealed(root))
                    (root / "br_a" / "data" / "crosscheck.json").write_text(json.dumps({"status": "PASS"}), encoding="utf-8")
                    self.assertEqual(cli.seal(root), 0)
                self.assertTrue(paths.is_sealed(root))
                self.assertIn("Consolidated_Defect_Report.md", json.loads((root / paths.SEAL_FILE).read_text())["run_level_files_sha256"])
                self.assertEqual(paths.output_root(Path("Delivery-X"), "2026-12-13").name, "Delivery-X_2026-12-13_run2")
                for command in (["refresh", "--all"], ["compile"], ["all", "--br", "br_a"]):
                    with self.assertRaises(SystemExit), contextlib.redirect_stderr(io.StringIO()):
                        cli.main(command + ["--output-root", str(root)])
                self.assertEqual(sorted(p.name for p in root.iterdir()),
                                 ["Consolidated_Defect_Report.md", paths.SEAL_FILE, "br_a", "pending_clusters.json"])
            finally:
                paths.OUTPUT_PARENT = old_parent


class DecisionTest(unittest.TestCase):
    def test_most_specific_decision_wins(self):
        from atl105_request_validation.review import match_decision
        ds = [{"rule_id": "R", "pattern": ".*", "programs": ["*"], "verdict": "CONFIRMED"},
              {"rule_id": "R", "pattern": "x-.*", "programs": ["DEBIT"], "verdict": "REJECTED"}]
        self.assertEqual(match_decision({"rule_id": "R", "pattern": "x-1"}, "DEBIT", ds)["verdict"], "REJECTED")
        self.assertEqual(match_decision({"rule_id": "R", "pattern": "x-1"}, "CREDIT", ds)["verdict"], "CONFIRMED")
        self.assertIsNone(match_decision({"rule_id": "Q", "pattern": "x"}, "CREDIT", ds))


if __name__ == "__main__":
    unittest.main()
