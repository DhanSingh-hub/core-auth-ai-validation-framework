"""Focused tests for the ATL105 knowledge base: reference parsing, citation guardrails, declared stand-ins, brand filter and
the add-finding -> supersede -> finalize loop with ledger replay (on temporary copies, so the real history is never touched).

Run from regression-artifact-validator:  python -m unittest discover -s knowledge_base -p "test_*.py"
"""

import json
import shutil
import sqlite3
import sys
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace

sys.path.insert(0, str(Path(__file__).resolve().parent))

import atl105_kb  # noqa: E402
import kb_build  # noqa: E402
import kb_easy  # noqa: E402
import kb_review  # noqa: E402
import kb_runs  # noqa: E402
import kb_store  # noqa: E402

R012 = "Seg 100 -> Partial Approval Indicator (F17, Elem 121, 1 byte) is required. (p12-8)"
R136 = "Seg 143 present -> Seg 102 must also be present. (p12-68)"


class ReferenceParsing(unittest.TestCase):
    def test_wrapped_and_ranged_spec_references(self):
        text = kb_build.fix_wraps("Authorization Only Reversal → identical to original. p13-28, p13-\n61, p13-69")
        body, refs = kb_build.split_refs(text)
        self.assertEqual(refs, ["p13-28", "p13-61", "p13-69"])
        self.assertTrue(body.endswith("identical to original."))
        self.assertEqual(kb_build.split_refs("Visa and MasterCard only. (p12-97 ... p12-100)")[1], ["p12-97 ... p12-100"])
        self.assertEqual(kb_build.split_refs("Element 7 must be one of the App. C codes. pC-1..C-3")[1], ["pC-1..C-3"])
        self.assertEqual(kb_build.split_refs("Discover stored credentials must use 10. pJ-1 fn2–3")[1], ["pJ-1 fn2–3"])
        self.assertEqual(kb_build.fix_wraps("MUST be present (new v2026- 5)"), "MUST be present (new v2026-5)")


class CitationGuardrails(unittest.TestCase):
    def setUp(self):
        self.con = sqlite3.connect(":memory:")
        self.con.row_factory = sqlite3.Row
        kb_store.ensure_schema(self.con)
        for rid, text, page, retired in (("SEG-RULE-012", R012, 38, 0), ("SEG-RULE-136", R136, 42, 0),
                                         ("VARINFO-RULE-063", "RETIRED in v2026-5: Online refund → 032/11 = Y pI-27", 258, 1)):
            self.con.execute("INSERT INTO spec_rule(rule_id, family, num, text, body, spec_refs, compendium_page, change_status, "
                             "is_retired) VALUES (?, ?, 1, ?, ?, '[]', ?, ?, ?)",
                             (rid, rid.rsplit("-", 1)[0], text, text, page, "retired" if retired else "unchanged", retired))
        for page, text in ((236, "Program Protocol N1 eCommerce with 3DS / EMV 3DS."), (42, R136), (38, R012)):
            self.con.execute("INSERT INTO spec_page(page, part, text, raw_text, char_count, sha256) VALUES (?, 'X', ?, ?, 1, 'x')",
                             (page, text, text))

    def tearDown(self):
        self.con.close()

    def problems(self, line):
        return kb_review.line_problems(self.con, line)[0]

    def test_unknown_malformed_and_retired_rule_ids_are_refused(self):
        self.assertTrue(kb_store.check_rule_ids(self.con, ["SEG-RULE-012", "seg-rule-012"])[0])
        for rid, why in (("SEG-RULE-999", "not a rule"), ("SEG-RULE-9999", "not a valid rule id"),
                         ("VARINFO-RULE-063", "RETIRED")):
            ok, problems = kb_store.check_rule_ids(self.con, [rid])
            self.assertFalse(ok)
            self.assertIn(why, problems[0])

    def test_quote_is_accepted_only_from_the_source_it_is_attributed_to(self):
        self.assertEqual(kb_store.check_quote(self.con, "Partial Approval Indicator (F17, Elem 121, 1 byte) is required",
                                              ["SEG-RULE-012"]), (True, "SEG-RULE-012"))
        self.assertFalse(kb_store.check_quote(self.con, "Seg 143 present -> Seg 102 must also be present", ["SEG-RULE-012"])[0])
        self.assertFalse(kb_store.check_quote(self.con, "Partial Approval Indicator is optional", ["SEG-RULE-012"])[0])
        self.assertEqual(kb_store.check_quote(self.con, "eCommerce with 3DS / EMV 3DS", (), 236), (True, "compendium p.236"))
        self.assertFalse(kb_store.check_quote(self.con, "eCommerce with 3DS / EMV 3DS", (), 42)[0])

    def test_document_scan_catches_fabrications_but_not_observed_values(self):
        self.assertTrue(self.problems("the basis is SEG-RULE-9999"))
        self.assertTrue(self.problems("see seg-rule-999 and ELEM-RULE-001"))
        self.assertTrue(self.problems("SEG-RULE-012 says \u201cthe indicator is optional\u201d"))
        self.assertTrue(self.problems('- **SEG-RULE-136** (compendium p.42; spec p12-68): "Seg 143 may be sent alone"'))
        self.assertTrue(self.problems('- **compendium p.42** [result 1]: "Seg 143 may be sent alone"'))
        self.assertTrue(self.problems("compendium p.999"))
        self.assertFalse(self.problems(f'- **SEG-RULE-136** (compendium p.42; spec p12-68) [new in v2026-5]: "{R136}" - about 143'))
        self.assertFalse(self.problems('| 1 | **CONFIRMED** | TC-1 | SEG-RULE-136 | high | the request sends "an expiry of 0928 '
                                       'in MMYY form" | copilot |'))
        self.assertFalse(self.problems("Retired in v2026-5 and never used as a basis: VARINFO-RULE-063"))


class ManualSpecPages(unittest.TestCase):
    """The pages of the pinned ATL105 PDF the easy-read sheet points to: a sentence is placed only where it is word for word,
    and check-citations re-checks every page and quote."""
    def setUp(self):
        self.con = sqlite3.connect(":memory:")
        self.con.row_factory = sqlite3.Row
        kb_store.ensure_schema(self.con)
        for page, printed, text in ((92, "10-15", "The host message should only contain the Account Number, followed by"),
                                    (93, "10-16", "an account delimiter (=), followed by the 4 digit Expiration Date."),
                                    (150, "10-73", "The host message should only contain the Account Number, as above.")):
            self.con.execute("INSERT INTO msgspec_page(release, page, printed, text, sq) VALUES (?, ?, ?, ?, ?)",
                             (kb_store.MANUAL_SPEC, page, printed, text, kb_store.spec_sq(text)))

    def tearDown(self):
        self.con.close()

    def test_a_sentence_is_placed_only_on_a_page_that_has_it(self):
        host = "The host message should only contain the Account Number"
        self.assertEqual(kb_easy.locate(self.con, host, near=94)["page"], 92)
        self.assertEqual(kb_easy.locate(self.con, host, near=148)["page"], 150)
        self.assertEqual(kb_easy.locate(self.con, host, near=148, printed="10-15")["page"], 92)
        span = kb_easy.locate(self.con, "followed by an account delimiter (=), followed by the 4 digit")
        self.assertEqual((span["page"], span["span"]), (92, True))
        self.assertIsNone(kb_easy.locate(self.con, "a sentence that is not in this PDF at all"))
        self.assertIsNone(kb_easy.locate(self.con, "Account Number"))  # too short to place reliably

    def test_pages_and_quotes_of_the_pdf_are_checked(self):
        rel = kb_store.MANUAL_SPEC
        line = '- **ATL105 ' + rel + ', PDF p.{}** (printed 10-15), Section 10.1.8.2: "{}" - [open PDF](x.pdf#page={})'
        host = "The host message should only contain the Account Number, followed by an account delimiter (=)"
        self.assertFalse(kb_review.line_problems(self.con, line.format(92, host, 92))[0])
        self.assertTrue(kb_review.line_problems(self.con, line.format(150, host, 150))[0])
        self.assertIn("does not exist", kb_review.line_problems(self.con, line.format(999, host, 999))[0][0])
        self.assertIn("not in the knowledge base", kb_review.line_problems(
            self.con, line.format(92, host, 92).replace(rel, "2026-9"))[0][0])
        for retired in kb_store.RETIRED_SPECS:
            self.assertIn(f"{retired} is a retired release", kb_review.line_problems(
                self.con, line.format(92, host, 92).replace(rel, retired))[0][0])


class DeclaredStandIns(unittest.TestCase):
    def test_only_substitution_dependent_findings_on_the_stand_in_become_awaiting_values(self):
        vr = SimpleNamespace(verdict=lambda t: "FAIL" if any(f["cat"] in ("TD", "TC") for f in t.findings) else "BLOCKED")
        void, first = "TD-TC-1.step2.void.json", "TD-TC-1.json"
        s100 = "Standard Message Data Segment"
        findings = [
            dict(step=2, cat="TD", defect="D-02", rule="FIELD_5", title="Approval Number is not valid", why="w", fix="x",
                 label="", field=f"{void} -> {s100} -> ApprovalNumber", value="!NOT_A_VALID_APPROVAL!"),
            dict(step=1, cat="TD", defect="D-09", rule="X_TD_DIFFERS_FROM_TC", title="AccountNumber differs", why="w", fix="x",
                 label="", field=f"{first} -> {s100} -> AccountNumber", value="5117992295665209"),
            dict(step=2, cat="TD", defect="D-16", rule="FIELD_12", title="Card Discretionary Block Data is not valid", why="w",
                 fix="x", label="", field=f"{void} -> {s100} -> CardDiscretionaryBlockData", value="0928")]
        t = SimpleNamespace(id="TC-1", files={1: first, 2: void}, findings=findings, verdict="FAIL")
        with tempfile.TemporaryDirectory() as tmp:
            run = Path(tmp)
            self.assertEqual(kb_runs.apply_stand_ins(vr, SimpleNamespace(tcs=[t]), run), ({}, {}))  # no sidecars
            (run / "test_data_meta").mkdir()
            (run / "test_data_meta" / "TD-TC-1.step2.void.meta.json").write_text(json.dumps({"valueSubstitutions": [
                {"element": "Approval Number", "wireKey": "ApprovalNumber", "kind": "runtime_link",
                 "sentValue": "!NOT_A_VALID_APPROVAL!", "replaceWith": "<ApprovalNumber from step 1 response>"}]}),
                encoding="utf-8")
            (run / "test_data_meta" / "TD-TC-1.meta.json").write_text(json.dumps({"valueSubstitutions": [
                {"element": "Account Number", "wireKey": "AccountNumber", "kind": "awaiting_client_value",
                 "sentValue": "5117992295665209"}]}), encoding="utf-8")
            moved, kept = kb_runs.apply_stand_ins(vr, SimpleNamespace(tcs=[t]), run)
        self.assertEqual(dict(moved), {("D-09", "X_TD_DIFFERS_FROM_TC", "I-12"): 1})
        self.assertEqual(dict(kept), {("D-02", "FIELD_5", "runtime_link"): 1})
        self.assertEqual((findings[1]["cat"], findings[1]["defect"]), ("INPUT", "I-12"))
        self.assertIn("D-09 X_TD_DIFFERS_FROM_TC", findings[1]["why"])
        self.assertEqual((findings[0]["cat"], findings[0]["defect"]), ("TD", "D-02"))  # a format check of a stand-in stands
        self.assertIn("does not depend on the substituted value", findings[0]["why"])
        self.assertEqual(findings[2]["defect"], "D-16")
        self.assertEqual(t.verdict, "FAIL")


class BrandFilter(unittest.TestCase):
    def test_rules_about_other_brands_only(self):
        self.assertTrue(kb_runs.other_brand_only("Visa Merchant Discount Program merchant → Table 075", "MasterCard Credit"))
        self.assertFalse(kb_runs.other_brand_only("Subsequent MasterCard/Maestro txn → Table 072", "MasterCard Credit"))
        self.assertFalse(kb_runs.other_brand_only("Seg 153 -> Field Separator between Field 1 and Field 2", "MasterCard Credit"))
        self.assertFalse(kb_runs.other_brand_only("mandatory for Discover; optional for Visa/MC/Amex", "MasterCard Credit"))


class FollowOnSequenceNumber(unittest.TestCase):
    def test_a_void_repeats_its_originals_sequence_number_but_two_new_transactions_may_not(self):
        vr = kb_runs.load_validator()

        def tc(tc_id, steps):  # steps: (role, step of the original, Sequence Number, amount)
            t = vr.TC.__new__(vr.TC)
            t.id, t.rec, t.line, t.findings = tc_id, {"id": tc_id, "display_id": tc_id}, 1, []
            t.msgs = {n: {"Standard Message Data Segment": {"TerminalIdentifier": "JX41894821001", "SequenceNumber": seq,
                                                            "TransactionAmount": amount}}
                      for n, (_, _, seq, amount) in enumerate(steps, 1)}
            t.roots = {n: "Financial Transaction Request" for n in t.msgs}
            t.files = {n: f"TD-{tc_id}.step{n}.json" for n in t.msgs}
            t.legs = {n: {"step": n, "role": role, "of": of} for n, (role, of, _, _) in enumerate(steps, 1)}
            return t
        flow = tc("TC-1", [("purchase", None, "000301", "1500"), ("void", 1, "000301", "1500")])  # Element 86: same number
        first, second = tc("TC-2", [("purchase", None, "000500", "1000")]), tc("TC-3", [("purchase", None, "000500", "2000")])
        vr.cross_checks([flow, first, second])
        dup = [(t.id, f["step"]) for t in (flow, first, second) for f in t.findings if f["rule"] == "X_SEQ_DUPLICATE"]
        self.assertEqual(dup, [("TC-3", 1)])


@unittest.skipUnless(kb_store.DB_PATH.exists(), "knowledge base not built - run: atl105_kb.py build")
class ReviewLoop(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        tmp = Path(self.tmp.name)
        self.db, self.sheet = tmp / "kb.db", tmp / "sheet.md"
        shutil.copy(kb_store.DB_PATH, self.db)
        self.saved = (kb_store.connect.__wrapped__.__defaults__, kb_review.REVIEWS_LEDGER, kb_review.DECISIONS_LEDGER,
                      kb_review.TRAINING_DIR, kb_runs.RUNS_LEDGER_DIR, kb_runs.REVIEWS_LEDGER, kb_runs.DECISIONS_LEDGER)
        kb_store.connect.__wrapped__.__defaults__ = (self.db, True)
        kb_review.REVIEWS_LEDGER = kb_runs.REVIEWS_LEDGER = tmp / "reviews.jsonl"
        kb_review.DECISIONS_LEDGER = kb_runs.DECISIONS_LEDGER = tmp / "decisions.jsonl"
        kb_review.TRAINING_DIR, kb_runs.RUNS_LEDGER_DIR = tmp / "training", tmp / "runs"
        self.sheet.write_text(f"# Sheet\n\n{kb_runs.AI_BEGIN}\nnone yet\n{kb_runs.AI_END}\n\n## Appendix\n", encoding="utf-8")
        with kb_store.connect() as con:
            con.execute("INSERT INTO validation_run(run_key, batch, run_folder, run_name, part, validated_at, sheet, status) "
                        "VALUES ('T:main:1', 'T@1', 'T', 'T', 'main', '2026-01-01', ?, 'recorded')", (str(self.sheet),))
            for tc, label in (("TC-1", "Tax Type 1 = GST"), ("TC-2", "Tax Type 1 = VAT")):
                con.execute("INSERT INTO run_test_case(run_key, tc_id) VALUES ('T:main:1', ?)", (tc,))
                con.execute("INSERT INTO finding(uid, run_key, tc_id, origin, defect_id, category, label, created_at) "
                            "VALUES (?, 'T:main:1', ?, 'validator', 'C-10', 'TC', ?, '2026-01-01')", ("u" + tc[-1], tc, label))
            words = con.execute("SELECT text FROM spec_page WHERE page = 236").fetchone()[0].split()
        self.page_quote = " ".join(words[8:20])

    def tearDown(self):
        (kb_store.connect.__wrapped__.__defaults__, kb_review.REVIEWS_LEDGER, kb_review.DECISIONS_LEDGER,
         kb_review.TRAINING_DIR, kb_runs.RUNS_LEDGER_DIR, kb_runs.REVIEWS_LEDGER, kb_runs.DECISIONS_LEDGER) = self.saved
        self.tmp.cleanup()

    def add(self, *extra, tc="TC-1", verdict="CONFIRMED"):
        return atl105_kb.main(["add-finding", "--run-key", "T:main:1", "--tc", tc, "--defect", "C-10", "--verdict", verdict,
                               "--confidence", "high", "--rationale", "test", *extra])

    def status(self):
        with kb_store.connect() as con:
            return con.execute("SELECT reviewer_status FROM finding WHERE uid = 'u1'").fetchone()[0]

    def test_refusals_correction_finalize_and_replay(self):
        quote = "Seg 143 present -> Seg 102 must also be present"
        self.assertEqual(self.add(), 1)  # the GST label of TC-1 gives C-10 a compendium basis there: rules are required
        self.assertEqual(self.add("--rules", "SEG-RULE-999", "--quote", quote), 1)
        self.assertEqual(self.add("--rules", "VARINFO-RULE-063", "--quote", "Online refund"), 1)
        self.assertEqual(self.add("--rules", "SEG-RULE-012", "--quote", quote), 1)  # SEG-RULE-136 text cited as SEG-RULE-012
        self.assertEqual(self.add("--rules", "SEG-RULE-136", "--quote", quote, tc="TC-404"), 1)
        self.assertEqual(self.add("--rules", "SEG-RULE-136", "--quote", quote, verdict="NOT_IN_COMPENDIUM"), 1)
        self.assertEqual(self.add("--rules", "SEG-RULE-136", "--quote", quote,
                                  "--rationale", 'SEG-RULE-136 says "Seg 143 can always be sent alone"'), 1)
        self.assertEqual(self.add("--defect", "NONE", tc="TC-2", verdict="COMPLIANT"), 1)  # COMPLIANT needs its source
        self.assertEqual(self.add("--defect", "NONE", "--quote-page", "42", "--quote", self.page_quote, tc="TC-2",
                                  verdict="COMPLIANT"), 1)  # page 236 text attributed to page 42
        self.assertFalse(kb_review.REVIEWS_LEDGER.exists())

        self.assertEqual(self.add(tc="TC-2"), 0)  # TC-2 has no GST label, so C-10 has no compendium basis there
        self.assertEqual(self.add("--defect", "NONE", "--quote-page", "236", "--quote", self.page_quote, tc="TC-2",
                                  verdict="COMPLIANT"), 0)
        self.assertEqual(self.add("--rules", "SEG-RULE-136", "--quote", quote), 0)
        first = json.loads(kb_review.REVIEWS_LEDGER.read_text(encoding="utf-8").splitlines()[-1])["uid"]
        self.assertEqual(self.status(), "confirmed")
        for prefix in (first[:6], "00000000"):
            self.assertEqual(self.add("--supersedes", prefix, verdict="REJECTED"), 1)
        self.assertEqual(self.add("--rules", "SEG-RULE-136", "--quote", quote, "--supersedes", first[:8], "--rationale",
                                  "corrected: the request sends Segment 143 with 102", verdict="REJECTED"), 0)
        self.assertEqual(self.add("--supersedes", first[:8], verdict="REJECTED"), 1)  # already superseded
        self.assertEqual(self.status(), "rejected")

        self.assertEqual(atl105_kb.main(["finalize", "--run-key", "T:main:1"]), 0)  # includes: citation problems 0
        block = self.sheet.read_text(encoding="utf-8").split(kb_runs.AI_BEGIN)[1].split(kb_runs.AI_END)[0]
        self.assertIn("**REJECTED**", block)
        self.assertNotIn(f"`{first[:8]}`", block)
        self.assertIn("**SEG-RULE-136** (compendium p.", block)
        self.assertIn(f'**compendium p.236** [result 2]: "{self.page_quote}"', block)
        self.assertIn("Easier to read:", self.sheet.read_text(encoding="utf-8").splitlines()[2])
        easy = (self.sheet.parent / "sheet_Easy_Read.md").read_text(encoding="utf-8")
        self.assertIn("**TC-2**", easy)  # CONFIRMED: a defect
        self.assertNotIn("**TC-1**", easy)  # REJECTED (the correction): not a defect, so not in the defects-only sheet
        self.assertIn("Only defects are listed. Not listed here: 1 finding the AI review checked and rejected (1 test case)",
                      easy)
        self.assertTrue((kb_runs.RUNS_LEDGER_DIR / "T_main_1.jsonl.gz").exists())
        exported = (kb_review.TRAINING_DIR / "atl105_validation_findings.jsonl").read_text(encoding="utf-8")
        self.assertNotIn(first, exported)

        with kb_store.connect() as con:  # replay the ledger into a database that has the run but no review
            con.execute("DELETE FROM finding WHERE origin != 'validator'")
            con.execute("UPDATE finding SET reviewer_status = 'unreviewed' WHERE uid = 'u1'")
        self.assertEqual(kb_runs.import_ledger(quiet=True), 0)
        self.assertEqual(self.status(), "rejected")
        with kb_store.connect() as con:
            states = dict(con.execute("SELECT verdict, reviewer_status FROM finding WHERE origin != 'validator' AND tc_id = "
                                      "'TC-1'").fetchall())
        self.assertEqual(states, {"CONFIRMED": "superseded", "REJECTED": "recorded"})

    def test_rule_labels_only_the_finding_of_that_validator_rule(self):
        with kb_store.connect() as con:
            con.execute("INSERT INTO run_test_case(run_key, tc_id) VALUES ('T:main:1', 'TC-3')")
            for uid, rule in (("p1", "X_PIN_BLOCK_FORMAT"), ("p2", "FIELD_5")):
                con.execute("INSERT INTO finding(uid, run_key, tc_id, origin, defect_id, category, rule, created_at) "
                            "VALUES (?, 'T:main:1', 'TC-3', 'validator', 'D-09', 'TD', ?, '2026-01-01')", (uid, rule))
        base = ["add-finding", "--run-key", "T:main:1", "--tc", "TC-3", "--defect", "D-09", "--verdict", "REJECTED",
                "--confidence", "high", "--rationale", "test"]
        self.assertEqual(atl105_kb.main(base + ["--rule", "NO_SUCH_RULE"]), 1)
        self.assertEqual(atl105_kb.main(base + ["--rule", "X_PIN_BLOCK_FORMAT"]), 0)
        with kb_store.connect() as con:
            labels = dict(con.execute("SELECT uid, reviewer_status FROM finding WHERE uid IN ('p1', 'p2')").fetchall())
        self.assertEqual(labels, {"p1": "rejected", "p2": "unreviewed"})

    def test_also_tcs_records_one_checked_result_per_test_case(self):
        base = ["add-finding", "--run-key", "T:main:1", "--tc", "TC-2", "--defect", "C-10", "--confidence", "high",
                "--rationale", "the claimed table is sent"]
        self.assertEqual(atl105_kb.main(base + ["--verdict", "REJECTED", "--also-tcs", "TC-404"]), 1)
        self.assertEqual(atl105_kb.main(base + ["--verdict", "REJECTED", "--also-tcs", "TC-1", "--supersedes", "abcdefgh"]), 1)
        self.assertEqual(atl105_kb.main(base + ["--verdict", "CONFIRMED", "--also-tcs", "TC-1"]), 1)  # TC-1's GST basis
        self.assertFalse(kb_review.REVIEWS_LEDGER.exists())
        self.assertEqual(atl105_kb.main(base + ["--verdict", "REJECTED", "--also-tcs", "TC-1"]), 0)
        rows = [json.loads(x) for x in kb_review.REVIEWS_LEDGER.read_text(encoding="utf-8").splitlines()]
        self.assertEqual([r["tc_id"] for r in rows], ["TC-2", "TC-1"])
        self.assertTrue(rows[1]["why"].startswith("Same as TC-2: "))
        with kb_store.connect() as con:
            labels = dict(con.execute("SELECT tc_id, reviewer_status FROM finding WHERE uid IN ('u1', 'u2')").fetchall())
        self.assertEqual(labels, {"TC-1": "rejected", "TC-2": "rejected"})

    def test_a_point_outside_the_compendium_is_grounded_in_the_atl105_pdf_page(self):
        quote = "The host message should only contain the Account Number"
        with kb_store.connect() as con:
            page = kb_easy.locate(con, quote)["page"]  # its page in the pinned release's PDF
        base = ["add-finding", "--run-key", "T:main:1", "--tc", "TC-2", "--defect", "D-16", "--verdict", "NEW_DEFECT",
                "--confidence", "high", "--rationale", "the follow-on sends the expiry as MMYY", "--quote", quote]
        self.assertEqual(atl105_kb.main(base), 1)  # NEW_DEFECT needs its source
        self.assertEqual(atl105_kb.main(base + ["--spec-page", "50"]), 1)  # the quote is not on that page
        self.assertEqual(atl105_kb.main(base + ["--spec-page", str(page)]), 0)
        row = json.loads(kb_review.REVIEWS_LEDGER.read_text(encoding="utf-8").splitlines()[-1])
        source = f"ATL105 {kb_store.MANUAL_SPEC}, PDF p.{page}"
        self.assertEqual(json.loads(row["compendium_rules"])["quote_source"], source)
        self.assertEqual(atl105_kb.main(["finalize", "--run-key", "T:main:1"]), 0)  # the PDF quote passes check-citations
        self.assertIn(f'**{source}** [result 1]: "{quote}"', self.sheet.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
