# Citi Proprietary run 65BR-27-11: defect demo sheet for the BA review

> <!-- ATL105-KB:EASY-READ --> **Easier to read:** [Citi_Proprietary_Defect_Sheet_Easy_Read.md](Citi_Proprietary_Defect_Sheet_Easy_Read.md) lists only the defects, each with one example test case - test data, where the issue is, actual and expected value, what is wrong, and the ATL105 2026-3 PDF page to check it by hand. This sheet keeps the full technical detail.

## Purpose and scope

This sheet validates the AI-generated run `citi_proprietary` (main run, 373 test cases) with the ATL105 validator and the ATL105 v2026-5 knowledge base. It shows what changed since the previous recorded run, every defect the validator finds with all affected test cases, and the actual and expected test data of representative test cases. Every finding was produced by the ATL105 validator from the test case definitions and their test data files, every ATL105 text quoted here was found word for word on its PDF page, and every compendium rule cited was checked against the knowledge base.

| Item | Value |
|---|---|
| Run | [citi_proprietary](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/) - MasterCard Credit run of 27 Nov 2026, build `atl105-full-generated-73c07592f8` (only this run was used; its files were checked against the run's own MANIFEST.json - see the appendix) |
| Specification | BUYPASS Platform ATL105 Message Format Specifications, release 2026-4 (October 09, 2026) - the attached `BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-4 (1).pdf` |
| Test cases | [TC-024669](#tc-024669), [TC-024699](#tc-024699), [TC-024607](#tc-024607), [TC-024729](#tc-024729), [TC-025020](#tc-025020), [TC-025022](#tc-025022), [TC-024818](#tc-024818), [TC-024831](#tc-024831), [TC-024596](#tc-024596), [TC-024623](#tc-024623), [TC-024627](#tc-024627), [TC-024719](#tc-024719), [TC-024608](#tc-024608), [TC-024888](#tc-024888), [TC-024915](#tc-024915) |
| AI result | FAIL 15 |
| Readiness | 15 `pending_sme` |

- **TC** = test case: what the test says it will exercise (`test_cases.jsonl`, one test case per line).
- **TD** = test data: the request prepared for transmission to the host (`test_data/TD-TC-....json`).
- **DS** = data segment (Segment 100, 111, ...); **on the wire** = actually included in the transmitted request.
- **Element** = ATL105 data element (Chapter 13); **Table** = Variable Information table in Segment 111 (Appendix I).
- **FAIL** = must be fixed; **BLOCKED** = cannot run until a client or run-time value is supplied; **REVIEW** = to correct or to confirm with BUYPASS.

These are composition defects in the delivered test cases and test data, found by reading them against ATL105 - not observed production failures. No host transactions were executed for this review.

## What changed since the 27-11 run

The same validator (same ATL105 rules) was run on the 27-11 run (`mastercard_Credit_27_11_24`, 839 test cases, 1,440 test data files: FAIL 34 · BLOCKED 804 · REVIEW 1) and on this run (373 test cases, 663 test data files: FAIL 372 · BLOCKED 1), so the counts below can be compared. Both runs are recorded in the ATL105 knowledge base (run keys `mastercard_Credit_27_11_24:main:20261127-171107-62a3bc` and `citi_proprietary:main:20261130-172004-841fc3`). A regenerated run changes test case ids, names and scenario numbers, so the defects are compared by kind.

### Defects the BA logged in earlier runs

| Logged defect | Defect id | What this run does | Status |
|---|---|---|---|
| BA review 19-11-2026 (GST) - Tax Type 1 = GST claimed but not sent (logged on the 16-11 run; still open in the 20-11 run, now on Purchase/Capture) | C-10 | no C-10 for 'Tax Type 1 = GST' in this run | **Not found in this run** - confirm it is fixed |
| BA review 16/19-11-2026 (Table 048 not sent, AI-team register N17-01) - Table 048 MasterCard Authentication Data claimed but not sent; fixed in the 20-11 run (now sent) | C-10 | no C-10 for 'Table 048' in this run | **Not found in this run** - confirm it is fixed |
| BA review 16/19-11-2026 (Table 048) - now sent, scope to confirm - Table 048 is now sent, but on POS purchases; ATL105 applies it to e-commerce 3-D Secure - confirm with BUYPASS | C-12 | no C-12 in this run | **Not found in this run** - confirm it is fixed |
| BA review 19-11-2026 (AVS Table 003 missing) - AVS information expected but no Table 003 sent; fixed in the 20-11 run (Table 003 waits for the client's AVS card data) | C-11 | no C-11 in this run | **Not found in this run** - confirm it is fixed |
| AI-team register N17-03 (Approval Number on an original Authorization Only) - Approval Number sent on an original Authorization Only; fixed in the 20-11 run | D-02 | no D-02 in this run | **Not found in this run** - confirm it is fixed |
| BA review 19-11-2026 (Segment 108) - Negative test premise not in ATL105 (Segment 108 left out although not required, TC-038607); that test is gone in 20-11, the defect type remains | C-02 | no C-02 in this run | **Not found in this run** - confirm it is fixed |
| BA review 19-11-2026 (AVS Table 003 missing) - fixed: Table 003 now waits for client data - AVS tests now carry Table 003 in Segment 111 with the client's AVS data still to supply; the tests are correctly not ready | I-03 | no I-03 for 'Table 003' in this run | **Not found in this run** - confirm it is fixed |

### Every defect kind - 27-11 run against this run (test cases with the finding)

| Id | Defect | Kind | 27-11 (839 TCs) | this run (373 TCs) | Change |
|---|---|---|---:|---:|---|
| D-01 | Totals Request: card bucket count/amount does not match the transactions of the flow | Test data defect | 28 | 22 | fewer |
| D-09 | A negative test breaks more than the one rule it is meant to break | Test data defect | 3 | 103 | more |
| D-11 | Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator) | Test data defect | 11 | 269 | more |
| D-13 | Card read from the chip / stripe, but Card Discretionary Block Data holds only an MMYY expiry instead of the Track 2 data after the '=' | Test data defect | 4 | 0 | **fixed** |
| D-16 | Follow-on step sends the keyed card's MMYY expiry instead of YYMM | Test data defect | 0 | 80 | **new** |
| C-04 | Expected Response Code not stated for a step, or several codes accepted | Test case issue to correct | 299 | 136 | fewer |
| Q-02 | Quote is on a different page than cited | Citation issue | 1 | 0 | **fixed** |
| Q-03 | Quote is not word-for-word | Citation issue | 44 | 22 | fewer |
| Q-04 | Citation or device checkpoint from an unrelated section or document | Citation issue | 51 | 0 | **fixed** |
| I-01 | Terminal Identifier is a generated placeholder | Awaiting client input / run-time value | 838 | 372 | fewer |
| I-04 | EMV chip data is generated, not from a card / simulator | Awaiting client input / run-time value | 243 | 0 | **fixed** |
| I-05 | Totals Request device versions are generated placeholders | Awaiting client input / run-time value | 74 | 50 | fewer |
| I-12 | Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value) | Awaiting client input / run-time value | 102 | 373 | more |
| C-07 | 'Different terminal' negative uses a generated terminal that is not set up at BUYPASS | To confirm with BUYPASS / SME | 49 | 31 | fewer |
| S-01 | Expiry format for stored credentials (entry mode 10) not stated | To confirm with BUYPASS / SME | 95 | 68 | fewer |
| S-02 | Totals: Authorization Only (AO) bucket after the flow | To confirm with BUYPASS / SME | 10 | 8 | fewer |
| S-05 | Other points to confirm | To confirm with BUYPASS / SME | 86 | 10 | fewer |
| S-06 | Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts | To confirm with BUYPASS / SME | 8 | 6 | fewer |

New in this run: **D-16**. Gone: D-13, I-04, Q-02, Q-04.

### Declared stand-in values

This run declares its run-time links and client values in `test_data_meta/<file>.meta.json` (`valueSubstitutions`), as its DELIVERY_CONTRACT.md describes: the test data carries a format-valid stand-in and the sidecar names what replaces it. 1,231 findings of checks that only compare the declared stand-in with the test case's placeholder (or with the original step) are reported as I-11 (run-time link) or I-12 (client value) - awaiting values, not defects (decision recorded in the knowledge base); each keeps the validator's own text. 98 findings on declared fields are kept as they are, because their check (format, presence, structure or test design) does not depend on the substituted value. The AI review checks one example of each kind ([ATL105_AI_Review_Worklist.md](ATL105_AI_Review_Worklist.md), part E).

| Validator finding | Rule | Declared as | Reported as | Findings |
|---|---|---|---|---:|
| D-06 | `X_TD_DIFFERS_FROM_TC` | awaiting_client_value | I-12 | 791 |
| D-09 | `X_TD_DIFFERS_FROM_TC` | awaiting_client_value | I-12 | 440 |
| D-16 | `FIELD_12` | awaiting_client_value | D-16 (kept) | 98 |

## Defects in this sheet

**In the run** = test cases of the whole run (373) with the defect; **shown** = test cases of this sheet. Each defect section lists every affected test case of the run.

| Defect | In the run | Shown | Kind | Defect id | Priority |
|---|---:|---:|---|---|---|
| [1. Follow-on steps send the keyed card's expiry as MMYY instead of YYMM](#d1) | 80 | 3 | Test data defect | D-16 (new in this run (0 test cases in 27-11)) | High |
| [2. Other negative tests that break a second rule besides the one under test](#d2) | 103 | 8 | Test data defect | D-09 (also in 27-11 (3 test cases)) | High |
| [3. Totals Request does not match the transactions of the flow](#d3) | 22 | 2 | Test data defect | D-01 (also in 27-11 (28 test cases)) | High |
| [4. The Terminal Identifier is a generated placeholder, yet the test cases are marked ready](#d4) | 372 | 15 | Awaiting client input / run-time value | I-01 (also in 27-11 (838 test cases)) | High |
| [5. Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)](#d5) | 269 | 7 | Test data defect | D-11 (also in 27-11 (11 test cases)) | High |
| [6. 'Different terminal' negative tests use a terminal BUYPASS does not know](#d6) | 31 | 1 | To confirm with BUYPASS / SME | C-07 (also in 27-11 (49 test cases)) | Medium |
| [7. Mail/Phone Authorization Only completed with Transaction Type 6 - the code is to be confirmed](#d7) | 10 | 1 | To confirm with BUYPASS / SME | S-05 (also in 27-11 (10 test cases)) | Medium |
| [8. Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value)](#d8) | 373 | 15 | Awaiting client input / run-time value | I-12 (also in 27-11 (102 test cases)) | Medium |
| [9. Expiry format for stored credentials (entry mode 10) not stated](#d9) | 68 | 3 | To confirm with BUYPASS / SME | S-01 (also in 27-11 (95 test cases)) | Medium |
| [10. Totals Request device versions are generated placeholders](#d10) | 50 | 4 | Awaiting client input / run-time value | I-05 (also in 27-11 (74 test cases)) | Medium |
| [11. Totals: Authorization Only (AO) bucket after the flow](#d11) | 8 | 2 | To confirm with BUYPASS / SME | S-02 (also in 27-11 (10 test cases)) | Medium |
| [12. Expected Response Code not stated for a step, or several codes accepted](#d12) | 136 | 3 | Test case issue to correct | C-04 (also in 27-11 (299 test cases)) | Medium |
| [13. Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts](#d13) | 6 | 1 | To confirm with BUYPASS / SME | S-06 (also in 27-11 (8 test cases)) | Medium |
| [14. ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context](#d14) | 22 | 3 | Citation issue | Q-03 (also in 27-11 (95 test cases)) | Low |

<a id="d1"></a>

## Defect 1: Follow-on steps send the keyed card's expiry as MMYY instead of YYMM

**Priority:** High · **Kind:** Test data defect · **Test cases:** 3 shown (80 in the run) · **Defect id:** D-16 (new in this run (0 test cases in 27-11))

<details><summary>All 80 test cases of the run with this defect (click to expand)</summary>

[TC-024669](#tc-024669), [TC-024670](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L68), [TC-024671](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L69), [TC-024672](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L70), [TC-024677](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L74), [TC-024678](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L75), [TC-024679](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L76), [TC-024680](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L77), [TC-024681](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L78), [TC-024682](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L79), [TC-024683](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L80), [TC-024684](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L81), [TC-024699](#tc-024699), [TC-024700](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L95), [TC-024701](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L96), [TC-024702](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L97), [TC-024707](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L101), [TC-024708](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L102), [TC-024709](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L103), [TC-024710](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L104), [TC-024711](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L105), [TC-024712](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L106), [TC-024713](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L107), [TC-024714](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L108), [TC-024729](#tc-024729), [TC-024730](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L122), [TC-024731](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L123), [TC-024732](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L124), [TC-024735](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L127), [TC-024736](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L128), [TC-024737](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L129), [TC-024738](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L130), [TC-024739](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L131), [TC-024740](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L132), [TC-024741](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L133), [TC-024742](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L134), [TC-024779](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L166), [TC-024781](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L168), [TC-024782](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L169), [TC-024783](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L170), [TC-024784](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L171), [TC-024786](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L173), [TC-024787](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L174), [TC-024788](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L175), [TC-024789](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L176), [TC-024790](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L177), [TC-024791](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L178), [TC-024796](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L181), [TC-024797](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L182), [TC-024798](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L183), [TC-024799](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L184), [TC-024801](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L186), [TC-024802](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L187), [TC-024803](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L188), [TC-024804](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L189), [TC-024805](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L190), [TC-024806](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L191), [TC-024840](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L220), [TC-024841](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L221), [TC-024853](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L231), [TC-024854](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L232), [TC-024866](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L242), [TC-024867](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L243), [TC-024928](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L294), [TC-024929](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L295), [TC-024930](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L296), [TC-024931](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L297), [TC-024932](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L298), [TC-024937](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L301), [TC-024938](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L302), [TC-024939](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L303), [TC-024940](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L304), [TC-024941](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L305), [TC-024946](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L308), [TC-024947](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L309), [TC-024948](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L310), [TC-024949](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L311), [TC-024950](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L312), [TC-024997](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L343), [TC-025000](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L345)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-024669](#tc-024669) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L67)) | `pending_sme` | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-024669.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024669.step1.purchase.json), [TD-TC-024669.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024669.step2.reversal.json) |
| [TC-024699](#tc-024699) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L94)) | `pending_sme` | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-024699.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024699.step1.purchase.json), [TD-TC-024699.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024699.step2.reversal.json) |
| [TC-024729](#tc-024729) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L121)) | `pending_sme` | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-024729.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024729.step1.purchase.json), [TD-TC-024729.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024729.step2.reversal.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-024669 | 2 | [TD-TC-024669.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024669.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `0732` | Card Discretionary Block Data is not valid |
| TC-024699 | 2 | [TD-TC-024699.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024699.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `1232` | Card Discretionary Block Data is not valid |
| TC-024729 | 2 | [TD-TC-024729.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024729.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `0332` | Card Discretionary Block Data is not valid |

### Expected behavior

- `CardDiscretionaryBlockData` = `3207` - the expiry as YYMM (the original's MMYY `0732` with month and year swapped), as every follow-on transaction sends it.

### Why this is a defect

- Note: test_data_meta/TD-TC-024669.step2.reversal.meta.json declares CardDiscretionaryBlockData as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '0732' (July 2032). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '3207'; the file repeats '0732', which read as YYMM is month '32' - not a valid month.
- Note: test_data_meta/TD-TC-024699.step2.reversal.meta.json declares CardDiscretionaryBlockData as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '1232' (December 2032). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '3212'; the file repeats '1232', which read as YYMM is month '32' - not a valid month.
- Note: test_data_meta/TD-TC-024729.step2.reversal.meta.json declares CardDiscretionaryBlockData as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '0332' (March 2032). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '3203'; the file repeats '0332', which read as YYMM is month '32' - not a valid month.

**BA explanation:** "A reversal, time-out reversal, cancellation or void is built from the card data stored with the original transaction, and ATL105 sends that card data as Account Number = YYMM. These follow-on steps copy the keyed MMYY expiry of the original (for example 0131 = January 2031), which read as YYMM is month 31. The follow-on can be rejected or not matched for a reason the test does not intend."

### Acceptance criteria

- Every follow-on step of a keyed original (Table 005 entry mode 01) sends the expiry as YYMM: month and year of the original's MMYY swapped (0131 -> 3101).
- The Segment 100 length does not change (4 characters either way).
- A regression check compares the follow-on expiry with the original's MMYY.

**Specification reference (ATL105, word for word):**

- Section 10.1.8.2 Track Support Requirements, PDF p.94 (printed 10-15): "The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date (Storage format – YYMM)." ([ATL105 text line 4564](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L4564))
- Section 10.1.1.2 Track Support, PDF p.81 (printed 10-2): "All follow-up transactions should use truncated Track 2 or truncated Track 2 facsimile." ([ATL105 text line 4062](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L4062))

**Test data excerpt - [TC-024669](#tc-024669), step 2, `TD-TC-024669.step2.reversal.json` (selected fields, actual then expected):**

```jsonc
// actual - line 15
"CardDiscretionaryBlockData": "0732",
// expected
"CardDiscretionaryBlockData": "3207",  // INFO: the wire message sends AccountNumber '=' this value: 5560943096470838=0732; D-16: expiry as YYMM - the original's MMYY 0732 with month and year swapped (follow-on transaction, Section 10.1.8.2); I-12: Client to supply the value; recalculate the segment length when it is filled in.
```

<a id="d2"></a>

## Defect 2: Other negative tests that break a second rule besides the one under test

**Priority:** High · **Kind:** Test data defect · **Test cases:** 8 shown (103 in the run) · **Defect id:** D-09 (also in 27-11 (3 test cases))

<details><summary>All 103 test cases of the run with this defect (click to expand)</summary>

[TC-024607](#tc-024607), [TC-024608](#tc-024608), [TC-024609](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L13), [TC-024610](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L14), [TC-024617](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L20), [TC-024618](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L21), [TC-024628](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L30), [TC-024639](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L40), [TC-024640](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L41), [TC-024641](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L42), [TC-024642](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L43), [TC-024649](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L49), [TC-024650](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L50), [TC-024669](#tc-024669), [TC-024670](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L68), [TC-024671](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L69), [TC-024672](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L70), [TC-024679](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L76), [TC-024680](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L77), [TC-024699](#tc-024699), [TC-024700](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L95), [TC-024701](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L96), [TC-024702](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L97), [TC-024709](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L103), [TC-024710](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L104), [TC-024729](#tc-024729), [TC-024730](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L122), [TC-024731](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L123), [TC-024732](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L124), [TC-024737](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L129), [TC-024738](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L130), [TC-024759](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L148), [TC-024760](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L149), [TC-024761](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L150), [TC-024762](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L151), [TC-024769](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L157), [TC-024770](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L158), [TC-024781](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L168), [TC-024782](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L169), [TC-024783](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L170), [TC-024784](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L171), [TC-024788](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L175), [TC-024789](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L176), [TC-024796](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L181), [TC-024797](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L182), [TC-024798](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L183), [TC-024799](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L184), [TC-024803](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L188), [TC-024804](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L189), [TC-024811](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L195), [TC-024812](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L196), [TC-024821](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L204), [TC-024824](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L206), [TC-024825](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L207), [TC-024834](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L215), [TC-024837](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L217), [TC-024838](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L218), [TC-024847](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L226), [TC-024850](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L228), [TC-024851](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L229), [TC-024860](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L237), [TC-024863](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L239), [TC-024864](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L240), [TC-024872](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L248), [TC-024875](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L250), [TC-024876](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L251), [TC-024885](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L259), [TC-024888](#tc-024888), [TC-024889](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L262), [TC-024894](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L266), [TC-024896](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L267), [TC-024897](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L268), [TC-024898](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L269), [TC-024899](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L270), [TC-024901](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L272), [TC-024902](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L273), [TC-024906](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L277), [TC-024910](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L280), [TC-024911](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L281), [TC-024913](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L283), [TC-024919](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L287), [TC-024920](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L288), [TC-024922](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L290), [TC-024928](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L294), [TC-024929](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L295), [TC-024931](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L297), [TC-024937](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L301), [TC-024938](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L302), [TC-024940](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L304), [TC-024946](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L308), [TC-024947](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L309), [TC-024949](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L311), [TC-024954](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L315), [TC-024955](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L316), [TC-024957](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L318), [TC-024991](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L339), [TC-024994](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L341), [TC-024997](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L343), [TC-025000](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L345), [TC-025003](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L347), [TC-025020](#tc-025020), [TC-025021](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L359), [TC-025022](#tc-025022)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-024669](#tc-024669) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L67)) | `pending_sme` | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-024669.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024669.step1.purchase.json), [TD-TC-024669.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024669.step2.reversal.json) |
| [TC-024699](#tc-024699) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L94)) | `pending_sme` | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-024699.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024699.step1.purchase.json), [TD-TC-024699.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024699.step2.reversal.json) |
| [TC-024607](#tc-024607) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L11)) | `pending_sme` | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-024607.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024607.step1.purchase.json), [TD-TC-024607.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024607.step2.reversal.json) |
| [TC-024729](#tc-024729) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L121)) | `pending_sme` | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-024729.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024729.step1.purchase.json), [TD-TC-024729.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024729.step2.reversal.json) |
| [TC-025020](#tc-025020) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L358)) | `pending_sme` | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Merchandise Return Required field Sequence Number sent empty → declined | Required field Sequence Number sent empty | [TD-TC-025020.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-025020.json) |
| [TC-025022](#tc-025022) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L360)) | `pending_sme` | BUYPASS ATL105 Citi Proprietary SAMPLE Petroleum POS Magnetic Stripe Merchandise Return Required field Prompt Code omitted → declined | Required field Prompt Code omitted | [TD-TC-025022.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-025022.json) |
| [TC-024608](#tc-024608) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L12)) | `pending_sme` | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Terminal Identifier not matching the original -> declined | [TD-TC-024608.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024608.step1.purchase.json), [TD-TC-024608.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024608.step2.reversal.json) |
| [TC-024888](#tc-024888) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L261)) | `pending_sme` | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only, then Mail/Phone Purchase with Sequence Number different from the original → declined (to confirm) | Single rule broken: Mail/Phone Authorization Only -> Mail/Phone Purchase with Sequence Number not matching the original -> declined | [TD-TC-024888.step1.moto-auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024888.step1.moto-auth-only.json), [TD-TC-024888.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024888.step2.completion.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-024669 | 1 | [TD-TC-024669.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024669.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | `0050` | Prompt Code is not valid |
| TC-024669 | 2 | [TD-TC-024669.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024669.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | `8050` | Prompt Code is not valid |
| TC-024699 | 1 | [TD-TC-024699.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024699.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | `0050` | Prompt Code is not valid |
| TC-024699 | 2 | [TD-TC-024699.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024699.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | `8050` | Prompt Code is not valid |
| TC-024607 | 1 | [TD-TC-024607.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024607.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | `0050` | Prompt Code is not valid |
| TC-024607 | 2 | [TD-TC-024607.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024607.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | `8050` | Prompt Code is not valid |
| TC-024729 | 1 | [TD-TC-024729.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024729.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | `0050` | Prompt Code is not valid |
| TC-024729 | 1 | [TD-TC-024729.step1.purchase.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024729.step1.purchase.json#L27) → `Variable Information Data Segment` | `tables sent: 005, 031, 030, 032, 049` | The Credential on File indicators are missing |
| TC-024729 | 2 | [TD-TC-024729.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024729.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | `8050` | Prompt Code is not valid |
| TC-024729 | 2 | [TD-TC-024729.step2.reversal.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024729.step2.reversal.json#L27) → `Variable Information Data Segment` | `tables sent: 005, 031, 030, 032, 049` | The Credential on File indicators are missing |
| TC-025020 | 1 | [TD-TC-025020.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-025020.json#L10) → `Standard Message Data Segment → PromptCode` | `7050` | Prompt Code is not valid |
| TC-025020 | 1 | [TD-TC-025020.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-025020.json#L27) → `Variable Information Data Segment` | `tables sent: 005, 031` | Table 030 (POS Condition Code) is missing |
| TC-025020 | 1 | [TD-TC-025020.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-025020.json#L27) → `Variable Information Data Segment` | `tables sent: 005, 031` | The Credential on File indicators are missing |
| TC-025022 | 1 | [TD-TC-025022.json line 24](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-025022.json#L24) → `Variable Information Data Segment → VariableInformationSection[0]` | `021` | Table 005 value is not valid |
| TC-024608 | 1 | [TD-TC-024608.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024608.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | `0050` | Prompt Code is not valid |
| TC-024608 | 2 | [TD-TC-024608.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024608.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | `8050` | Prompt Code is not valid |
| TC-024888 | 1 | [TD-TC-024888.step1.moto-auth-only.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024888.step1.moto-auth-only.json#L10) → `Standard Message Data Segment → PromptCode` | `B050` | Prompt Code is not valid |

### Expected behavior

- A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '050' = see Appendix E.
- A value that meets: Transaction Type '8' = Purchase reversal; Card Type '050' = see Appendix E.
- Add Table 056 sub-table 09 (MasterCard MIT/CIT category).
- A value that meets: Transaction Type '7' = Merchandise return; Card Type '050' = see Appendix E.
- Add Table 030 (10 digits, values from Appendix Q) for the certified terminal.
- Add Table 032 sub-table 08 = 'C' (Credential on File); Table 049 sub-table 02 (Transaction Initiation Indicator 'C' or 'M'); Table 056 sub-table 09 (MasterCard MIT/CIT category).
- 021
- A value that meets: Transaction Type 'B' = Mail/Phone Authorization Only; Card Type '050' = see Appendix E.

### Why this is a defect

- '0050' has Card Type '050', not 020 (Credit).
- Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category).
- This step is a Credential on File transaction. Table 030 identifies the device class, presentation data, security condition and terminal type, and ATL105 requires it for all EMV and all Credential on File transactions.
- Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 032 sub-table 08 = 'C' (Credential on File); Table 049 sub-table 02 (Transaction Initiation Indicator 'C' or 'M'); Table 056 sub-table 09 (MasterCard MIT/CIT category).
- '021' has entry mode '02', which does not fit the MAGSTRIPE scenario (expected 90).

**BA explanation:** "A negative test must break exactly one rule, so that the decline can only come from that rule. These requests also break another ATL105 rule (missing Table 030 / Credential on File indicators, wrong segment length, entry mode that does not fit the scenario), so the cause of a decline cannot be told."

### Acceptance criteria

- Every field except the one under test is valid for the scenario; the other rule named in each finding is fixed.
- A regression check validates the whole request of each negative test except its deliberate field.

**Specification reference (ATL105, word for word):**

- Element 78 Prompt Code (Chapter 13), PDF p.400 (printed 13-60): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." ([ATL105 text line 23036](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L23036))
- Appendix G. Valid Transaction Type Codes, PDF p.545 (printed Appendix G-1): "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" ([ATL105 text line 29405](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L29405))
- Appendix E. Valid Card Type Codes, PDF p.521 (printed Appendix E-4): "020 Credit Credit" ([ATL105 text line 28502](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L28502))
- Appendix G. Valid Transaction Type Codes, PDF p.546 (printed Appendix G-2): "8 Purchase reversal Purchase reversal/void" ([ATL105 text line 29431](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L29431))
- Appendix I. Variable Information Data Layouts - POS Additional Information (Table 032), Sub Table 08, PDF p.575 (printed Appendix I-26): "It is merchant’s responsibility to send the indicator as Initial (“I”) or Subsequent Credential on File (“C”) from the terminal for all COF transactions (Authorization, Completion, Cancellation, Reversal etc.)." ([ATL105 text line 30662](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L30662))
- Appendix I. Variable Information Data Layouts - Merchant Supplementary Data (Table 049), Sub Table 02, PDF p.589 (printed Appendix I-40): "This field is required for all subsequent Credential on File transactions." ([ATL105 text line 31460](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L31460))
- Section 10.13.2.4.2 Stored Credential Use Cases, PDF p.144 (printed 10-65): "Table ID 56 (Stored Credentials Transaction Additional Data), Sub Table ID 09 (MIT/CIT category and subcategory data) used to indicate category and subcategory data for Cardholder initiated transaction (CIT) and Merchant initiated transactions (MIT) for MasterCard card type." ([ATL105 text line 6708](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L6708))
- Appendix J. Valid Point-of-Service Entry Mode Codes, PDF p.638 (printed Appendix J-1): "10 Credential on file" ([ATL105 text line 34760](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L34760))
- Appendix G. Valid Transaction Type Codes, PDF p.546 (printed Appendix G-2): "7 Merchandise return Merchandise return/refund" ([ATL105 text line 29430](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L29430))
- Appendix I. Variable Information Data Layouts - POS Condition Code (Table 030), PDF p.568 (printed Appendix I-19): "Required for all EMV transactions, all internet based transactions (Ex: Mobile Commerce, ecommerce and In App), and all Credential on File transactions." ([ATL105 text line 30379](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L30379))
- Appendix I. Variable Information Data Layouts - Point-of-Service Entry Mode Information (Table 005), PDF p.555 (printed Appendix I-6): "Point-of-Service Entry Mode Information" ([ATL105 text line 29811](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L29811))
- Appendix J. Valid Point-of-Service Entry Mode Codes, PDF p.638 (printed Appendix J-1): "02 Magnetic stripe read with partial track data" ([ATL105 text line 34754](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L34754))
- Appendix J. Valid Point-of-Service Entry Mode Codes, PDF p.639 (printed Appendix J-2): "1 PIN entry capability (including both EMV Contact and Contactless)" ([ATL105 text line 34804](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L34804))
- Appendix G. Valid Transaction Type Codes, PDF p.546 (printed Appendix G-2): "B Mail/Phone Authorization Only Mail/Telephone authorization only" ([ATL105 text line 29436](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L29436))

**Test data excerpt - [TC-024669](#tc-024669), step 1, `TD-TC-024669.step1.purchase.json` (selected fields, actual then expected):**

```jsonc
// actual - line 10
"PromptCode": {
// expected
"PromptCode": {  // D-09: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '050' = see Appendix E.
```

<a id="d3"></a>

## Defect 3: Totals Request does not match the transactions of the flow

**Priority:** High · **Kind:** Test data defect · **Test cases:** 2 shown (22 in the run) · **Defect id:** D-01 (also in 27-11 (28 test cases))

<details><summary>All 22 test cases of the run with this defect (click to expand)</summary>

[TC-024818](#tc-024818), [TC-024819](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L203), [TC-024831](#tc-024831), [TC-024832](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L214), [TC-024844](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L224), [TC-024845](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L225), [TC-024857](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L235), [TC-024858](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L236), [TC-024870](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L246), [TC-024871](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L247), [TC-024882](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L257), [TC-024883](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L258), [TC-024891](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L264), [TC-024892](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L265), [TC-024904](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L275), [TC-024905](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L276), [TC-024914](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L284), [TC-024923](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L291), [TC-024932](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L298), [TC-024941](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L305), [TC-024950](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L312), [TC-024958](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L319)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-024818](#tc-024818) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L202)) | `pending_sme` | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-024818.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024818.step1.auth-only.json), [TD-TC-024818.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024818.step2.completion.json), [TD-TC-024818.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024818.step3.totals.json) |
| [TC-024831](#tc-024831) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L213)) | `pending_sme` | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-024831.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024831.step1.auth-only.json), [TD-TC-024831.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024831.step2.completion.json), [TD-TC-024831.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024831.step3.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-024818 | 3 | [TD-TC-024818.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024818.step3.totals.json#L5) → `Totals Data Segment` | `count 00001, amount 00000000, grand total 00000000` | The totals do not match the transactions of the flow |
| TC-024831 | 3 | [TD-TC-024831.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024831.step3.totals.json#L5) → `Totals Data Segment` | `count 00001, amount 00000000, grand total 00000000` | The totals do not match the transactions of the flow |

### Expected behavior

- Count 00001, amount 00001500, grand total 00001500

### Why this is a defect

- Section 9.2 counts each approved transaction into its card bucket: step 1 auth only $15.00: Authorization Only - AO bucket, not in the grand total; step 2 completion $15.00: count +1, amount +$15.00. Card Type Total Amount should be 00001500 ($15.00), the file has 00000000; Grand Total should be 00001500, the file has 00000000.

**BA explanation:** "The totals at the end of the flow must add up the approved transactions of the same test (Section 9.2). The files send counts and amounts that do not match the steps, so a totals test cannot pass for the right reason."

### Acceptance criteria

- Card bucket count/amount and Grand Total are computed from the approved steps of the flow; an Authorization Only goes to the AO bucket; a bucket with net count 0 is not sent.

**Specification reference (ATL105, word for word):**

- Section 9.2 Local Totals, PDF p.72 (printed 9-8): "A Purchase/Capture increases the count and dollar amount of the corresponding category as well as the grand total." ([ATL105 text line 3729](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L3729))
- Section 9.2 Local Totals, PDF p.72 (printed 9-8): "A Reversal decreases the count and dollar amount of the corresponding category as well as the grand total." ([ATL105 text line 3731](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L3731))
- Section 9.2 Local Totals, PDF p.72 (printed 9-8): "A Merchandise Return increases the count and decreases the dollar amount for the corresponding category as well as the grand total." ([ATL105 text line 3733](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L3733))
- Section 9.2 Local Totals, PDF p.72 (printed 9-8): "The grand total includes all transactions except the non-financial transactions grouped in the following categories: • AO—Authorization only" ([ATL105 text line 3719](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L3719))
- Section 12.6 Totals Data Segment, PDF p.237 (printed 12-20): "Field Nos. 15–17 are sent up to a maximum of 18 times—once for each of the following card types—in the order shown and only when data occurs for a card type." ([ATL105 text line 13692](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L13692))

**Test data excerpt - [TC-024818](#tc-024818), step 3, `TD-TC-024818.step3.totals.json` (selected fields, actual then expected):**

```jsonc
// actual - line 5
"Totals Data Segment": {
// expected
"Totals Data Segment": {  // I-05: Use the versions of the certified device that runs the test.; D-01: Count 00001, amount 00001500, grand total 00001500; S-02: Confirm with BUYPASS whether the AO bucket is sent after the authorization is completed.
```

<a id="d4"></a>

## Defect 4: The Terminal Identifier is a generated placeholder, yet the test cases are marked ready

**Priority:** High · **Kind:** Awaiting client input / run-time value · **Test cases:** 15 shown (372 in the run) · **Defect id:** I-01 (also in 27-11 (838 test cases))

<details><summary>All 372 test cases of the run with this defect (click to expand)</summary>

[TC-024596](#tc-024596), [TC-024597](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L2), [TC-024598](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L3), [TC-024599](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L4), [TC-024600](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L5), [TC-024601](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L6), [TC-024603](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L7), [TC-024604](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L8), [TC-024605](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L9), [TC-024606](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L10), [TC-024607](#tc-024607), [TC-024608](#tc-024608), [TC-024609](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L13), [TC-024610](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L14), [TC-024611](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L15), [TC-024613](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L16), [TC-024614](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L17), [TC-024615](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L18), [TC-024616](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L19), [TC-024617](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L20), [TC-024618](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L21), [TC-024619](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L22), [TC-024620](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L23), [TC-024621](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L24), [TC-024622](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L25), [TC-024623](#tc-024623), [TC-024624](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L27), [TC-024625](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L28), [TC-024627](#tc-024627), [TC-024628](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L30), [TC-024629](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L31), [TC-024630](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L32), [TC-024631](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L33), [TC-024632](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L34), [TC-024633](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L35), [TC-024635](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L36), [TC-024636](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L37), [TC-024637](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L38), [TC-024638](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L39), [TC-024639](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L40), [TC-024640](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L41), [TC-024641](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L42), [TC-024642](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L43), [TC-024643](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L44), [TC-024645](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L45), [TC-024646](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L46), [TC-024647](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L47), [TC-024648](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L48), [TC-024649](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L49), [TC-024650](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L50), [TC-024651](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L51), [TC-024652](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L52), [TC-024653](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L53), [TC-024654](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L54), [TC-024655](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L55), [TC-024656](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L56), [TC-024657](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L57), [TC-024659](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L58), [TC-024660](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L59), [TC-024661](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L60), [TC-024662](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L61), [TC-024663](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L62), [TC-024665](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L63), [TC-024666](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L64), [TC-024667](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L65), [TC-024668](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L66), [TC-024669](#tc-024669), [TC-024670](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L68), [TC-024671](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L69), [TC-024672](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L70), [TC-024673](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L71), [TC-024675](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L72), [TC-024676](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L73), [TC-024677](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L74), [TC-024678](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L75), [TC-024679](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L76), [TC-024680](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L77), [TC-024681](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L78), [TC-024682](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L79), [TC-024683](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L80), [TC-024684](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L81), [TC-024685](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L82), [TC-024686](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L83), [TC-024687](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L84), [TC-024689](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L85), [TC-024690](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L86), [TC-024691](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L87), [TC-024692](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L88), [TC-024693](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L89), [TC-024695](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L90), [TC-024696](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L91), [TC-024697](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L92), [TC-024698](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L93), [TC-024699](#tc-024699), [TC-024700](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L95), [TC-024701](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L96), [TC-024702](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L97), [TC-024703](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L98), [TC-024705](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L99), [TC-024706](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L100), [TC-024707](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L101), [TC-024708](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L102), [TC-024709](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L103), [TC-024710](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L104), [TC-024711](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L105), [TC-024712](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L106), [TC-024713](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L107), [TC-024714](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L108), [TC-024715](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L109), [TC-024716](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L110), [TC-024717](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L111), [TC-024719](#tc-024719), [TC-024720](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L113), [TC-024721](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L114), [TC-024722](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L115), [TC-024723](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L116), [TC-024725](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L117), [TC-024726](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L118), [TC-024727](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L119), [TC-024728](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L120), [TC-024729](#tc-024729), [TC-024730](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L122), [TC-024731](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L123), [TC-024732](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L124), [TC-024733](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L125), [TC-024734](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L126), [TC-024735](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L127), [TC-024736](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L128), [TC-024737](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L129), [TC-024738](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L130), [TC-024739](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L131), [TC-024740](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L132), [TC-024741](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L133), [TC-024742](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L134), [TC-024743](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L135), [TC-024744](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L136), [TC-024745](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L137), [TC-024748](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L138), [TC-024749](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L139), [TC-024750](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L140), [TC-024751](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L141), [TC-024752](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L142), [TC-024753](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L143), [TC-024755](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L144), [TC-024756](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L145), [TC-024757](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L146), [TC-024758](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L147), [TC-024759](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L148), [TC-024760](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L149), [TC-024761](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L150), [TC-024762](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L151), [TC-024763](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L152), [TC-024765](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L153), [TC-024766](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L154), [TC-024767](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L155), [TC-024768](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L156), [TC-024769](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L157), [TC-024770](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L158), [TC-024771](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L159), [TC-024772](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L160), [TC-024773](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L161), [TC-024774](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L162), [TC-024775](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L163), [TC-024776](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L164), [TC-024777](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L165), [TC-024779](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L166), [TC-024780](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L167), [TC-024781](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L168), [TC-024782](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L169), [TC-024783](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L170), [TC-024784](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L171), [TC-024785](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L172), [TC-024786](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L173), [TC-024787](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L174), [TC-024788](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L175), [TC-024789](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L176), [TC-024790](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L177), [TC-024791](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L178), [TC-024792](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L179), [TC-024795](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L180), [TC-024796](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L181), [TC-024797](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L182), [TC-024798](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L183), [TC-024799](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L184), [TC-024800](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L185), [TC-024801](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L186), [TC-024802](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L187), [TC-024803](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L188), [TC-024804](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L189), [TC-024805](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L190), [TC-024806](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L191), [TC-024807](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L192), [TC-024809](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L193), [TC-024810](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L194), [TC-024811](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L195), [TC-024812](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L196), [TC-024813](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L197), [TC-024814](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L198), [TC-024815](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L199), [TC-024816](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L200), [TC-024817](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L201), [TC-024818](#tc-024818), [TC-024819](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L203), [TC-024821](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L204), [TC-024823](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L205), [TC-024824](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L206), [TC-024825](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L207), [TC-024826](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L208), [TC-024827](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L209), [TC-024828](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L210), [TC-024829](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L211), [TC-024830](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L212), [TC-024831](#tc-024831), [TC-024832](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L214), [TC-024834](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L215), [TC-024836](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L216), [TC-024837](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L217), [TC-024838](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L218), [TC-024839](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L219), [TC-024840](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L220), [TC-024841](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L221), [TC-024842](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L222), [TC-024843](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L223), [TC-024844](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L224), [TC-024845](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L225), [TC-024847](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L226), [TC-024849](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L227), [TC-024850](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L228), [TC-024851](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L229), [TC-024852](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L230), [TC-024853](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L231), [TC-024854](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L232), [TC-024855](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L233), [TC-024856](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L234), [TC-024857](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L235), [TC-024858](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L236), [TC-024860](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L237), [TC-024862](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L238), [TC-024863](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L239), [TC-024864](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L240), [TC-024865](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L241), [TC-024866](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L242), [TC-024867](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L243), [TC-024868](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L244), [TC-024869](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L245), [TC-024870](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L246), [TC-024871](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L247), [TC-024872](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L248), [TC-024874](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L249), [TC-024875](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L250) and 122 more - every one is in [Defects_in_the_run.csv](Defects_in_the_run.csv)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-024669](#tc-024669) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L67)) | `pending_sme` | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-024669.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024669.step1.purchase.json), [TD-TC-024669.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024669.step2.reversal.json) |
| [TC-024699](#tc-024699) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L94)) | `pending_sme` | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-024699.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024699.step1.purchase.json), [TD-TC-024699.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024699.step2.reversal.json) |
| [TC-024607](#tc-024607) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L11)) | `pending_sme` | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-024607.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024607.step1.purchase.json), [TD-TC-024607.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024607.step2.reversal.json) |
| [TC-024729](#tc-024729) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L121)) | `pending_sme` | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-024729.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024729.step1.purchase.json), [TD-TC-024729.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024729.step2.reversal.json) |
| [TC-025020](#tc-025020) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L358)) | `pending_sme` | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Merchandise Return Required field Sequence Number sent empty → declined | Required field Sequence Number sent empty | [TD-TC-025020.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-025020.json) |
| [TC-025022](#tc-025022) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L360)) | `pending_sme` | BUYPASS ATL105 Citi Proprietary SAMPLE Petroleum POS Magnetic Stripe Merchandise Return Required field Prompt Code omitted → declined | Required field Prompt Code omitted | [TD-TC-025022.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-025022.json) |
| [TC-024818](#tc-024818) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L202)) | `pending_sme` | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-024818.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024818.step1.auth-only.json), [TD-TC-024818.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024818.step2.completion.json), [TD-TC-024818.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024818.step3.totals.json) |
| [TC-024831](#tc-024831) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L213)) | `pending_sme` | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-024831.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024831.step1.auth-only.json), [TD-TC-024831.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024831.step2.completion.json), [TD-TC-024831.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024831.step3.totals.json) |
| [TC-024596](#tc-024596) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L1)) | `pending_sme` | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved | Happy path: Purchase/Capture (returns Universal Unique Identifier) -> Purchase Reversal sending Table 029 Universal Unique Identifier | [TD-TC-024596.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024596.step1.purchase.json), [TD-TC-024596.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024596.step2.reversal.json) |
| [TC-024623](#tc-024623) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L26)) | `pending_sme` | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture approved -> Totals Request | [TD-TC-024623.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024623.step1.purchase.json), [TD-TC-024623.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024623.step2.totals.json) |
| [TC-024627](#tc-024627) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L29)) | `pending_sme` | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → approved | Happy path: Cancellation as described on p.85 (support to confirm) | [TD-TC-024627.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024627.json) |
| [TC-024719](#tc-024719) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L112)) | `pending_sme` | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved | Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information | [TD-TC-024719.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024719.json) |
| + 3 more: [TC-024608](#tc-024608), [TC-024888](#tc-024888), [TC-024915](#tc-024915) | | | | |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-024669 | - | [TD-TC-024669.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024669.step1.purchase.json#L9), [TD-TC-024669.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024669.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-024699 | - | [TD-TC-024699.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024699.step1.purchase.json#L9), [TD-TC-024699.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024699.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-024607 | - | [TD-TC-024607.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024607.step1.purchase.json#L9), [TD-TC-024607.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024607.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-024729 | - | [TD-TC-024729.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024729.step1.purchase.json#L9), [TD-TC-024729.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024729.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-025020 | - | [TD-TC-025020.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-025020.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-025022 | - | [TD-TC-025022.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-025022.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `KC47645707001` | The Terminal Identifier is a placeholder |
| TC-024818 | - | [TD-TC-024818.step1.auth-only.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024818.step1.auth-only.json#L9), [TD-TC-024818.step2.completion.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024818.step2.completion.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-024831 | - | [TD-TC-024831.step1.auth-only.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024831.step1.auth-only.json#L9), [TD-TC-024831.step2.completion.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024831.step2.completion.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-024596 | - | [TD-TC-024596.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024596.step1.purchase.json#L9), [TD-TC-024596.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024596.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-024623 | - | [TD-TC-024623.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024623.step1.purchase.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-024627 | - | [TD-TC-024627.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024627.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-024719 | - | [TD-TC-024719.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024719.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-024608 | - | [TD-TC-024608.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024608.step1.purchase.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-024888 | - | [TD-TC-024888.step1.moto-auth-only.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024888.step1.moto-auth-only.json#L9), [TD-TC-024888.step2.completion.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024888.step2.completion.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-024915 | - | [TD-TC-024915.step1.return.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024915.step1.return.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |

### Expected behavior

- Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier.

### Why it matters

- The test case flags the merchant as a placeholder (MERCHANT_PLACEHOLDER), so 'JX41894821001' was generated, not assigned by BUYPASS. Its State Code (positions 3-4) '41' = Oregon (OR), United States.
- The test case flags the merchant as a placeholder (MERCHANT_PLACEHOLDER), so 'KC47645707001' was generated, not assigned by BUYPASS. Its State Code (positions 3-4) '47' = Tennessee (TN), United States.

**BA explanation:** "Every request uses a made-up terminal. BUYPASS only accepts terminals it has set up, so these tests cannot run until the real Terminal ID is supplied - and they should not be 'ready' until then."

### Acceptance criteria

- Client / BUYPASS supply the real Terminal Identifier of the merchant's terminal; every step uses it and the Segment 100 length is recalculated.
- A test case with a placeholder terminal has a status other than 'ready'.
- A regression check flags 'ready' test cases whose merchant is a placeholder.

**Specification reference (ATL105, word for word):**

- Element 102 Terminal Identifier (Chapter 13), PDF p.417 (printed 13-77): "The Terminal Identifier must be assigned by and set up at BUYPASS." ([ATL105 text line 23795](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L23795))
- Element 102 Terminal Identifier (Chapter 13), PDF p.417 (printed 13-77): "State Code (Pos. Nos. 3–4) Any valid 2-character State Code (ANSI® Code)." ([ATL105 text line 23816](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L23816))
- Appendix D. Valid State Codes, PDF p.515 (printed Appendix D-2): "Oregon OR 41" ([ATL105 text line 28244](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L28244))
- Appendix D. Valid State Codes, PDF p.516 (printed Appendix D-3): "Tennessee TN 47" ([ATL105 text line 28264](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L28264))

**Test data excerpt - [TC-024669](#tc-024669), step 1, `TD-TC-024669.step1.purchase.json` (selected fields, actual then expected):**

```jsonc
// actual - line 7
"SegmentLength": "072",
// expected
"SegmentLength": "072",  // I-01: recalculate: 059 + length of the real Terminal Identifier
// actual - line 9
"TerminalIdentifier": "JX41894821001",
// expected
"TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
```

<a id="d5"></a>

## Defect 5: Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)

**Priority:** High · **Kind:** Test data defect · **Test cases:** 7 shown (269 in the run) · **Defect id:** D-11 (also in 27-11 (11 test cases))

<details><summary>All 269 test cases of the run with this defect (click to expand)</summary>

[TC-024596](#tc-024596), [TC-024597](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L2), [TC-024598](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L3), [TC-024599](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L4), [TC-024600](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L5), [TC-024601](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L6), [TC-024603](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L7), [TC-024604](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L8), [TC-024605](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L9), [TC-024606](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L10), [TC-024611](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L15), [TC-024613](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L16), [TC-024614](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L17), [TC-024615](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L18), [TC-024616](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L19), [TC-024619](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L22), [TC-024620](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L23), [TC-024621](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L24), [TC-024622](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L25), [TC-024623](#tc-024623), [TC-024624](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L27), [TC-024625](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L28), [TC-024627](#tc-024627), [TC-024629](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L31), [TC-024630](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L32), [TC-024631](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L33), [TC-024632](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L34), [TC-024633](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L35), [TC-024635](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L36), [TC-024636](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L37), [TC-024637](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L38), [TC-024638](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L39), [TC-024643](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L44), [TC-024645](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L45), [TC-024646](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L46), [TC-024647](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L47), [TC-024648](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L48), [TC-024651](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L51), [TC-024652](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L52), [TC-024653](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L53), [TC-024654](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L54), [TC-024655](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L55), [TC-024656](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L56), [TC-024657](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L57), [TC-024659](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L58), [TC-024660](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L59), [TC-024661](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L60), [TC-024662](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L61), [TC-024663](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L62), [TC-024665](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L63), [TC-024666](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L64), [TC-024667](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L65), [TC-024668](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L66), [TC-024673](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L71), [TC-024675](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L72), [TC-024676](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L73), [TC-024677](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L74), [TC-024678](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L75), [TC-024681](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L78), [TC-024682](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L79), [TC-024683](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L80), [TC-024684](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L81), [TC-024685](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L82), [TC-024686](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L83), [TC-024687](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L84), [TC-024689](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L85), [TC-024690](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L86), [TC-024691](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L87), [TC-024692](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L88), [TC-024693](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L89), [TC-024695](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L90), [TC-024696](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L91), [TC-024697](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L92), [TC-024698](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L93), [TC-024703](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L98), [TC-024705](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L99), [TC-024706](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L100), [TC-024707](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L101), [TC-024708](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L102), [TC-024711](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L105), [TC-024712](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L106), [TC-024713](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L107), [TC-024714](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L108), [TC-024715](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L109), [TC-024716](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L110), [TC-024717](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L111), [TC-024719](#tc-024719), [TC-024720](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L113), [TC-024721](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L114), [TC-024722](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L115), [TC-024723](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L116), [TC-024725](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L117), [TC-024726](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L118), [TC-024727](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L119), [TC-024728](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L120), [TC-024733](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L125), [TC-024734](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L126), [TC-024735](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L127), [TC-024736](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L128), [TC-024739](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L131), [TC-024740](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L132), [TC-024741](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L133), [TC-024742](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L134), [TC-024743](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L135), [TC-024744](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L136), [TC-024745](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L137), [TC-024748](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L138), [TC-024749](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L139), [TC-024750](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L140), [TC-024751](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L141), [TC-024752](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L142), [TC-024753](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L143), [TC-024755](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L144), [TC-024756](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L145), [TC-024757](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L146), [TC-024758](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L147), [TC-024763](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L152), [TC-024765](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L153), [TC-024766](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L154), [TC-024767](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L155), [TC-024768](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L156), [TC-024771](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L159), [TC-024772](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L160), [TC-024773](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L161), [TC-024774](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L162), [TC-024775](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L163), [TC-024776](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L164), [TC-024777](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L165), [TC-024779](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L166), [TC-024780](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L167), [TC-024785](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L172), [TC-024786](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L173), [TC-024787](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L174), [TC-024790](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L177), [TC-024791](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L178), [TC-024792](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L179), [TC-024795](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L180), [TC-024800](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L185), [TC-024801](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L186), [TC-024802](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L187), [TC-024805](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L190), [TC-024806](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L191), [TC-024807](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L192), [TC-024809](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L193), [TC-024810](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L194), [TC-024813](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L197), [TC-024814](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L198), [TC-024815](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L199), [TC-024816](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L200), [TC-024817](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L201), [TC-024818](#tc-024818), [TC-024819](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L203), [TC-024823](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L205), [TC-024826](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L208), [TC-024827](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L209), [TC-024828](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L210), [TC-024829](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L211), [TC-024830](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L212), [TC-024831](#tc-024831), [TC-024832](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L214), [TC-024836](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L216), [TC-024839](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L219), [TC-024840](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L220), [TC-024841](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L221), [TC-024842](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L222), [TC-024843](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L223), [TC-024844](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L224), [TC-024845](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L225), [TC-024849](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L227), [TC-024852](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L230), [TC-024853](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L231), [TC-024854](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L232), [TC-024855](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L233), [TC-024856](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L234), [TC-024857](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L235), [TC-024858](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L236), [TC-024862](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L238), [TC-024865](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L241), [TC-024866](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L242), [TC-024867](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L243), [TC-024868](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L244), [TC-024869](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L245), [TC-024870](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L246), [TC-024871](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L247), [TC-024874](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L249), [TC-024877](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L252), [TC-024878](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L253), [TC-024879](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L254), [TC-024880](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L255), [TC-024881](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L256), [TC-024882](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L257), [TC-024883](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L258), [TC-024887](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L260), [TC-024890](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L263), [TC-024891](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L264), [TC-024892](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L265), [TC-024900](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L271), [TC-024903](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L274), [TC-024904](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L275), [TC-024905](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L276), [TC-024908](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L278), [TC-024909](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L279), [TC-024912](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L282), [TC-024914](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L284), [TC-024915](#tc-024915), [TC-024918](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L286), [TC-024921](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L289), [TC-024923](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L291), [TC-024924](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L292), [TC-024927](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L293), [TC-024930](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L296), [TC-024932](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L298), [TC-024933](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L299), [TC-024936](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L300), [TC-024939](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L303), [TC-024941](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L305), [TC-024942](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L306), [TC-024945](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L307), [TC-024948](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L310), [TC-024950](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L312), [TC-024951](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L313), [TC-024953](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L314), [TC-024956](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L317), [TC-024958](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L319), [TC-024959](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L320), [TC-024962](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L321), [TC-024963](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L322), [TC-024966](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L323), [TC-024967](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L324), [TC-024970](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L325), [TC-024971](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L326), [TC-024974](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L327), [TC-024975](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L328), [TC-024978](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L329), [TC-024979](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L330), [TC-024981](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L331), [TC-024982](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L332), [TC-024985](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L333), [TC-024986](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L334), [TC-024987](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L335), [TC-024988](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L336), [TC-024989](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L337), [TC-024990](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L338), [TC-024993](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L340), [TC-024996](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L342), [TC-024999](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L344), [TC-025002](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L346), [TC-025005](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L348), [TC-025007](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L349), [TC-025009](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L350) and 19 more - every one is in [Defects_in_the_run.csv](Defects_in_the_run.csv)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-024818](#tc-024818) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L202)) | `pending_sme` | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-024818.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024818.step1.auth-only.json), [TD-TC-024818.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024818.step2.completion.json), [TD-TC-024818.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024818.step3.totals.json) |
| [TC-024831](#tc-024831) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L213)) | `pending_sme` | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-024831.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024831.step1.auth-only.json), [TD-TC-024831.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024831.step2.completion.json), [TD-TC-024831.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024831.step3.totals.json) |
| [TC-024596](#tc-024596) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L1)) | `pending_sme` | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved | Happy path: Purchase/Capture (returns Universal Unique Identifier) -> Purchase Reversal sending Table 029 Universal Unique Identifier | [TD-TC-024596.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024596.step1.purchase.json), [TD-TC-024596.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024596.step2.reversal.json) |
| [TC-024623](#tc-024623) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L26)) | `pending_sme` | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture approved -> Totals Request | [TD-TC-024623.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024623.step1.purchase.json), [TD-TC-024623.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024623.step2.totals.json) |
| [TC-024627](#tc-024627) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L29)) | `pending_sme` | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → approved | Happy path: Cancellation as described on p.85 (support to confirm) | [TD-TC-024627.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024627.json) |
| [TC-024719](#tc-024719) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L112)) | `pending_sme` | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved | Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information | [TD-TC-024719.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024719.json) |
| [TC-024915](#tc-024915) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L285)) | `pending_sme` | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return approved -> Totals Request | [TD-TC-024915.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024915.step1.return.json), [TD-TC-024915.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024915.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-024818 | 1 | [TD-TC-024818.step1.auth-only.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024818.step1.auth-only.json#L10) → `Standard Message Data Segment → PromptCode` | `3050` | Prompt Code is not valid |
| TC-024818 | 2 | [TD-TC-024818.step2.completion.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024818.step2.completion.json#L10) → `Standard Message Data Segment → PromptCode` | `0050` | Prompt Code is not valid |
| TC-024818 | 3 | [TD-TC-024818.step3.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024818.step3.totals.json#L20) → `Totals Data Segment → CardLabel` | `PR  ` | Card Label (Totals) is not valid |
| TC-024831 | 1 | [TD-TC-024831.step1.auth-only.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024831.step1.auth-only.json#L10) → `Standard Message Data Segment → PromptCode` | `3050` | Prompt Code is not valid |
| TC-024831 | 2 | [TD-TC-024831.step2.completion.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024831.step2.completion.json#L10) → `Standard Message Data Segment → PromptCode` | `0050` | Prompt Code is not valid |
| TC-024831 | 3 | [TD-TC-024831.step3.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024831.step3.totals.json#L20) → `Totals Data Segment → CardLabel` | `PR  ` | Card Label (Totals) is not valid |
| TC-024596 | 1 | [TD-TC-024596.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024596.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | `0050` | Prompt Code is not valid |
| TC-024596 | 2 | [TD-TC-024596.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024596.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | `8050` | Prompt Code is not valid |
| TC-024623 | 1 | [TD-TC-024623.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024623.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | `0050` | Prompt Code is not valid |
| TC-024623 | 2 | [TD-TC-024623.step2.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024623.step2.totals.json#L20) → `Totals Data Segment → CardLabel` | `PR  ` | Card Label (Totals) is not valid |
| TC-024627 | 1 | [TD-TC-024627.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024627.json#L10) → `Standard Message Data Segment → PromptCode` | `S050` | Prompt Code is not valid |
| TC-024627 | 1 | [TD-TC-024627.json line 23](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024627.json#L23) → `Standard Message Data Segment → ApprovalNumber` | `(empty)` | Approval Number is empty |
| TC-024719 | 1 | [TD-TC-024719.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024719.json#L10) → `Standard Message Data Segment → PromptCode` | `0050` | Prompt Code is not valid |
| TC-024719 | 1 | [TD-TC-024719.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024719.json#L27) → `Variable Information Data Segment` | `tables sent: 005, 031, 030, 032, 049` | The Credential on File indicators are missing |
| TC-024915 | 1 | [TD-TC-024915.step1.return.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024915.step1.return.json#L10) → `Standard Message Data Segment → PromptCode` | `7050` | Prompt Code is not valid |
| TC-024915 | 2 | [TD-TC-024915.step2.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024915.step2.totals.json#L20) → `Totals Data Segment → CardLabel` | `PR  ` | Card Label (Totals) is not valid |

### Expected behavior

- A value that meets: Transaction Type '3' = POS Authorization Only; Card Type '050' = see Appendix E.
- A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '050' = see Appendix E.
- A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.
- A value that meets: Transaction Type '8' = Purchase reversal; Card Type '050' = see Appendix E.
- A value that meets: Transaction Type 'S' = Cancellation; Card Type '050' = see Appendix E.
- Populate Approval Number.
- Add Table 056 sub-table 09 (MasterCard MIT/CIT category).
- A value that meets: Transaction Type '7' = Merchandise return; Card Type '050' = see Appendix E.

### Why this is a defect

- '3050' has Card Type '050', not 020 (Credit).
- 'PR  ' is not the CC bucket of a MasterCard Credit card.
- The field is empty, but the Approval Number is required on a cancellation.
- Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category).

### Acceptance criteria

- Correct the value as stated in the finding.

**Specification reference (ATL105, word for word):**

- Element 78 Prompt Code (Chapter 13), PDF p.400 (printed 13-60): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." ([ATL105 text line 23036](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L23036))
- Appendix G. Valid Transaction Type Codes, PDF p.545 (printed Appendix G-1): "3 POS Authorization Only Point-of-sale authorization only (no draft capture)" ([ATL105 text line 29411](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L29411))
- Appendix E. Valid Card Type Codes, PDF p.521 (printed Appendix E-4): "020 Credit Credit" ([ATL105 text line 28502](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L28502))
- Appendix G. Valid Transaction Type Codes, PDF p.545 (printed Appendix G-1): "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" ([ATL105 text line 29405](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L29405))
- Element 13 Card Label (Chapter 13), PDF p.372 (printed 13-32): "Fixed length of four alphanumeric characters; left-aligned and space-filled" ([ATL105 text line 21792](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L21792))
- Section 12.6 Totals Data Segment, PDF p.237 (printed 12-20): "Field Nos. 15–17 are sent up to a maximum of 18 times—once for each of the following card types—in the order shown and only when data occurs for a card type." ([ATL105 text line 13692](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L13692))
- Appendix G. Valid Transaction Type Codes, PDF p.546 (printed Appendix G-2): "8 Purchase reversal Purchase reversal/void" ([ATL105 text line 29431](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L29431))
- Appendix G. Valid Transaction Type Codes, PDF p.546 (printed Appendix G-2): "S Cancellation Cancels a stored value card, credit Authorization Only transaction, and debit Authorization Only transaction." ([ATL105 text line 29448](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L29448))
- Section 10.1.2.2 Authorization Only Reversal Transaction, PDF p.85 (printed 10-6): "Element No. 5 (Approval Number)—present in the original transaction—must be present and identical in the Authorization Only Reversal transaction." ([ATL105 text line 4184](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L4184))
- Element 5 Approval Number (Chapter 13), PDF p.368 (printed 13-28): "Fixed length of six alphanumeric characters; space-filled" ([ATL105 text line 21567](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L21567))
- Appendix I. Variable Information Data Layouts - POS Additional Information (Table 032), Sub Table 08, PDF p.575 (printed Appendix I-26): "It is merchant’s responsibility to send the indicator as Initial (“I”) or Subsequent Credential on File (“C”) from the terminal for all COF transactions (Authorization, Completion, Cancellation, Reversal etc.)." ([ATL105 text line 30662](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L30662))
- Appendix I. Variable Information Data Layouts - Merchant Supplementary Data (Table 049), Sub Table 02, PDF p.589 (printed Appendix I-40): "This field is required for all subsequent Credential on File transactions." ([ATL105 text line 31460](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L31460))
- Section 10.13.2.4.2 Stored Credential Use Cases, PDF p.144 (printed 10-65): "Table ID 56 (Stored Credentials Transaction Additional Data), Sub Table ID 09 (MIT/CIT category and subcategory data) used to indicate category and subcategory data for Cardholder initiated transaction (CIT) and Merchant initiated transactions (MIT) for MasterCard card type." ([ATL105 text line 6708](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L6708))
- Appendix J. Valid Point-of-Service Entry Mode Codes, PDF p.638 (printed Appendix J-1): "10 Credential on file" ([ATL105 text line 34760](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L34760))
- Appendix G. Valid Transaction Type Codes, PDF p.546 (printed Appendix G-2): "7 Merchandise return Merchandise return/refund" ([ATL105 text line 29430](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L29430))

**Test data excerpt - [TC-024818](#tc-024818), step 1, `TD-TC-024818.step1.auth-only.json` (selected fields, actual then expected):**

```jsonc
// actual - line 10
"PromptCode": {
// expected
"PromptCode": {  // D-11: A value that meets: Transaction Type '3' = POS Authorization Only; Card Type '050' = see Appendix E.
```

<a id="d6"></a>

## Defect 6: 'Different terminal' negative tests use a terminal BUYPASS does not know

**Priority:** Medium · **Kind:** To confirm with BUYPASS / SME · **Test cases:** 1 shown (31 in the run) · **Defect id:** C-07 (also in 27-11 (49 test cases))

<details><summary>All 31 test cases of the run with this defect (click to expand)</summary>

[TC-024608](#tc-024608), [TC-024610](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L14), [TC-024640](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L41), [TC-024642](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L43), [TC-024670](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L68), [TC-024672](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L70), [TC-024700](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L95), [TC-024702](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L97), [TC-024730](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L122), [TC-024732](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L124), [TC-024760](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L149), [TC-024762](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L151), [TC-024782](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L169), [TC-024784](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L171), [TC-024797](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L182), [TC-024799](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L184), [TC-024812](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L196), [TC-024825](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L207), [TC-024838](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L218), [TC-024851](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L229), [TC-024864](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L240), [TC-024876](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L251), [TC-024889](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L262), [TC-024902](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L273), [TC-024911](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L281), [TC-024920](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L288), [TC-024929](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L295), [TC-024938](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L302), [TC-024947](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L309), [TC-024955](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L316), [TC-025021](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L359)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-024608](#tc-024608) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L12)) | `pending_sme` | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Terminal Identifier not matching the original -> declined | [TD-TC-024608.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024608.step1.purchase.json), [TD-TC-024608.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024608.step2.reversal.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-024608 | 2 | [TD-TC-024608.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024608.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821002` | The 'different terminal' is a generated value not set up at BUYPASS |

### Expected behavior

- Use a second real terminal of the same merchant.

### Why it matters

- Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule.

**BA explanation:** "To prove that a follow-on from another device is declined, the other device must be a real terminal of the same merchant. With a made-up terminal the decline only proves that unknown terminals are rejected."

### Acceptance criteria

- The follow-on step uses a second real Terminal Identifier of the same merchant, assigned by BUYPASS.

**Specification reference (ATL105, word for word):**

- Element 102 Terminal Identifier (Chapter 13), PDF p.417 (printed 13-77): "The Terminal Identifier must be assigned by and set up at BUYPASS." ([ATL105 text line 23795](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L23795))
- Section 2.3.1 Time-out by Customer's Host/Controller/POS System, PDF p.40 (printed 2-5): "A TOR must be sent from the same device as the original financial transaction request that resulted in the TOR." ([ATL105 text line 2181](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L2181))

**Test data excerpt - [TC-024608](#tc-024608), step 2, `TD-TC-024608.step2.reversal.json` (selected fields, actual then expected):**

```jsonc
// actual - line 7
"SegmentLength": "078",
// expected
"SegmentLength": "078",  // C-07: recalculate: 065 + length of the real Terminal Identifier
// actual - line 9
"TerminalIdentifier": "JX41894821002",
// expected
"TerminalIdentifier": "<second Terminal Identifier of the same merchant, assigned by BUYPASS>",  // N-01: different from step 1 ('JX41894821001') on purpose - the rule this negative test breaks; keep; C-07: a second real terminal of the same merchant (still different from step 1)
```

<a id="d7"></a>

## Defect 7: Mail/Phone Authorization Only completed with Transaction Type 6 - the code is to be confirmed

**Priority:** Medium · **Kind:** To confirm with BUYPASS / SME · **Test cases:** 1 shown (10 in the run) · **Defect id:** S-05 (also in 27-11 (10 test cases))

<details><summary>All 10 test cases of the run with this defect (click to expand)</summary>

[TC-024888](#tc-024888), [TC-024889](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L262), [TC-024890](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L263), [TC-024891](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L264), [TC-024894](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L266), [TC-024901](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L272), [TC-024902](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L273), [TC-024903](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L274), [TC-024904](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L275), [TC-024906](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L277)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-024888](#tc-024888) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L261)) | `pending_sme` | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only, then Mail/Phone Purchase with Sequence Number different from the original → declined (to confirm) | Single rule broken: Mail/Phone Authorization Only -> Mail/Phone Purchase with Sequence Number not matching the original -> declined | [TD-TC-024888.step1.moto-auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024888.step1.moto-auth-only.json), [TD-TC-024888.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024888.step2.completion.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-024888 | 2 | [TD-TC-024888.step2.completion.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024888.step2.completion.json#L10) → `Standard Message Data Segment → PromptCode` | `6050` | Completion of a Mail/Phone Authorization Only: Transaction Type to confirm |

### Expected behavior

- Confirm with BUYPASS whether a Mail/Phone Authorization Only is completed with Transaction Type 6 or 0.

### Why it matters

- Step 2 completes the Mail/Phone Authorization Only (Transaction Type B) of step 1 with Prompt Code '6050' (Transaction Type 6 = Mail/Phone Purchase) and the Approval Number. Appendix G names a completion code only for POS (0 = point-of-sale purchase/preauthorized completion) and customer-activated (4) purchases; Element 5 says a Purchase Request carrying an Approval Number is preauthorized. ATL105 does not say which Transaction Type completes a Mail/Phone Authorization Only.

**BA explanation:** "The completion of a Mail/Phone Authorization Only is sent as a Mail/Phone Purchase (6) with the Approval Number. ATL105 names completion codes only for POS (0) and customer-activated (4) purchases, so BUYPASS must confirm the code before these tests can be trusted."

### Acceptance criteria

- BUYPASS confirms the Transaction Type that completes a Mail/Phone Authorization Only, and the tests use it.

**Specification reference (ATL105, word for word):**

- Appendix G. Valid Transaction Type Codes, PDF p.545 (printed Appendix G-1): "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" ([ATL105 text line 29405](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L29405))
- Element 5 Approval Number (Chapter 13), PDF p.368 (printed 13-28): "If it is included in a Purchase Request, then the Purchase Request is considered preauthorized, and BUYPASS does not go out for authorization." ([ATL105 text line 21570](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L21570))

**Test data excerpt - [TC-024888](#tc-024888), step 2, `TD-TC-024888.step2.completion.json` (selected fields, actual then expected):**

```jsonc
// actual - line 10
"PromptCode": {
// expected
"PromptCode": {  // S-05: Confirm with BUYPASS whether a Mail/Phone Authorization Only is completed with Transaction Type 6 or 0.
```

<a id="d8"></a>

## Defect 8: Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value)

**Priority:** Medium · **Kind:** Awaiting client input / run-time value · **Test cases:** 15 shown (373 in the run) · **Defect id:** I-12 (also in 27-11 (102 test cases))

<details><summary>All 373 test cases of the run with this defect (click to expand)</summary>

[TC-024596](#tc-024596), [TC-024597](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L2), [TC-024598](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L3), [TC-024599](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L4), [TC-024600](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L5), [TC-024601](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L6), [TC-024603](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L7), [TC-024604](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L8), [TC-024605](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L9), [TC-024606](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L10), [TC-024607](#tc-024607), [TC-024608](#tc-024608), [TC-024609](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L13), [TC-024610](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L14), [TC-024611](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L15), [TC-024613](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L16), [TC-024614](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L17), [TC-024615](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L18), [TC-024616](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L19), [TC-024617](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L20), [TC-024618](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L21), [TC-024619](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L22), [TC-024620](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L23), [TC-024621](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L24), [TC-024622](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L25), [TC-024623](#tc-024623), [TC-024624](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L27), [TC-024625](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L28), [TC-024627](#tc-024627), [TC-024628](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L30), [TC-024629](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L31), [TC-024630](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L32), [TC-024631](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L33), [TC-024632](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L34), [TC-024633](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L35), [TC-024635](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L36), [TC-024636](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L37), [TC-024637](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L38), [TC-024638](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L39), [TC-024639](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L40), [TC-024640](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L41), [TC-024641](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L42), [TC-024642](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L43), [TC-024643](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L44), [TC-024645](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L45), [TC-024646](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L46), [TC-024647](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L47), [TC-024648](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L48), [TC-024649](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L49), [TC-024650](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L50), [TC-024651](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L51), [TC-024652](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L52), [TC-024653](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L53), [TC-024654](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L54), [TC-024655](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L55), [TC-024656](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L56), [TC-024657](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L57), [TC-024659](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L58), [TC-024660](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L59), [TC-024661](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L60), [TC-024662](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L61), [TC-024663](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L62), [TC-024665](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L63), [TC-024666](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L64), [TC-024667](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L65), [TC-024668](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L66), [TC-024669](#tc-024669), [TC-024670](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L68), [TC-024671](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L69), [TC-024672](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L70), [TC-024673](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L71), [TC-024675](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L72), [TC-024676](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L73), [TC-024677](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L74), [TC-024678](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L75), [TC-024679](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L76), [TC-024680](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L77), [TC-024681](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L78), [TC-024682](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L79), [TC-024683](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L80), [TC-024684](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L81), [TC-024685](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L82), [TC-024686](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L83), [TC-024687](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L84), [TC-024689](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L85), [TC-024690](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L86), [TC-024691](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L87), [TC-024692](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L88), [TC-024693](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L89), [TC-024695](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L90), [TC-024696](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L91), [TC-024697](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L92), [TC-024698](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L93), [TC-024699](#tc-024699), [TC-024700](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L95), [TC-024701](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L96), [TC-024702](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L97), [TC-024703](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L98), [TC-024705](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L99), [TC-024706](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L100), [TC-024707](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L101), [TC-024708](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L102), [TC-024709](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L103), [TC-024710](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L104), [TC-024711](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L105), [TC-024712](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L106), [TC-024713](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L107), [TC-024714](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L108), [TC-024715](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L109), [TC-024716](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L110), [TC-024717](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L111), [TC-024719](#tc-024719), [TC-024720](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L113), [TC-024721](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L114), [TC-024722](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L115), [TC-024723](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L116), [TC-024725](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L117), [TC-024726](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L118), [TC-024727](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L119), [TC-024728](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L120), [TC-024729](#tc-024729), [TC-024730](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L122), [TC-024731](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L123), [TC-024732](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L124), [TC-024733](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L125), [TC-024734](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L126), [TC-024735](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L127), [TC-024736](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L128), [TC-024737](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L129), [TC-024738](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L130), [TC-024739](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L131), [TC-024740](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L132), [TC-024741](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L133), [TC-024742](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L134), [TC-024743](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L135), [TC-024744](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L136), [TC-024745](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L137), [TC-024748](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L138), [TC-024749](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L139), [TC-024750](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L140), [TC-024751](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L141), [TC-024752](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L142), [TC-024753](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L143), [TC-024755](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L144), [TC-024756](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L145), [TC-024757](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L146), [TC-024758](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L147), [TC-024759](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L148), [TC-024760](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L149), [TC-024761](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L150), [TC-024762](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L151), [TC-024763](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L152), [TC-024765](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L153), [TC-024766](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L154), [TC-024767](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L155), [TC-024768](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L156), [TC-024769](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L157), [TC-024770](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L158), [TC-024771](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L159), [TC-024772](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L160), [TC-024773](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L161), [TC-024774](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L162), [TC-024775](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L163), [TC-024776](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L164), [TC-024777](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L165), [TC-024779](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L166), [TC-024780](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L167), [TC-024781](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L168), [TC-024782](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L169), [TC-024783](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L170), [TC-024784](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L171), [TC-024785](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L172), [TC-024786](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L173), [TC-024787](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L174), [TC-024788](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L175), [TC-024789](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L176), [TC-024790](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L177), [TC-024791](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L178), [TC-024792](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L179), [TC-024795](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L180), [TC-024796](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L181), [TC-024797](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L182), [TC-024798](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L183), [TC-024799](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L184), [TC-024800](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L185), [TC-024801](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L186), [TC-024802](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L187), [TC-024803](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L188), [TC-024804](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L189), [TC-024805](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L190), [TC-024806](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L191), [TC-024807](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L192), [TC-024809](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L193), [TC-024810](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L194), [TC-024811](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L195), [TC-024812](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L196), [TC-024813](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L197), [TC-024814](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L198), [TC-024815](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L199), [TC-024816](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L200), [TC-024817](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L201), [TC-024818](#tc-024818), [TC-024819](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L203), [TC-024821](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L204), [TC-024823](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L205), [TC-024824](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L206), [TC-024825](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L207), [TC-024826](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L208), [TC-024827](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L209), [TC-024828](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L210), [TC-024829](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L211), [TC-024830](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L212), [TC-024831](#tc-024831), [TC-024832](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L214), [TC-024834](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L215), [TC-024836](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L216), [TC-024837](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L217), [TC-024838](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L218), [TC-024839](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L219), [TC-024840](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L220), [TC-024841](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L221), [TC-024842](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L222), [TC-024843](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L223), [TC-024844](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L224), [TC-024845](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L225), [TC-024847](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L226), [TC-024849](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L227), [TC-024850](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L228), [TC-024851](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L229), [TC-024852](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L230), [TC-024853](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L231), [TC-024854](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L232), [TC-024855](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L233), [TC-024856](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L234), [TC-024857](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L235), [TC-024858](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L236), [TC-024860](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L237), [TC-024862](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L238), [TC-024863](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L239), [TC-024864](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L240), [TC-024865](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L241), [TC-024866](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L242), [TC-024867](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L243), [TC-024868](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L244), [TC-024869](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L245), [TC-024870](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L246), [TC-024871](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L247), [TC-024872](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L248), [TC-024874](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L249), [TC-024875](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L250) and 123 more - every one is in [Defects_in_the_run.csv](Defects_in_the_run.csv)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-024669](#tc-024669) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L67)) | `pending_sme` | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-024669.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024669.step1.purchase.json), [TD-TC-024669.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024669.step2.reversal.json) |
| [TC-024699](#tc-024699) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L94)) | `pending_sme` | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-024699.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024699.step1.purchase.json), [TD-TC-024699.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024699.step2.reversal.json) |
| [TC-024607](#tc-024607) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L11)) | `pending_sme` | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-024607.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024607.step1.purchase.json), [TD-TC-024607.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024607.step2.reversal.json) |
| [TC-024729](#tc-024729) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L121)) | `pending_sme` | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-024729.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024729.step1.purchase.json), [TD-TC-024729.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024729.step2.reversal.json) |
| [TC-025020](#tc-025020) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L358)) | `pending_sme` | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Merchandise Return Required field Sequence Number sent empty → declined | Required field Sequence Number sent empty | [TD-TC-025020.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-025020.json) |
| [TC-025022](#tc-025022) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L360)) | `pending_sme` | BUYPASS ATL105 Citi Proprietary SAMPLE Petroleum POS Magnetic Stripe Merchandise Return Required field Prompt Code omitted → declined | Required field Prompt Code omitted | [TD-TC-025022.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-025022.json) |
| [TC-024818](#tc-024818) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L202)) | `pending_sme` | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-024818.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024818.step1.auth-only.json), [TD-TC-024818.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024818.step2.completion.json), [TD-TC-024818.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024818.step3.totals.json) |
| [TC-024831](#tc-024831) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L213)) | `pending_sme` | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-024831.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024831.step1.auth-only.json), [TD-TC-024831.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024831.step2.completion.json), [TD-TC-024831.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024831.step3.totals.json) |
| [TC-024596](#tc-024596) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L1)) | `pending_sme` | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved | Happy path: Purchase/Capture (returns Universal Unique Identifier) -> Purchase Reversal sending Table 029 Universal Unique Identifier | [TD-TC-024596.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024596.step1.purchase.json), [TD-TC-024596.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024596.step2.reversal.json) |
| [TC-024623](#tc-024623) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L26)) | `pending_sme` | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture approved -> Totals Request | [TD-TC-024623.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024623.step1.purchase.json), [TD-TC-024623.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024623.step2.totals.json) |
| [TC-024627](#tc-024627) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L29)) | `pending_sme` | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → approved | Happy path: Cancellation as described on p.85 (support to confirm) | [TD-TC-024627.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024627.json) |
| [TC-024719](#tc-024719) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L112)) | `pending_sme` | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved | Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information | [TD-TC-024719.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024719.json) |
| + 3 more: [TC-024608](#tc-024608), [TC-024888](#tc-024888), [TC-024915](#tc-024915) | | | | |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-024669 | 1 | [TD-TC-024669.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024669.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | `5560943096470838` | Declared stand-in (awaiting_client_value): Account Number |
| TC-024669 | 1 | [TD-TC-024669.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024669.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `0732` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-024669 | 2 | [TD-TC-024669.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024669.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | `5560943096470838` | Declared stand-in (awaiting_client_value): Account Number |
| TC-024669 | 2 | [TD-TC-024669.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024669.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `0732` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-024699 | 1 | [TD-TC-024699.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024699.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | `5560854086167344` | Declared stand-in (awaiting_client_value): Account Number |
| TC-024699 | 1 | [TD-TC-024699.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024699.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `1232` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-024699 | 2 | [TD-TC-024699.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024699.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | `5560854086167344` | Declared stand-in (awaiting_client_value): Account Number |
| TC-024699 | 2 | [TD-TC-024699.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024699.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `1232` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-024607 | 1 | [TD-TC-024607.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024607.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | `5533378433887812` | Declared stand-in (awaiting_client_value): Account Number |
| TC-024607 | 1 | [TD-TC-024607.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024607.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `27101016727787505710` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-024607 | 2 | [TD-TC-024607.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024607.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | `5533378433887812` | Declared stand-in (awaiting_client_value): Account Number |
| TC-024607 | 2 | [TD-TC-024607.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024607.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `2710` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-024729 | 1 | [TD-TC-024729.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024729.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | `5567958429928560` | Declared stand-in (awaiting_client_value): Account Number |
| TC-024729 | 1 | [TD-TC-024729.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024729.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `0332` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-024729 | 2 | [TD-TC-024729.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024729.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | `5567958429928560` | Declared stand-in (awaiting_client_value): Account Number |
| TC-024729 | 2 | [TD-TC-024729.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024729.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `0332` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-025020 | 1 | [TD-TC-025020.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-025020.json#L14) → `Standard Message Data Segment → AccountNumber` | `5533190472821200` | Declared stand-in (awaiting_client_value): Account Number |
| TC-025020 | 1 | [TD-TC-025020.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-025020.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `0430` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-025022 | 1 | [TD-TC-025022.json line 11](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-025022.json#L11) → `Standard Message Data Segment → AccountNumber` | `5533051587532522` | Declared stand-in (awaiting_client_value): Account Number |
| TC-025022 | 1 | [TD-TC-025022.json line 12](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-025022.json#L12) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `32051012612993885310` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-024818 | 1 | [TD-TC-024818.step1.auth-only.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024818.step1.auth-only.json#L14) → `Standard Message Data Segment → AccountNumber` | `5560892423770610` | Declared stand-in (awaiting_client_value): Account Number |
| TC-024818 | 1 | [TD-TC-024818.step1.auth-only.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024818.step1.auth-only.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `29091013557543770710` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-024818 | 2 | [TD-TC-024818.step2.completion.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024818.step2.completion.json#L14) → `Standard Message Data Segment → AccountNumber` | `5560892423770610` | Declared stand-in (awaiting_client_value): Account Number |
| TC-024818 | 2 | [TD-TC-024818.step2.completion.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024818.step2.completion.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `2909` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| + 8 more with the same kind of finding: [TC-024831](#tc-024831), [TC-024596](#tc-024596), [TC-024623](#tc-024623), [TC-024627](#tc-024627), [TC-024719](#tc-024719), [TC-024608](#tc-024608), [TC-024888](#tc-024888), [TC-024915](#tc-024915) | | | | |

### Expected behavior

- Client to supply the value; recalculate the segment length when it is filled in.

### Why it matters

- Declared stand-in: test_data_meta/TD-TC-024669.step1.purchase.meta.json lists AccountNumber = '5560943096470838' as awaiting_client_value. The validator reported D-09 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5560943096470838'.
- Declared stand-in: test_data_meta/TD-TC-024669.step1.purchase.meta.json lists CardDiscretionaryBlockData = '0732' as awaiting_client_value (replaced by data read from the card (p.371) of the client's test card, together with its Account Number). The validator reported D-09 X_TD_DIFFERS_FROM_TC: Card Discretionary Block Data is sent although the test case omits it - The test case leaves Card Discretionary Block Data out (method awaiting_client_value), but the file sends '0732'.
- Declared stand-in: test_data_meta/TD-TC-024669.step2.reversal.meta.json lists AccountNumber = '5560943096470838' as awaiting_client_value. The validator reported D-09 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5560943096470838'.
- Declared stand-in: test_data_meta/TD-TC-024669.step2.reversal.meta.json lists CardDiscretionaryBlockData = '0732' as awaiting_client_value (replaced by expiration date YYMM (follow-on, p.105) of the client's test card, together with its Account Number). The validator reported D-09 X_TD_DIFFERS_FROM_TC: Card Discretionary Block Data is sent although the test case omits it - The test case leaves Card Discretionary Block Data out (method awaiting_client_value), but the file sends '0732'.
- Declared stand-in: test_data_meta/TD-TC-025020.meta.json lists AccountNumber = '5533190472821200' as awaiting_client_value. The validator reported D-09 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5533190472821200'.
- Declared stand-in: test_data_meta/TD-TC-025020.meta.json lists CardDiscretionaryBlockData = '0430' as awaiting_client_value (replaced by data read from the card (p.371) of the client's test card, together with its Account Number). The validator reported D-09 X_TD_DIFFERS_FROM_TC: Card Discretionary Block Data is sent although the test case omits it - The test case leaves Card Discretionary Block Data out (method awaiting_client_value), but the file sends '0430'.
- Declared stand-in: test_data_meta/TD-TC-024818.step1.auth-only.meta.json lists AccountNumber = '5560892423770610' as awaiting_client_value. The validator reported D-06 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5560892423770610'.
- Declared stand-in: test_data_meta/TD-TC-024818.step1.auth-only.meta.json lists CardDiscretionaryBlockData = '29091013557543770710' as awaiting_client_value (replaced by data read from the card (p.371) of the client's test card, together with its Account Number). The validator reported D-06 X_TD_DIFFERS_FROM_TC: Card Discretionary Block Data is sent although the test case omits it - The test case leaves Card Discretionary Block Data out (method awaiting_client_value), but the file sends '29091013557543770710'.
- Declared stand-in: test_data_meta/TD-TC-024818.step2.completion.meta.json lists AccountNumber = '5560892423770610' as awaiting_client_value. The validator reported D-06 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5560892423770610'.
- Declared stand-in: test_data_meta/TD-TC-024818.step2.completion.meta.json lists CardDiscretionaryBlockData = '2909' as awaiting_client_value (replaced by expiration date YYMM (follow-on, p.105) of the client's test card, together with its Account Number). The validator reported D-06 X_TD_DIFFERS_FROM_TC: Card Discretionary Block Data is sent although the test case omits it - The test case leaves Card Discretionary Block Data out (method awaiting_client_value), but the file sends '2909'.
- Declared stand-in: test_data_meta/TD-TC-024627.meta.json lists CardDiscretionaryBlockData = '2705' as awaiting_client_value (replaced by expiration date YYMM (follow-on, p.105) of the client's test card, together with its Account Number). The validator reported D-06 X_TD_DIFFERS_FROM_TC: Card Discretionary Block Data is sent although the test case omits it - The test case leaves Card Discretionary Block Data out (method awaiting_client_value), but the file sends '2705'.
- Declared stand-in: test_data_meta/TD-TC-024888.step1.moto-auth-only.meta.json lists AccountNumber = '5560920540585882' as awaiting_client_value. The validator reported D-09 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5560920540585882'.
- Declared stand-in: test_data_meta/TD-TC-024888.step1.moto-auth-only.meta.json lists CardDiscretionaryBlockData = '0427' as awaiting_client_value (replaced by data read from the card (p.371) of the client's test card, together with its Account Number). The validator reported D-09 X_TD_DIFFERS_FROM_TC: Card Discretionary Block Data is sent although the test case omits it - The test case leaves Card Discretionary Block Data out (method awaiting_client_value), but the file sends '0427'.
- Declared stand-in: test_data_meta/TD-TC-024915.step1.return.meta.json lists AccountNumber = '5560877064269360' as awaiting_client_value. The validator reported D-06 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5560877064269360'.
- Declared stand-in: test_data_meta/TD-TC-024915.step1.return.meta.json lists CardDiscretionaryBlockData = '32021013752437505810' as awaiting_client_value (replaced by data read from the card (p.371) of the client's test card, together with its Account Number). The validator reported D-06 X_TD_DIFFERS_FROM_TC: Card Discretionary Block Data is sent although the test case omits it - The test case leaves Card Discretionary Block Data out (method awaiting_client_value), but the file sends '32021013752437505810'.

### Acceptance criteria

- Client to supply the value; recalculate the segment length when it is filled in.

**Test data excerpt - [TC-024669](#tc-024669), step 1, `TD-TC-024669.step1.purchase.json` (selected fields, actual then expected):**

```jsonc
// actual - line 14
"AccountNumber": "5560943096470838",
// expected
"AccountNumber": "5560943096470838",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
// actual - line 15
"CardDiscretionaryBlockData": "0732",
// expected
"CardDiscretionaryBlockData": "0732",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
```

<a id="d9"></a>

## Defect 9: Expiry format for stored credentials (entry mode 10) not stated

**Priority:** Medium · **Kind:** To confirm with BUYPASS / SME · **Test cases:** 3 shown (68 in the run) · **Defect id:** S-01 (also in 27-11 (95 test cases))

<details><summary>All 68 test cases of the run with this defect (click to expand)</summary>

[TC-024719](#tc-024719), [TC-024720](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L113), [TC-024721](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L114), [TC-024722](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L115), [TC-024723](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L116), [TC-024725](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L117), [TC-024726](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L118), [TC-024727](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L119), [TC-024728](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L120), [TC-024729](#tc-024729), [TC-024730](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L122), [TC-024731](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L123), [TC-024732](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L124), [TC-024733](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L125), [TC-024734](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L126), [TC-024735](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L127), [TC-024736](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L128), [TC-024737](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L129), [TC-024738](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L130), [TC-024739](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L131), [TC-024740](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L132), [TC-024741](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L133), [TC-024742](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L134), [TC-024743](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L135), [TC-024744](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L136), [TC-024745](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L137), [TC-024748](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L138), [TC-024795](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L180), [TC-024796](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L181), [TC-024797](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L182), [TC-024798](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L183), [TC-024799](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L184), [TC-024800](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L185), [TC-024801](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L186), [TC-024802](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L187), [TC-024803](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L188), [TC-024804](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L189), [TC-024805](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L190), [TC-024806](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L191), [TC-024807](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L192), [TC-024862](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L238), [TC-024863](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L239), [TC-024864](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L240), [TC-024865](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L241), [TC-024866](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L242), [TC-024867](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L243), [TC-024868](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L244), [TC-024869](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L245), [TC-024870](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L246), [TC-024871](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L247), [TC-024872](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L248), [TC-024900](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L271), [TC-024901](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L272), [TC-024902](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L273), [TC-024903](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L274), [TC-024904](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L275), [TC-024905](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L276), [TC-024906](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L277), [TC-024945](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L307), [TC-024946](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L308), [TC-024947](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L309), [TC-024948](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L310), [TC-024949](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L311), [TC-024950](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L312), [TC-024951](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L313), [TC-024978](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L329), [TC-024979](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L330), [TC-025020](#tc-025020)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-024729](#tc-024729) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L121)) | `pending_sme` | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-024729.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024729.step1.purchase.json), [TD-TC-024729.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024729.step2.reversal.json) |
| [TC-025020](#tc-025020) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L358)) | `pending_sme` | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Merchandise Return Required field Sequence Number sent empty → declined | Required field Sequence Number sent empty | [TD-TC-025020.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-025020.json) |
| [TC-024719](#tc-024719) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L112)) | `pending_sme` | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved | Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information | [TD-TC-024719.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024719.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-024729 | - | Card Discretionary Block Data (entry mode 10 steps) | `0332` | Expiry format for stored credentials is not stated |
| TC-025020 | - | Card Discretionary Block Data (entry mode 10 steps) | `0430` | Expiry format for stored credentials is not stated |
| TC-024719 | - | Card Discretionary Block Data (entry mode 10 steps) | `0427` | Expiry format for stored credentials is not stated |

### Expected behavior

- Confirm the expiry format for entry mode 10 with BUYPASS.

### Why it matters

- The stored-credential steps send the expiry as MMYY, the format for manually entered cards. ATL105 also says that card data the merchant stored is sent as Account Number = YYMM. Entry mode 10 uses stored credentials, and the spec does not say which of the two applies.

### Acceptance criteria

- Confirm with BUYPASS.

**Specification reference (ATL105, word for word):**

- Element 12 Card Discretionary Block Data (Chapter 13), PDF p.372 (printed 13-32): "For a card whose number has been manually entered, the expiration date is in MMYY format" ([ATL105 text line 21761](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L21761))
- Section 10.1.8.2 Track Support Requirements, PDF p.94 (printed 10-15): "The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date (Storage format – YYMM)." ([ATL105 text line 4564](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L4564))

<a id="d10"></a>

## Defect 10: Totals Request device versions are generated placeholders

**Priority:** Medium · **Kind:** Awaiting client input / run-time value · **Test cases:** 4 shown (50 in the run) · **Defect id:** I-05 (also in 27-11 (74 test cases))

<details><summary>All 50 test cases of the run with this defect (click to expand)</summary>

[TC-024622](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L25), [TC-024623](#tc-024623), [TC-024654](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L54), [TC-024655](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L55), [TC-024684](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L81), [TC-024685](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L82), [TC-024714](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L108), [TC-024715](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L109), [TC-024742](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L134), [TC-024743](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L135), [TC-024774](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L162), [TC-024775](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L163), [TC-024791](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L178), [TC-024792](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L179), [TC-024806](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L191), [TC-024807](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L192), [TC-024818](#tc-024818), [TC-024819](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L203), [TC-024831](#tc-024831), [TC-024832](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L214), [TC-024844](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L224), [TC-024845](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L225), [TC-024857](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L235), [TC-024858](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L236), [TC-024870](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L246), [TC-024871](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L247), [TC-024882](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L257), [TC-024883](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L258), [TC-024891](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L264), [TC-024892](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L265), [TC-024904](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L275), [TC-024905](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L276), [TC-024914](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L284), [TC-024915](#tc-024915), [TC-024923](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L291), [TC-024924](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L292), [TC-024932](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L298), [TC-024933](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L299), [TC-024941](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L305), [TC-024942](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L306), [TC-024950](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L312), [TC-024951](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L313), [TC-024958](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L319), [TC-024959](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L320), [TC-024963](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L322), [TC-024967](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L324), [TC-024971](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L326), [TC-024975](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L328), [TC-024979](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L330), [TC-024982](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L332)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-024818](#tc-024818) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L202)) | `pending_sme` | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-024818.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024818.step1.auth-only.json), [TD-TC-024818.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024818.step2.completion.json), [TD-TC-024818.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024818.step3.totals.json) |
| [TC-024831](#tc-024831) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L213)) | `pending_sme` | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-024831.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024831.step1.auth-only.json), [TD-TC-024831.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024831.step2.completion.json), [TD-TC-024831.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024831.step3.totals.json) |
| [TC-024623](#tc-024623) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L26)) | `pending_sme` | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture approved -> Totals Request | [TD-TC-024623.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024623.step1.purchase.json), [TD-TC-024623.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024623.step2.totals.json) |
| [TC-024915](#tc-024915) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L285)) | `pending_sme` | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return approved -> Totals Request | [TD-TC-024915.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024915.step1.return.json), [TD-TC-024915.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024915.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-024818 | 3 | [TD-TC-024818.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024818.step3.totals.json#L5) → `Totals Data Segment` | `6M2JU8X7, VZ560AK3, UJ6UK6Z3` | The device version fields of the Totals Request are generated values |
| TC-024831 | 3 | [TD-TC-024831.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024831.step3.totals.json#L5) → `Totals Data Segment` | `IBG8NBPT, T1TZMFUT, XPPU113U` | The device version fields of the Totals Request are generated values |
| TC-024623 | 2 | [TD-TC-024623.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024623.step2.totals.json#L5) → `Totals Data Segment` | `EJH75KW1, FZIA2NG8, K4ADUNVS` | The device version fields of the Totals Request are generated values |
| TC-024915 | 2 | [TD-TC-024915.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024915.step2.totals.json#L5) → `Totals Data Segment` | `DH67WA0P, LEZANQYE, HJX1IGW1` | The device version fields of the Totals Request are generated values |

### Expected behavior

- Use the versions of the certified device that runs the test.

### Why it matters

- ATL105 requires the device's hardware, software and firmware versions on a Totals Request. The test case generated random values, so they do not identify a certified device.

### Acceptance criteria

- Client to supply the versions of the certified device.

**Specification reference (ATL105, word for word):**

- Element 43 Hardware Version (Chapter 13), PDF p.386 (printed 13-46): "Fixed length of four or eight alphanumeric characters" ([ATL105 text line 22384](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L22384))
- Element 96 Software Version (Chapter 13), PDF p.414 (printed 13-74): "Fixed length of eight alphanumeric characters" ([ATL105 text line 23657](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L23657))
- Element 39 Firmware Version (Chapter 13), PDF p.384 (printed 13-44): "Fixed length of eight alphanumeric characters" ([ATL105 text line 22307](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L22307))

**Test data excerpt - [TC-024818](#tc-024818), step 3, `TD-TC-024818.step3.totals.json` (selected fields, actual then expected):**

```jsonc
// actual - line 5
"Totals Data Segment": {
// expected
"Totals Data Segment": {  // I-05: Use the versions of the certified device that runs the test.; D-01: Count 00001, amount 00001500, grand total 00001500; S-02: Confirm with BUYPASS whether the AO bucket is sent after the authorization is completed.
```

<a id="d11"></a>

## Defect 11: Totals: Authorization Only (AO) bucket after the flow

**Priority:** Medium · **Kind:** To confirm with BUYPASS / SME · **Test cases:** 2 shown (8 in the run) · **Defect id:** S-02 (also in 27-11 (10 test cases))

<details><summary>All 8 test cases of the run with this defect (click to expand)</summary>

[TC-024818](#tc-024818), [TC-024831](#tc-024831), [TC-024844](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L224), [TC-024857](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L235), [TC-024870](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L246), [TC-024882](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L257), [TC-024891](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L264), [TC-024904](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L275)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-024818](#tc-024818) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L202)) | `pending_sme` | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-024818.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024818.step1.auth-only.json), [TD-TC-024818.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024818.step2.completion.json), [TD-TC-024818.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024818.step3.totals.json) |
| [TC-024831](#tc-024831) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L213)) | `pending_sme` | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-024831.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024831.step1.auth-only.json), [TD-TC-024831.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024831.step2.completion.json), [TD-TC-024831.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024831.step3.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-024818 | 3 | [TD-TC-024818.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024818.step3.totals.json#L5) → `Totals Data Segment` | `PR  ` | The Authorization Only step has no AO bucket in the totals |
| TC-024831 | 3 | [TD-TC-024831.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024831.step3.totals.json#L5) → `Totals Data Segment` | `PR  ` | The Authorization Only step has no AO bucket in the totals |

### Expected behavior

- Confirm with BUYPASS whether the AO bucket is sent after the authorization is completed.

### Why it matters

- Section 12.6 lists Preauthorization (AO) as bucket 4, and the grand total leaves the AO bucket out. This flow has an approved Authorization Only, but only the PR bucket is sent. ATL105 says cancellations subtract from the AO bucket; it does not say whether a completed authorization stays in it.

### Acceptance criteria

- Confirm with BUYPASS.

**Specification reference (ATL105, word for word):**

- Section 12.6 Totals Data Segment, PDF p.237 (printed 12-20): "Field Nos. 15–17 are sent up to a maximum of 18 times—once for each of the following card types—in the order shown and only when data occurs for a card type." ([ATL105 text line 13692](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L13692))
- Section 9.2 Local Totals, PDF p.72 (printed 9-8): "The grand total includes all transactions except the non-financial transactions grouped in the following categories: • AO—Authorization only" ([ATL105 text line 3719](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L3719))

**Test data excerpt - [TC-024818](#tc-024818), step 3, `TD-TC-024818.step3.totals.json` (selected fields, actual then expected):**

```jsonc
// actual - line 5
"Totals Data Segment": {
// expected
"Totals Data Segment": {  // I-05: Use the versions of the certified device that runs the test.; D-01: Count 00001, amount 00001500, grand total 00001500; S-02: Confirm with BUYPASS whether the AO bucket is sent after the authorization is completed.
```

<a id="d12"></a>

## Defect 12: Expected Response Code not stated for a step, or several codes accepted

**Priority:** Medium · **Kind:** Test case issue to correct · **Test cases:** 3 shown (136 in the run) · **Defect id:** C-04 (also in 27-11 (299 test cases))

<details><summary>All 136 test cases of the run with this defect (click to expand)</summary>

[TC-024596](#tc-024596), [TC-024615](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L18), [TC-024616](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L19), [TC-024617](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L20), [TC-024619](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L22), [TC-024620](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L23), [TC-024621](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L24), [TC-024622](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L25), [TC-024627](#tc-024627), [TC-024647](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L47), [TC-024648](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L48), [TC-024649](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L49), [TC-024651](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L51), [TC-024652](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L52), [TC-024653](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L53), [TC-024654](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L54), [TC-024677](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L74), [TC-024678](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L75), [TC-024679](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L76), [TC-024681](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L78), [TC-024682](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L79), [TC-024683](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L80), [TC-024684](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L81), [TC-024707](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L101), [TC-024708](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L102), [TC-024709](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L103), [TC-024711](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L105), [TC-024712](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L106), [TC-024713](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L107), [TC-024714](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L108), [TC-024735](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L127), [TC-024736](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L128), [TC-024737](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L129), [TC-024739](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L131), [TC-024740](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L132), [TC-024741](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L133), [TC-024742](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L134), [TC-024767](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L155), [TC-024768](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L156), [TC-024769](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L157), [TC-024771](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L159), [TC-024772](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L160), [TC-024773](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L161), [TC-024774](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L162), [TC-024779](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L166), [TC-024786](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L173), [TC-024787](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L174), [TC-024788](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L175), [TC-024789](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L176), [TC-024790](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L177), [TC-024791](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L178), [TC-024801](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L186), [TC-024802](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L187), [TC-024803](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L188), [TC-024804](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L189), [TC-024805](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L190), [TC-024806](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L191), [TC-024814](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L198), [TC-024815](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L199), [TC-024827](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L209), [TC-024828](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L210), [TC-024840](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L220), [TC-024841](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L221), [TC-024853](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L231), [TC-024854](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L232), [TC-024866](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L242), [TC-024867](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L243), [TC-024878](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L253), [TC-024879](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L254), [TC-024908](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L278), [TC-024909](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L279), [TC-024910](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L280), [TC-024911](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L281), [TC-024912](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L282), [TC-024913](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L283), [TC-024914](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L284), [TC-024915](#tc-024915), [TC-024918](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L286), [TC-024919](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L287), [TC-024920](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L288), [TC-024921](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L289), [TC-024922](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L290), [TC-024923](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L291), [TC-024924](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L292), [TC-024927](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L293), [TC-024928](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L294), [TC-024929](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L295), [TC-024930](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L296), [TC-024931](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L297), [TC-024932](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L298), [TC-024933](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L299), [TC-024936](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L300), [TC-024937](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L301), [TC-024938](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L302), [TC-024939](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L303), [TC-024940](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L304), [TC-024941](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L305), [TC-024942](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L306), [TC-024945](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L307), [TC-024946](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L308), [TC-024947](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L309), [TC-024948](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L310), [TC-024949](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L311), [TC-024950](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L312), [TC-024951](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L313), [TC-024953](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L314), [TC-024954](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L315), [TC-024955](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L316), [TC-024956](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L317), [TC-024957](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L318), [TC-024958](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L319), [TC-024959](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L320), [TC-024962](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L321), [TC-024963](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L322), [TC-024966](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L323), [TC-024967](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L324), [TC-024970](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L325), [TC-024971](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L326), [TC-024974](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L327), [TC-024975](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L328), [TC-024978](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L329), [TC-024979](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L330), [TC-024981](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L331), [TC-024982](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L332), [TC-024991](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L339), [TC-024994](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L341), [TC-024997](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L343), [TC-025000](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L345), [TC-025003](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L347), [TC-025015](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L353), [TC-025016](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L354), [TC-025017](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L355), [TC-025018](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L356), [TC-025019](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L357), [TC-025027](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L363), [TC-025033](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L369)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-024596](#tc-024596) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L1)) | `pending_sme` | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved | Happy path: Purchase/Capture (returns Universal Unique Identifier) -> Purchase Reversal sending Table 029 Universal Unique Identifier | [TD-TC-024596.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024596.step1.purchase.json), [TD-TC-024596.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024596.step2.reversal.json) |
| [TC-024627](#tc-024627) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L29)) | `pending_sme` | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → approved | Happy path: Cancellation as described on p.85 (support to confirm) | [TD-TC-024627.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024627.json) |
| [TC-024915](#tc-024915) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L285)) | `pending_sme` | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return approved -> Totals Request | [TD-TC-024915.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024915.step1.return.json), [TD-TC-024915.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024915.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-024596 | - | test case record [test_cases.jsonl line 1](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L1) → `expected_response.response_code (step 2)` | `expected_response.response_code (step 2)` = `null` | The test case accepts several Response Codes instead of one |
| TC-024627 | - | test case record [test_cases.jsonl line 29](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L29) → `expected_response.response_code (step 1)` | `expected_response.response_code (step 1)` = `null` | The test case accepts several Response Codes instead of one |
| TC-024915 | - | test case record [test_cases.jsonl line 285](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L285) → `step 1 expected_response` | `step 1 expected_response` = `null` | The test case does not state the expected Response Code |

### Expected behavior

- State the one expected Response Code for this transaction type (from BUYPASS or a reference run).
- State the expected Response Code for this transaction type (from BUYPASS or a reference run).

### Why it matters

- The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns.
- The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the cancellation step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns.
- The expected response is left open ('?'), so a run cannot pass or fail on the Response Code. Element 83 has a separate approval code for each kind of transaction.

### Acceptance criteria

- State the expected Response Code (from BUYPASS or a reference run).

**Specification reference (ATL105, word for word):**

- Element 83 Response Code (Chapter 13), PDF p.404 (printed 13-64): "0 Approved—Purchase/Capture" ([ATL105 text line 23207](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L23207))
- Element 83 Response Code (Chapter 13), PDF p.404 (printed 13-64): "2 Approved—Authorization only" ([ATL105 text line 23210](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L23210))

<a id="d13"></a>

## Defect 13: Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts

**Priority:** Medium · **Kind:** To confirm with BUYPASS / SME · **Test cases:** 1 shown (6 in the run) · **Defect id:** S-06 (also in 27-11 (8 test cases))

<details><summary>All 6 test cases of the run with this defect (click to expand)</summary>

[TC-024915](#tc-024915), [TC-024924](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L292), [TC-024933](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L299), [TC-024942](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L306), [TC-024951](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L313), [TC-024959](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L320)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-024915](#tc-024915) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L285)) | `pending_sme` | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return approved -> Totals Request | [TD-TC-024915.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024915.step1.return.json), [TD-TC-024915.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024915.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-024915 | 2 | [TD-TC-024915.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024915.step2.totals.json#L5) → `Totals Data Segment` | `count 00001, amount 00000000, grand total 00000000` | The totals do not match the transactions of the flow |

### Expected behavior

- Confirm with BUYPASS how a negative net amount is reported in the Totals Request.

### Why it matters

- Section 9.2: a Merchandise Return increases the count and decreases the dollar amount, so the card bucket nets to count 00001 and amount -$15.00. Card Type Total Amount (Element 15) is a fixed-length unsigned 8-digit amount and ATL105 does not say how a negative net amount is sent; the file sends 00000000.

### Acceptance criteria

- Confirm with BUYPASS how a negative net amount is reported in the Totals Request.

**Specification reference (ATL105, word for word):**

- Section 9.2 Local Totals, PDF p.72 (printed 9-8): "A Merchandise Return increases the count and decreases the dollar amount for the corresponding category as well as the grand total." ([ATL105 text line 3733](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L3733))
- Element 15 Card Type Total Amount (Chapter 13), PDF p.374 (printed 13-34): "Fixed length of eight digits with two assumed decimal places" ([ATL105 text line 21868](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L21868))

**Test data excerpt - [TC-024915](#tc-024915), step 2, `TD-TC-024915.step2.totals.json` (selected fields, actual then expected):**

```jsonc
// actual - line 5
"Totals Data Segment": {
// expected
"Totals Data Segment": {  // I-05: Use the versions of the certified device that runs the test.; S-06: Confirm with BUYPASS how a negative net amount is reported in the Totals Request.
```

<a id="d14"></a>

## Defect 14: ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context

**Priority:** Low · **Kind:** Citation issue · **Test cases:** 3 shown (22 in the run) · **Defect id:** Q-03 (also in 27-11 (95 test cases))

<details><summary>All 22 test cases of the run with this defect (click to expand)</summary>

[TC-024597](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L2), [TC-024603](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L7), [TC-024611](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L15), [TC-024629](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L31), [TC-024635](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L36), [TC-024643](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L44), [TC-024659](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L58), [TC-024665](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L63), [TC-024673](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L71), [TC-024689](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L85), [TC-024695](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L90), [TC-024703](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L98), [TC-024719](#tc-024719), [TC-024725](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L117), [TC-024733](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L125), [TC-024749](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L139), [TC-024755](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L144), [TC-024763](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L152), [TC-025020](#tc-025020), [TC-025021](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L359), [TC-025022](#tc-025022), [TC-025023](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L361)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-025020](#tc-025020) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L358)) | `pending_sme` | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Merchandise Return Required field Sequence Number sent empty → declined | Required field Sequence Number sent empty | [TD-TC-025020.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-025020.json) |
| [TC-025022](#tc-025022) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L360)) | `pending_sme` | BUYPASS ATL105 Citi Proprietary SAMPLE Petroleum POS Magnetic Stripe Merchandise Return Required field Prompt Code omitted → declined | Required field Prompt Code omitted | [TD-TC-025022.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-025022.json) |
| [TC-024719](#tc-024719) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L112)) | `pending_sme` | BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved | Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information | [TD-TC-024719.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024719.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-025020 | - | test case record [test_cases.jsonl line 358](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L358) → `spec_basis[6]` | `spec_basis[6]` = `p.409: "Sequence Number: N max 6"` | The quote cited for p.409 is not word-for-word in ATL105 |
| TC-025022 | - | test case record [test_cases.jsonl line 360](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L360) → `spec_basis[2]` | `spec_basis[2]` = `p.400: "Prompt Code: AN max 4"` | The quote cited for p.400 is not word-for-word in ATL105 |
| TC-024719 | - | test case record [test_cases.jsonl line 112](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L112) → `spec_basis[1]` | `spec_basis[1]` = `p.153: "stored credential POS Entry Mode value of '10'"` | The quote cited for p.153 is not word-for-word in ATL105 |

### Expected behavior

- Quote the text exactly as it appears: "Each transaction has a unique Sequence Number.".
- Quote the text exactly as it appears on the page.

### Why it matters

- The test case quotes "Sequence Number: N max 6" for p.409. Not word-for-word: all its words are on the cited page, but not in this form.

**BA explanation:** "Some quotes the generator wrote into the test cases cite the wrong page, give no page, or are not ATL105 text. They do not change the request, but a reviewer following the citation will not find the rule."

### Acceptance criteria

- Every spec_basis quote is ATL105 text, word for word, on the cited page and about this transaction.

**Specification reference (ATL105, word for word):**

- Element 86 Sequence Number (Chapter 13), PDF p.409 (printed 13-69): "Each transaction has a unique Sequence Number." ([ATL105 text line 23456](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L23456))
- Element 78 Prompt Code (Chapter 13), PDF p.400 (printed 13-60): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." ([ATL105 text line 23036](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L23036))

<a id="not-defects"></a>

## Not defects (shown so they are not raised again)

One row per kind of finding with its first example; each test case section below lists its own.

| Kind | Finding (first example) | Test cases | Actual | Where | Why it is correct |
|---|---|---|---|---|---|
| Information | Join Account Number and expiry with '=' in the wire message | [TC-024669](#tc-024669), [TC-024699](#tc-024699), [TC-024607](#tc-024607), [TC-024729](#tc-024729), [TC-024818](#tc-024818), [TC-024831](#tc-024831), [TC-024596](#tc-024596), [TC-024627](#tc-024627), [TC-024608](#tc-024608), [TC-024888](#tc-024888) | `5560943096470838 / 0732` | [TD-TC-024669.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024669.step2.reversal.json#L14), [TD-TC-024669.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024669.step2.reversal.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5560943096470838=0732. No change in the test data. |
| Intended violation of a negative test (correct) | Step 2: same sequence number as the original - check failed | [TC-024669](#tc-024669), [TC-024699](#tc-024699), [TC-024607](#tc-024607), [TC-024729](#tc-024729), [TC-024888](#tc-024888) | `000002` | [TD-TC-024669.step2.reversal.json line 22](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024669.step2.reversal.json#L22) → `Standard Message Data Segment → SequenceNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `246691`). |
| Intended violation of a negative test (correct) | Sequence Number is empty | [TC-025020](#tc-025020), [TC-025022](#tc-025022) | `(empty)` | [TD-TC-025020.json line 22](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-025020.json#L22) → `Standard Message Data Segment → SequenceNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `Populate Sequence Number.`). |
| Intended violation of a negative test (correct) | Step 2: same terminal as the original - check failed | [TC-024608](#tc-024608) | `JX41894821002` | [TD-TC-024608.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024608.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `JX41894821001`). |
| AI validator rule not applicable - value checked and correct | Card Discretionary Block Data is not valid | [TC-024888](#tc-024888) | `0427` | [TD-TC-024888.step2.completion.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024888.step2.completion.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | This step completes the Authorization Only of step 1 (preauthorized Purchase/Capture). Credit completions send Account Number = YYMM (Section 10.1.8.2), which is what the file has; the AI rule treated the step as a new purchase. |

<a id="test-data"></a>

## Test data - actual and expected, per test case

For each test case: its findings (actual value, where it is, what it should be), the test data as delivered (click to expand) and the expected test data - the same file with every change; each changed line ends with a `//` comment naming the defect id. Values in `<...>` must come from the client, BUYPASS or the previous response.

<a id="tc-024669"></a>

### TC-024669 (BR30_TS3_TC10) - Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined

**Test name:** BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm). **What the test does:** step 1 sends `0050` (POS Purchase/Capture), expected Response Code `0`; step 2 sends `8050` (Purchase reversal), expected Response Code `1`.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 67](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L67) · **Every field against ATL105:** [Result_MD_Folder/TC-024669.md](Result_MD_Folder/TC-024669.md) · **Step-by-step guide:** [TC-024669-Manual-Validation.md](Manual%20Validation/TC-024669-Manual-Validation.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Prompt Code is not valid | Test data defect | `0050` | [TD-TC-024669.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024669.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '050' = see Appendix E. |
| D-09 | Prompt Code is not valid | Test data defect | `8050` | [TD-TC-024669.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024669.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '8' = Purchase reversal; Card Type '050' = see Appendix E. |
| D-16 | Card Discretionary Block Data is not valid | Test data defect | `0732` | [TD-TC-024669.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024669.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `CardDiscretionaryBlockData` = `3207` - the expiry as YYMM (the original's MMYY `0732` with month and year swapped), as every follow-on transaction sends it. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-024669.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024669.step1.purchase.json#L9), [TD-TC-024669.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024669.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5560943096470838` | [TD-TC-024669.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024669.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `0732` | [TD-TC-024669.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024669.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5560943096470838` | [TD-TC-024669.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024669.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `0732` | [TD-TC-024669.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024669.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| N-01 | Step 2: same sequence number as the original - check failed | Intended violation of a negative test (correct) | `000002` | [TD-TC-024669.step2.reversal.json line 22](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024669.step2.reversal.json#L22) → `Standard Message Data Segment → SequenceNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `246691`). |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5560943096470838 / 0732` | [TD-TC-024669.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024669.step2.reversal.json#L14), [TD-TC-024669.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024669.step2.reversal.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5560943096470838=0732. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-024669.step1.purchase.json (click to expand)</summary>

```json
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "072",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "050"
      },
      "AccountNumber": "5560943096470838",
      "CardDiscretionaryBlockData": "0732",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "246691",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "026",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "011"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        }
      ]
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-024669.step1.purchase.json (changed lines end with //)</summary>

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "072",  // I-01: recalculate: 059 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {  // D-09: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '050' = see Appendix E.
        "TransactionType": "0",
        "CardType": "050"
      },
      "AccountNumber": "5560943096470838",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "0732",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "246691",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "026",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "011"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        }
      ]
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-024669.step2.reversal.json (click to expand)</summary>

```json
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "078",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "8",
        "CardType": "050"
      },
      "AccountNumber": "5560943096470838",
      "CardDiscretionaryBlockData": "0732",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",
      "ApprovalNumber": "5Y5MAS",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "026",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "011"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        }
      ]
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 2: TD-TC-024669.step2.reversal.json (changed lines end with //)</summary>

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "078",  // I-01: recalculate: 065 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {  // D-09: A value that meets: Transaction Type '8' = Purchase reversal; Card Type '050' = see Appendix E.
        "TransactionType": "8",
        "CardType": "050"
      },
      "AccountNumber": "5560943096470838",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "3207",  // INFO: the wire message sends AccountNumber '=' this value: 5560943096470838=0732; D-16: expiry as YYMM - the original's MMYY 0732 with month and year swapped (follow-on transaction, Section 10.1.8.2); I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",  // N-01: different from step 1 ('246691') on purpose - the rule this negative test breaks; keep
      "ApprovalNumber": "5Y5MAS",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "026",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "011"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        }
      ]
    }
  }
}
```

</details>

<a id="tc-024699"></a>

### TC-024699 (BR30_TS4_TC10) - Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined

**Test name:** BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm). **What the test does:** step 1 sends `0050` (POS Purchase/Capture), expected Response Code `0`; step 2 sends `8050` (Purchase reversal), expected Response Code `1`.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 94](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L94) · **Every field against ATL105:** [Result_MD_Folder/TC-024699.md](Result_MD_Folder/TC-024699.md) · **Step-by-step guide:** [TC-024699-Manual-Validation.md](Manual%20Validation/TC-024699-Manual-Validation.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Prompt Code is not valid | Test data defect | `0050` | [TD-TC-024699.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024699.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '050' = see Appendix E. |
| D-09 | Prompt Code is not valid | Test data defect | `8050` | [TD-TC-024699.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024699.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '8' = Purchase reversal; Card Type '050' = see Appendix E. |
| D-16 | Card Discretionary Block Data is not valid | Test data defect | `1232` | [TD-TC-024699.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024699.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `CardDiscretionaryBlockData` = `3212` - the expiry as YYMM (the original's MMYY `1232` with month and year swapped), as every follow-on transaction sends it. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-024699.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024699.step1.purchase.json#L9), [TD-TC-024699.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024699.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5560854086167344` | [TD-TC-024699.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024699.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `1232` | [TD-TC-024699.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024699.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5560854086167344` | [TD-TC-024699.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024699.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `1232` | [TD-TC-024699.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024699.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| N-01 | Step 2: same sequence number as the original - check failed | Intended violation of a negative test (correct) | `000002` | [TD-TC-024699.step2.reversal.json line 22](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024699.step2.reversal.json#L22) → `Standard Message Data Segment → SequenceNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `246991`). |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5560854086167344 / 1232` | [TD-TC-024699.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024699.step2.reversal.json#L14), [TD-TC-024699.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024699.step2.reversal.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5560854086167344=1232. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-024699.step1.purchase.json (click to expand)</summary>

```json
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "072",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "050"
      },
      "AccountNumber": "5560854086167344",
      "CardDiscretionaryBlockData": "1232",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "246991",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "026",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "791"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        }
      ]
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-024699.step1.purchase.json (changed lines end with //)</summary>

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "072",  // I-01: recalculate: 059 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {  // D-09: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '050' = see Appendix E.
        "TransactionType": "0",
        "CardType": "050"
      },
      "AccountNumber": "5560854086167344",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "1232",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "246991",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "026",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "791"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        }
      ]
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-024699.step2.reversal.json (click to expand)</summary>

```json
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "078",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "8",
        "CardType": "050"
      },
      "AccountNumber": "5560854086167344",
      "CardDiscretionaryBlockData": "1232",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",
      "ApprovalNumber": "SUONM2",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "026",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "791"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        }
      ]
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 2: TD-TC-024699.step2.reversal.json (changed lines end with //)</summary>

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "078",  // I-01: recalculate: 065 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {  // D-09: A value that meets: Transaction Type '8' = Purchase reversal; Card Type '050' = see Appendix E.
        "TransactionType": "8",
        "CardType": "050"
      },
      "AccountNumber": "5560854086167344",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "3212",  // INFO: the wire message sends AccountNumber '=' this value: 5560854086167344=1232; D-16: expiry as YYMM - the original's MMYY 1232 with month and year swapped (follow-on transaction, Section 10.1.8.2); I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",  // N-01: different from step 1 ('246991') on purpose - the rule this negative test breaks; keep
      "ApprovalNumber": "SUONM2",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "026",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "791"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        }
      ]
    }
  }
}
```

</details>

<a id="tc-024607"></a>

### TC-024607 (BR30_TS1_TC11) - Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined

**Test name:** BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm). **What the test does:** step 1 sends `0050` (POS Purchase/Capture), expected Response Code `0`; step 2 sends `8050` (Purchase reversal), expected Response Code `1`.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 11](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L11) · **Every field against ATL105:** [Result_MD_Folder/TC-024607.md](Result_MD_Folder/TC-024607.md) · **Step-by-step guide:** [TC-024607-Manual-Validation.md](Manual%20Validation/TC-024607-Manual-Validation.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Prompt Code is not valid | Test data defect | `0050` | [TD-TC-024607.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024607.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '050' = see Appendix E. |
| D-09 | Prompt Code is not valid | Test data defect | `8050` | [TD-TC-024607.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024607.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '8' = Purchase reversal; Card Type '050' = see Appendix E. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-024607.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024607.step1.purchase.json#L9), [TD-TC-024607.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024607.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5533378433887812` | [TD-TC-024607.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024607.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `27101016727787505710` | [TD-TC-024607.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024607.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5533378433887812` | [TD-TC-024607.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024607.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `2710` | [TD-TC-024607.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024607.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| N-01 | Step 2: same sequence number as the original - check failed | Intended violation of a negative test (correct) | `000002` | [TD-TC-024607.step2.reversal.json line 22](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024607.step2.reversal.json#L22) → `Standard Message Data Segment → SequenceNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `246071`). |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5533378433887812 / 2710` | [TD-TC-024607.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024607.step2.reversal.json#L14), [TD-TC-024607.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024607.step2.reversal.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5533378433887812=2710. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-024607.step1.purchase.json (click to expand)</summary>

```json
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "088",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "050"
      },
      "AccountNumber": "5533378433887812",
      "CardDiscretionaryBlockData": "27101016727787505710",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "246071",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "026",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "901"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        }
      ]
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-024607.step1.purchase.json (changed lines end with //)</summary>

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "088",  // I-01: recalculate: 075 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {  // D-09: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '050' = see Appendix E.
        "TransactionType": "0",
        "CardType": "050"
      },
      "AccountNumber": "5533378433887812",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "27101016727787505710",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "246071",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "026",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "901"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        }
      ]
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-024607.step2.reversal.json (click to expand)</summary>

```json
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "078",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "8",
        "CardType": "050"
      },
      "AccountNumber": "5533378433887812",
      "CardDiscretionaryBlockData": "2710",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",
      "ApprovalNumber": "ETMQ30",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "026",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "021"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        }
      ]
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 2: TD-TC-024607.step2.reversal.json (changed lines end with //)</summary>

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "078",  // I-01: recalculate: 065 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {  // D-09: A value that meets: Transaction Type '8' = Purchase reversal; Card Type '050' = see Appendix E.
        "TransactionType": "8",
        "CardType": "050"
      },
      "AccountNumber": "5533378433887812",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "2710",  // INFO: the wire message sends AccountNumber '=' this value: 5533378433887812=2710; I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",  // N-01: different from step 1 ('246071') on purpose - the rule this negative test breaks; keep
      "ApprovalNumber": "ETMQ30",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "026",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "021"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        }
      ]
    }
  }
}
```

</details>

<a id="tc-024729"></a>

### TC-024729 (BR30_TS5_TC10) - Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined

**Test name:** BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm). **What the test does:** step 1 sends `0050` (POS Purchase/Capture), expected Response Code `0`; step 2 sends `8050` (Purchase reversal), expected Response Code `1`.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 121](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L121) · **Every field against ATL105:** [Result_MD_Folder/TC-024729.md](Result_MD_Folder/TC-024729.md) · **Step-by-step guide:** [TC-024729-Manual-Validation.md](Manual%20Validation/TC-024729-Manual-Validation.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Prompt Code is not valid | Test data defect | `0050` | [TD-TC-024729.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024729.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '050' = see Appendix E. |
| D-09 | The Credential on File indicators are missing | Test data defect | `tables sent: 005, 031, 030, 032, 049` | [TD-TC-024729.step1.purchase.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024729.step1.purchase.json#L27) → `Variable Information Data Segment` | Add Table 056 sub-table 09 (MasterCard MIT/CIT category). |
| D-09 | Prompt Code is not valid | Test data defect | `8050` | [TD-TC-024729.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024729.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '8' = Purchase reversal; Card Type '050' = see Appendix E. |
| D-16 | Card Discretionary Block Data is not valid | Test data defect | `0332` | [TD-TC-024729.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024729.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `CardDiscretionaryBlockData` = `3203` - the expiry as YYMM (the original's MMYY `0332` with month and year swapped), as every follow-on transaction sends it. |
| D-09 | The Credential on File indicators are missing | Test data defect | `tables sent: 005, 031, 030, 032, 049` | [TD-TC-024729.step2.reversal.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024729.step2.reversal.json#L27) → `Variable Information Data Segment` | Add Table 056 sub-table 09 (MasterCard MIT/CIT category). |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-024729.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024729.step1.purchase.json#L9), [TD-TC-024729.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024729.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5567958429928560` | [TD-TC-024729.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024729.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `0332` | [TD-TC-024729.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024729.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5567958429928560` | [TD-TC-024729.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024729.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `0332` | [TD-TC-024729.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024729.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| S-01 | Expiry format for stored credentials is not stated | To confirm with BUYPASS / SME | `0332` | Card Discretionary Block Data (entry mode 10 steps) | Confirm the expiry format for entry mode 10 with BUYPASS. |
| N-01 | Step 2: same sequence number as the original - check failed | Intended violation of a negative test (correct) | `000002` | [TD-TC-024729.step2.reversal.json line 22](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024729.step2.reversal.json#L22) → `Standard Message Data Segment → SequenceNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `247291`). |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5567958429928560 / 0332` | [TD-TC-024729.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024729.step2.reversal.json#L14), [TD-TC-024729.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024729.step2.reversal.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5567958429928560=0332. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-024729.step1.purchase.json (click to expand)</summary>

```json
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "072",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "050"
      },
      "AccountNumber": "5567958429928560",
      "CardDiscretionaryBlockData": "0332",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "247291",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "064",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "101"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        },
        {
          "VariableInformationIndicator": "030",
          "VariableInformationLength": "010",
          "VariableInformation": "0100100004"
        },
        {
          "VariableInformationIndicator": "032",
          "VariableInformationLength": "006",
          "VariableInformation": "08001C"
        },
        {
          "VariableInformationIndicator": "049",
          "VariableInformationLength": "004",
          "VariableInformation": "021C"
        }
      ]
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-024729.step1.purchase.json (changed lines end with //)</summary>

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "072",  // I-01: recalculate: 059 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {  // D-09: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '050' = see Appendix E.
        "TransactionType": "0",
        "CardType": "050"
      },
      "AccountNumber": "5567958429928560",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "0332",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "247291",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {  // D-09: Add Table 056 sub-table 09 (MasterCard MIT/CIT category).
      "SegmentType": "111",
      "SegmentLength": "064",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "101"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        },
        {
          "VariableInformationIndicator": "030",
          "VariableInformationLength": "010",
          "VariableInformation": "0100100004"
        },
        {
          "VariableInformationIndicator": "032",
          "VariableInformationLength": "006",
          "VariableInformation": "08001C"
        },
        {
          "VariableInformationIndicator": "049",
          "VariableInformationLength": "004",
          "VariableInformation": "021C"
        }
      ]
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-024729.step2.reversal.json (click to expand)</summary>

```json
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "078",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "8",
        "CardType": "050"
      },
      "AccountNumber": "5567958429928560",
      "CardDiscretionaryBlockData": "0332",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",
      "ApprovalNumber": "5CXKD5",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "064",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "101"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        },
        {
          "VariableInformationIndicator": "030",
          "VariableInformationLength": "010",
          "VariableInformation": "0100100004"
        },
        {
          "VariableInformationIndicator": "032",
          "VariableInformationLength": "006",
          "VariableInformation": "08001C"
        },
        {
          "VariableInformationIndicator": "049",
          "VariableInformationLength": "004",
          "VariableInformation": "021C"
        }
      ]
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 2: TD-TC-024729.step2.reversal.json (changed lines end with //)</summary>

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "078",  // I-01: recalculate: 065 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {  // D-09: A value that meets: Transaction Type '8' = Purchase reversal; Card Type '050' = see Appendix E.
        "TransactionType": "8",
        "CardType": "050"
      },
      "AccountNumber": "5567958429928560",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "3203",  // INFO: the wire message sends AccountNumber '=' this value: 5567958429928560=0332; D-16: expiry as YYMM - the original's MMYY 0332 with month and year swapped (follow-on transaction, Section 10.1.8.2); I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",  // N-01: different from step 1 ('247291') on purpose - the rule this negative test breaks; keep
      "ApprovalNumber": "5CXKD5",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {  // D-09: Add Table 056 sub-table 09 (MasterCard MIT/CIT category).
      "SegmentType": "111",
      "SegmentLength": "064",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "101"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        },
        {
          "VariableInformationIndicator": "030",
          "VariableInformationLength": "010",
          "VariableInformation": "0100100004"
        },
        {
          "VariableInformationIndicator": "032",
          "VariableInformationLength": "006",
          "VariableInformation": "08001C"
        },
        {
          "VariableInformationIndicator": "049",
          "VariableInformationLength": "004",
          "VariableInformation": "021C"
        }
      ]
    }
  }
}
```

</details>

<a id="tc-025020"></a>

### TC-025020 (BR30_TS21_TC1) - Required field Sequence Number sent empty

**Test name:** BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Merchandise Return Required field Sequence Number sent empty → declined. **What the test does:** step 1 sends `7050` (Merchandise return), expected Response Code `1`.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 358](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L358) · **Every field against ATL105:** [Result_MD_Folder/TC-025020.md](Result_MD_Folder/TC-025020.md) · **Step-by-step guide:** [TC-025020-Manual-Validation.md](Manual%20Validation/TC-025020-Manual-Validation.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Prompt Code is not valid | Test data defect | `7050` | [TD-TC-025020.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-025020.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '7' = Merchandise return; Card Type '050' = see Appendix E. |
| D-09 | Table 030 (POS Condition Code) is missing | Test data defect | `tables sent: 005, 031` | [TD-TC-025020.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-025020.json#L27) → `Variable Information Data Segment` | Add Table 030 (10 digits, values from Appendix Q) for the certified terminal. |
| D-09 | The Credential on File indicators are missing | Test data defect | `tables sent: 005, 031` | [TD-TC-025020.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-025020.json#L27) → `Variable Information Data Segment` | Add Table 032 sub-table 08 = 'C' (Credential on File); Table 049 sub-table 02 (Transaction Initiation Indicator 'C' or 'M'); Table 056 sub-table 09 (MasterCard MIT/CIT category). |
| Q-03 | The quote cited for p.409 is not word-for-word in ATL105 | Citation issue | `spec_basis[6]` = `p.409: "Sequence Number: N max 6"` | test case record [test_cases.jsonl line 358](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L358) → `spec_basis[6]` | Quote the text exactly as it appears: "Each transaction has a unique Sequence Number.". |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-025020.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-025020.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5533190472821200` | [TD-TC-025020.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-025020.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `0430` | [TD-TC-025020.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-025020.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| S-01 | Expiry format for stored credentials is not stated | To confirm with BUYPASS / SME | `0430` | Card Discretionary Block Data (entry mode 10 steps) | Confirm the expiry format for entry mode 10 with BUYPASS. |
| N-01 | Sequence Number is empty | Intended violation of a negative test (correct) | `(empty)` | [TD-TC-025020.json line 22](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-025020.json#L22) → `Standard Message Data Segment → SequenceNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `Populate Sequence Number.`). |

<details><summary>Test data - actual, step 1: TD-TC-025020.json (click to expand)</summary>

```json
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "066",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "7",
        "CardType": "050"
      },
      "AccountNumber": "5533190472821200",
      "CardDiscretionaryBlockData": "0430",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "026",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "101"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        }
      ]
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-025020.json (changed lines end with //)</summary>

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "066",  // I-01: recalculate: 053 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {  // D-09: A value that meets: Transaction Type '7' = Merchandise return; Card Type '050' = see Appendix E.
        "TransactionType": "7",
        "CardType": "050"
      },
      "AccountNumber": "5533190472821200",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "0430",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "",  // N-01: different from step None ('Populate Sequence Number.') on purpose - the rule this negative test breaks; keep
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {  // D-09: Add Table 030 (10 digits, values from Appendix Q) for the certified terminal.; D-09: Add Table 032 sub-table 08 = 'C' (Credential on File); Table 049 sub-table 02 (Transaction Initiation Indicator 'C' or 'M'); Table 056 sub-t
      "SegmentType": "111",
      "SegmentLength": "026",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "101"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        }
      ]
    }
  }
}
```

</details>

<a id="tc-025022"></a>

### TC-025022 (BR30_TS89_TC1) - Required field Prompt Code omitted

**Test name:** BUYPASS ATL105 Citi Proprietary SAMPLE Petroleum POS Magnetic Stripe Merchandise Return Required field Prompt Code omitted → declined. **What the test does:** step 1 sends `` (?), expected Response Code `1`.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 360](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L360) · **Every field against ATL105:** [Result_MD_Folder/TC-025022.md](Result_MD_Folder/TC-025022.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Table 005 value is not valid | Test data defect | `021` | [TD-TC-025022.json line 24](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-025022.json#L24) → `Variable Information Data Segment → VariableInformationSection[0]` | 021 |
| Q-03 | The quote cited for p.400 is not word-for-word in ATL105 | Citation issue | `spec_basis[2]` = `p.400: "Prompt Code: AN max 4"` | test case record [test_cases.jsonl line 360](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L360) → `spec_basis[2]` | Quote the text exactly as it appears: "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters).". |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `KC47645707001` | [TD-TC-025022.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-025022.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5533051587532522` | [TD-TC-025022.json line 11](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-025022.json#L11) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `32051012612993885310` | [TD-TC-025022.json line 12](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-025022.json#L12) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| N-01 | Prompt Code is empty | Intended violation of a negative test (correct) | `(empty)` | [TD-TC-025022.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-025022.json#L10) → `Standard Message Data Segment → PromptCode` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `Populate Prompt Code.`). |

<details><summary>Test data - actual, step 1: TD-TC-025022.json (click to expand)</summary>

```json
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "084",
      "InformationByte": "0",
      "TerminalIdentifier": "KC47645707001",
      "PromptCode": "",
      "AccountNumber": "5533051587532522",
      "CardDiscretionaryBlockData": "32051012612993885310",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "250221",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "026",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "021"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        }
      ]
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-025022.json (changed lines end with //)</summary>

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "084",  // I-01: recalculate: 071 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": "",  // N-01: different from step None ('Populate Prompt Code.') on purpose - the rule this negative test breaks; keep
      "AccountNumber": "5533051587532522",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "32051012612993885310",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "250221",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "026",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "021"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        }
      ]
    }
  }
}
```

</details>

<a id="tc-024818"></a>

### TC-024818 (BR30_TS9_TC10) - Running total / state: Authorization Only -> Purchase/Capture -> Totals Request

**Test name:** BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved. **What the test does:** step 1 sends `3050` (POS Authorization Only), expected Response Code `2`; step 2 sends `0050` (POS Purchase/Capture), expected Response Code `0`; step 3 sends `` (?), expected Response Code 5/6/B/D/N/W.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 202](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L202) · **Every field against ATL105:** [Result_MD_Folder/TC-024818.md](Result_MD_Folder/TC-024818.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Prompt Code is not valid | Test data defect | `3050` | [TD-TC-024818.step1.auth-only.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024818.step1.auth-only.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '3' = POS Authorization Only; Card Type '050' = see Appendix E. |
| D-11 | Prompt Code is not valid | Test data defect | `0050` | [TD-TC-024818.step2.completion.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024818.step2.completion.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '050' = see Appendix E. |
| D-11 | Card Label (Totals) is not valid | Test data defect | `PR  ` | [TD-TC-024818.step3.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024818.step3.totals.json#L20) → `Totals Data Segment → CardLabel` | A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket. |
| D-01 | The totals do not match the transactions of the flow | Test data defect | `count 00001, amount 00000000, grand total 00000000` | [TD-TC-024818.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024818.step3.totals.json#L5) → `Totals Data Segment` | Count 00001, amount 00001500, grand total 00001500 |
| I-05 | The device version fields of the Totals Request are generated values | Awaiting client input / run-time value | `6M2JU8X7, VZ560AK3, UJ6UK6Z3` | [TD-TC-024818.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024818.step3.totals.json#L5) → `Totals Data Segment` | Use the versions of the certified device that runs the test. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-024818.step1.auth-only.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024818.step1.auth-only.json#L9), [TD-TC-024818.step2.completion.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024818.step2.completion.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5560892423770610` | [TD-TC-024818.step1.auth-only.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024818.step1.auth-only.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `29091013557543770710` | [TD-TC-024818.step1.auth-only.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024818.step1.auth-only.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5560892423770610` | [TD-TC-024818.step2.completion.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024818.step2.completion.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `2909` | [TD-TC-024818.step2.completion.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024818.step2.completion.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| S-02 | The Authorization Only step has no AO bucket in the totals | To confirm with BUYPASS / SME | `PR  ` | [TD-TC-024818.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024818.step3.totals.json#L5) → `Totals Data Segment` | Confirm with BUYPASS whether the AO bucket is sent after the authorization is completed. |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5560892423770610 / 2909` | [TD-TC-024818.step2.completion.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024818.step2.completion.json#L14), [TD-TC-024818.step2.completion.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024818.step2.completion.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5560892423770610=2909. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-024818.step1.auth-only.json (click to expand)</summary>

```json
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "088",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "3",
        "CardType": "050"
      },
      "AccountNumber": "5560892423770610",
      "CardDiscretionaryBlockData": "29091013557543770710",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "248181",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "026",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "901"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        }
      ]
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-024818.step1.auth-only.json (changed lines end with //)</summary>

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "088",  // I-01: recalculate: 075 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {  // D-11: A value that meets: Transaction Type '3' = POS Authorization Only; Card Type '050' = see Appendix E.
        "TransactionType": "3",
        "CardType": "050"
      },
      "AccountNumber": "5560892423770610",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "29091013557543770710",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "248181",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "026",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "901"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        }
      ]
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-024818.step2.completion.json (click to expand)</summary>

```json
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "078",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "050"
      },
      "AccountNumber": "5560892423770610",
      "CardDiscretionaryBlockData": "2909",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "248181",
      "ApprovalNumber": "20AU57",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "026",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "021"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        }
      ]
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 2: TD-TC-024818.step2.completion.json (changed lines end with //)</summary>

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "078",  // I-01: recalculate: 065 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {  // D-11: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '050' = see Appendix E.
        "TransactionType": "0",
        "CardType": "050"
      },
      "AccountNumber": "5560892423770610",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "2909",  // INFO: the wire message sends AccountNumber '=' this value: 5560892423770610=2909; I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "248181",
      "ApprovalNumber": "20AU57",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "026",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "021"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        }
      ]
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 3: TD-TC-024818.step3.totals.json (click to expand)</summary>

```json
{
  "Totals Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "01",
    "Totals Data Segment": {
      "SegmentType": "105",
      "SegmentLength": "101",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": "990",
      "EmployeeNumber": "",
      "Password": "",
      "TotalsDate": "111111",
      "HardwareVersion": "6M2JU8X7",
      "SoftwareVersion": "VZ560AK3",
      "FirmwareVersion": "UJ6UK6Z3",
      "SequenceNumber": "248182",
      "CurrencyCode": "840",
      "GrandTotal": "00000000",
      "CardLabel": "PR  ",
      "CardTypeTotalCount": "00001",
      "CardTypeTotalAmount": "00000000"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 3: TD-TC-024818.step3.totals.json (changed lines end with //)</summary>

```jsonc
{
  "Totals Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "01",
    "Totals Data Segment": {  // I-05: Use the versions of the certified device that runs the test.; D-01: Count 00001, amount 00001500, grand total 00001500; S-02: Confirm with BUYPASS whether the AO bucket is sent after the authorization is completed.
      "SegmentType": "105",
      "SegmentLength": "101",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": "990",
      "EmployeeNumber": "",
      "Password": "",
      "TotalsDate": "111111",
      "HardwareVersion": "6M2JU8X7",
      "SoftwareVersion": "VZ560AK3",
      "FirmwareVersion": "UJ6UK6Z3",
      "SequenceNumber": "248182",
      "CurrencyCode": "840",
      "GrandTotal": "00000000",
      "CardLabel": "PR  ",  // D-11: A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.
      "CardTypeTotalCount": "00001",
      "CardTypeTotalAmount": "00000000"
    }
  }
}
```

</details>

<a id="tc-024831"></a>

### TC-024831 (BR30_TS10_TC9) - Running total / state: Authorization Only -> Purchase/Capture -> Totals Request

**Test name:** BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved. **What the test does:** step 1 sends `3050` (POS Authorization Only), expected Response Code `2`; step 2 sends `0050` (POS Purchase/Capture), expected Response Code `0`; step 3 sends `` (?), expected Response Code 5/6/B/D/N/W.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 213](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L213) · **Every field against ATL105:** [Result_MD_Folder/TC-024831.md](Result_MD_Folder/TC-024831.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Prompt Code is not valid | Test data defect | `3050` | [TD-TC-024831.step1.auth-only.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024831.step1.auth-only.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '3' = POS Authorization Only; Card Type '050' = see Appendix E. |
| D-11 | Prompt Code is not valid | Test data defect | `0050` | [TD-TC-024831.step2.completion.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024831.step2.completion.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '050' = see Appendix E. |
| D-11 | Card Label (Totals) is not valid | Test data defect | `PR  ` | [TD-TC-024831.step3.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024831.step3.totals.json#L20) → `Totals Data Segment → CardLabel` | A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket. |
| D-01 | The totals do not match the transactions of the flow | Test data defect | `count 00001, amount 00000000, grand total 00000000` | [TD-TC-024831.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024831.step3.totals.json#L5) → `Totals Data Segment` | Count 00001, amount 00001500, grand total 00001500 |
| I-05 | The device version fields of the Totals Request are generated values | Awaiting client input / run-time value | `IBG8NBPT, T1TZMFUT, XPPU113U` | [TD-TC-024831.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024831.step3.totals.json#L5) → `Totals Data Segment` | Use the versions of the certified device that runs the test. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-024831.step1.auth-only.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024831.step1.auth-only.json#L9), [TD-TC-024831.step2.completion.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024831.step2.completion.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5532719659320361` | [TD-TC-024831.step1.auth-only.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024831.step1.auth-only.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `27012011870554238510` | [TD-TC-024831.step1.auth-only.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024831.step1.auth-only.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5532719659320361` | [TD-TC-024831.step2.completion.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024831.step2.completion.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `2701` | [TD-TC-024831.step2.completion.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024831.step2.completion.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| S-02 | The Authorization Only step has no AO bucket in the totals | To confirm with BUYPASS / SME | `PR  ` | [TD-TC-024831.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024831.step3.totals.json#L5) → `Totals Data Segment` | Confirm with BUYPASS whether the AO bucket is sent after the authorization is completed. |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5532719659320361 / 2701` | [TD-TC-024831.step2.completion.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024831.step2.completion.json#L14), [TD-TC-024831.step2.completion.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024831.step2.completion.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5532719659320361=2701. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-024831.step1.auth-only.json (click to expand)</summary>

```json
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "088",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "3",
        "CardType": "050"
      },
      "AccountNumber": "5532719659320361",
      "CardDiscretionaryBlockData": "27012011870554238510",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "248311",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "026",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "911"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        }
      ]
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-024831.step1.auth-only.json (changed lines end with //)</summary>

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "088",  // I-01: recalculate: 075 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {  // D-11: A value that meets: Transaction Type '3' = POS Authorization Only; Card Type '050' = see Appendix E.
        "TransactionType": "3",
        "CardType": "050"
      },
      "AccountNumber": "5532719659320361",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "27012011870554238510",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "248311",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "026",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "911"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        }
      ]
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-024831.step2.completion.json (click to expand)</summary>

```json
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "078",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "050"
      },
      "AccountNumber": "5532719659320361",
      "CardDiscretionaryBlockData": "2701",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "248311",
      "ApprovalNumber": "FYJVD9",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "026",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "911"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        }
      ]
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 2: TD-TC-024831.step2.completion.json (changed lines end with //)</summary>

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "078",  // I-01: recalculate: 065 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {  // D-11: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '050' = see Appendix E.
        "TransactionType": "0",
        "CardType": "050"
      },
      "AccountNumber": "5532719659320361",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "2701",  // INFO: the wire message sends AccountNumber '=' this value: 5532719659320361=2701; I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "248311",
      "ApprovalNumber": "FYJVD9",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "026",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "911"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        }
      ]
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 3: TD-TC-024831.step3.totals.json (click to expand)</summary>

```json
{
  "Totals Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "01",
    "Totals Data Segment": {
      "SegmentType": "105",
      "SegmentLength": "101",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": "990",
      "EmployeeNumber": "",
      "Password": "",
      "TotalsDate": "111111",
      "HardwareVersion": "IBG8NBPT",
      "SoftwareVersion": "T1TZMFUT",
      "FirmwareVersion": "XPPU113U",
      "SequenceNumber": "248312",
      "CurrencyCode": "840",
      "GrandTotal": "00000000",
      "CardLabel": "PR  ",
      "CardTypeTotalCount": "00001",
      "CardTypeTotalAmount": "00000000"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 3: TD-TC-024831.step3.totals.json (changed lines end with //)</summary>

```jsonc
{
  "Totals Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "01",
    "Totals Data Segment": {  // I-05: Use the versions of the certified device that runs the test.; D-01: Count 00001, amount 00001500, grand total 00001500; S-02: Confirm with BUYPASS whether the AO bucket is sent after the authorization is completed.
      "SegmentType": "105",
      "SegmentLength": "101",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": "990",
      "EmployeeNumber": "",
      "Password": "",
      "TotalsDate": "111111",
      "HardwareVersion": "IBG8NBPT",
      "SoftwareVersion": "T1TZMFUT",
      "FirmwareVersion": "XPPU113U",
      "SequenceNumber": "248312",
      "CurrencyCode": "840",
      "GrandTotal": "00000000",
      "CardLabel": "PR  ",  // D-11: A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.
      "CardTypeTotalCount": "00001",
      "CardTypeTotalAmount": "00000000"
    }
  }
}
```

</details>

<a id="tc-024596"></a>

### TC-024596 (BR30_TS1_TC1) - Happy path: Purchase/Capture (returns Universal Unique Identifier) -> Purchase Reversal sending Table 029 Universal Unique Identifier

**Test name:** BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved. **What the test does:** step 1 sends `0050` (POS Purchase/Capture), expected Response Code `0`; step 2 sends `8050` (Purchase reversal), expected Response Code 0/2.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 1](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L1) · **Every field against ATL105:** [Result_MD_Folder/TC-024596.md](Result_MD_Folder/TC-024596.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Prompt Code is not valid | Test data defect | `0050` | [TD-TC-024596.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024596.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '050' = see Appendix E. |
| D-11 | Prompt Code is not valid | Test data defect | `8050` | [TD-TC-024596.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024596.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '8' = Purchase reversal; Card Type '050' = see Appendix E. |
| C-04 | The test case accepts several Response Codes instead of one | Test case issue to correct | `expected_response.response_code (step 2)` = `null` | test case record [test_cases.jsonl line 1](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L1) → `expected_response.response_code (step 2)` | State the one expected Response Code for this transaction type (from BUYPASS or a reference run). |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-024596.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024596.step1.purchase.json#L9), [TD-TC-024596.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024596.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5532731153382433` | [TD-TC-024596.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024596.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `31091013174212177710` | [TD-TC-024596.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024596.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5532731153382433` | [TD-TC-024596.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024596.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `3109` | [TD-TC-024596.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024596.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5532731153382433 / 3109` | [TD-TC-024596.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024596.step2.reversal.json#L14), [TD-TC-024596.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024596.step2.reversal.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5532731153382433=3109. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-024596.step1.purchase.json (click to expand)</summary>

```json
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "088",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "050"
      },
      "AccountNumber": "5532731153382433",
      "CardDiscretionaryBlockData": "31091013174212177710",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "245961",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "033",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "901"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        },
        {
          "VariableInformationIndicator": "028",
          "VariableInformationLength": "001",
          "VariableInformation": "Y"
        }
      ]
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-024596.step1.purchase.json (changed lines end with //)</summary>

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "088",  // I-01: recalculate: 075 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {  // D-11: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '050' = see Appendix E.
        "TransactionType": "0",
        "CardType": "050"
      },
      "AccountNumber": "5532731153382433",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "31091013174212177710",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "245961",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "033",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "901"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        },
        {
          "VariableInformationIndicator": "028",
          "VariableInformationLength": "001",
          "VariableInformation": "Y"
        }
      ]
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-024596.step2.reversal.json (click to expand)</summary>

```json
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "078",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "8",
        "CardType": "050"
      },
      "AccountNumber": "5532731153382433",
      "CardDiscretionaryBlockData": "3109",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "245961",
      "ApprovalNumber": "VAU6P9",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "073",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "021"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        },
        {
          "VariableInformationIndicator": "029",
          "VariableInformationLength": "041",
          "VariableInformation": "V258OZIT01QRAVV9MCI04B135KW5SWS24WA4AE6JC"
        }
      ]
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 2: TD-TC-024596.step2.reversal.json (changed lines end with //)</summary>

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "078",  // I-01: recalculate: 065 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {  // D-11: A value that meets: Transaction Type '8' = Purchase reversal; Card Type '050' = see Appendix E.
        "TransactionType": "8",
        "CardType": "050"
      },
      "AccountNumber": "5532731153382433",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "3109",  // INFO: the wire message sends AccountNumber '=' this value: 5532731153382433=3109; I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "245961",
      "ApprovalNumber": "VAU6P9",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "073",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "021"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        },
        {
          "VariableInformationIndicator": "029",
          "VariableInformationLength": "041",
          "VariableInformation": "V258OZIT01QRAVV9MCI04B135KW5SWS24WA4AE6JC"
        }
      ]
    }
  }
}
```

</details>

<a id="tc-024623"></a>

### TC-024623 (BR30_TS1_TC26) - Running total / state: Purchase/Capture approved -> Totals Request

**Test name:** BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals include it) → approved. **What the test does:** step 1 sends `0050` (POS Purchase/Capture), expected Response Code `0`; step 2 sends `` (?), expected Response Code 5/6/B/D/N/W.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 26](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L26) · **Every field against ATL105:** [Result_MD_Folder/TC-024623.md](Result_MD_Folder/TC-024623.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Prompt Code is not valid | Test data defect | `0050` | [TD-TC-024623.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024623.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '050' = see Appendix E. |
| D-11 | Card Label (Totals) is not valid | Test data defect | `PR  ` | [TD-TC-024623.step2.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024623.step2.totals.json#L20) → `Totals Data Segment → CardLabel` | A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket. |
| I-05 | The device version fields of the Totals Request are generated values | Awaiting client input / run-time value | `EJH75KW1, FZIA2NG8, K4ADUNVS` | [TD-TC-024623.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024623.step2.totals.json#L5) → `Totals Data Segment` | Use the versions of the certified device that runs the test. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-024623.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024623.step1.purchase.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5561452837356990` | [TD-TC-024623.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024623.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `31061015768956586410` | [TD-TC-024623.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024623.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |

<details><summary>Test data - actual, step 1: TD-TC-024623.step1.purchase.json (click to expand)</summary>

```json
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "088",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "050"
      },
      "AccountNumber": "5561452837356990",
      "CardDiscretionaryBlockData": "31061015768956586410",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "246231",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "026",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "901"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        }
      ]
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-024623.step1.purchase.json (changed lines end with //)</summary>

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "088",  // I-01: recalculate: 075 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {  // D-11: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '050' = see Appendix E.
        "TransactionType": "0",
        "CardType": "050"
      },
      "AccountNumber": "5561452837356990",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "31061015768956586410",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "246231",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "026",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "901"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        }
      ]
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-024623.step2.totals.json (click to expand)</summary>

```json
{
  "Totals Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "01",
    "Totals Data Segment": {
      "SegmentType": "105",
      "SegmentLength": "101",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": "990",
      "EmployeeNumber": "",
      "Password": "",
      "TotalsDate": "111111",
      "HardwareVersion": "EJH75KW1",
      "SoftwareVersion": "FZIA2NG8",
      "FirmwareVersion": "K4ADUNVS",
      "SequenceNumber": "246232",
      "CurrencyCode": "840",
      "GrandTotal": "00001500",
      "CardLabel": "PR  ",
      "CardTypeTotalCount": "00001",
      "CardTypeTotalAmount": "00001500"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 2: TD-TC-024623.step2.totals.json (changed lines end with //)</summary>

```jsonc
{
  "Totals Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "01",
    "Totals Data Segment": {  // I-05: Use the versions of the certified device that runs the test.
      "SegmentType": "105",
      "SegmentLength": "101",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": "990",
      "EmployeeNumber": "",
      "Password": "",
      "TotalsDate": "111111",
      "HardwareVersion": "EJH75KW1",
      "SoftwareVersion": "FZIA2NG8",
      "FirmwareVersion": "K4ADUNVS",
      "SequenceNumber": "246232",
      "CurrencyCode": "840",
      "GrandTotal": "00001500",
      "CardLabel": "PR  ",  // D-11: A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.
      "CardTypeTotalCount": "00001",
      "CardTypeTotalAmount": "00001500"
    }
  }
}
```

</details>

<a id="tc-024627"></a>

### TC-024627 (BR30_TS1_TC29) - Happy path: Cancellation as described on p.85 (support to confirm)

**Test name:** BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → approved. **What the test does:** step 1 sends `S050` (Cancellation), expected Response Code 0/2.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 29](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L29) · **Every field against ATL105:** [Result_MD_Folder/TC-024627.md](Result_MD_Folder/TC-024627.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Prompt Code is not valid | Test data defect | `S050` | [TD-TC-024627.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024627.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type 'S' = Cancellation; Card Type '050' = see Appendix E. |
| D-11 | Approval Number is empty | Test data defect | `(empty)` | [TD-TC-024627.json line 23](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024627.json#L23) → `Standard Message Data Segment → ApprovalNumber` | Populate Approval Number. |
| C-04 | The test case accepts several Response Codes instead of one | Test case issue to correct | `expected_response.response_code (step 1)` = `null` | test case record [test_cases.jsonl line 29](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L29) → `expected_response.response_code (step 1)` | State the one expected Response Code for this transaction type (from BUYPASS or a reference run). |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-024627.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024627.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5560960153971136` | [TD-TC-024627.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024627.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `2705` | [TD-TC-024627.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024627.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5560960153971136 / 2705` | [TD-TC-024627.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024627.json#L14), [TD-TC-024627.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024627.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5560960153971136=2705. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-024627.json (click to expand)</summary>

```json
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "072",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "S",
        "CardType": "050"
      },
      "AccountNumber": "5560960153971136",
      "CardDiscretionaryBlockData": "2705",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "246271",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "026",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "021"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        }
      ]
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-024627.json (changed lines end with //)</summary>

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "072",  // I-01: recalculate: 059 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {  // D-11: A value that meets: Transaction Type 'S' = Cancellation; Card Type '050' = see Appendix E.
        "TransactionType": "S",
        "CardType": "050"
      },
      "AccountNumber": "5560960153971136",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "2705",  // INFO: the wire message sends AccountNumber '=' this value: 5560960153971136=2705; I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "246271",
      "ApprovalNumber": "",  // D-11: Populate Approval Number.
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "026",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "021"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        }
      ]
    }
  }
}
```

</details>

<a id="tc-024719"></a>

### TC-024719 (BR30_TS5_TC1) - Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information

**Test name:** BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved. **What the test does:** step 1 sends `0050` (POS Purchase/Capture), expected Response Code `0`.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 112](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L112) · **Every field against ATL105:** [Result_MD_Folder/TC-024719.md](Result_MD_Folder/TC-024719.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Prompt Code is not valid | Test data defect | `0050` | [TD-TC-024719.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024719.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '050' = see Appendix E. |
| D-11 | The Credential on File indicators are missing | Test data defect | `tables sent: 005, 031, 030, 032, 049` | [TD-TC-024719.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024719.json#L27) → `Variable Information Data Segment` | Add Table 056 sub-table 09 (MasterCard MIT/CIT category). |
| Q-03 | The quote cited for p.153 is not word-for-word in ATL105 | Citation issue | `spec_basis[1]` = `p.153: "stored credential POS Entry Mode value of '10'"` | test case record [test_cases.jsonl line 112](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L112) → `spec_basis[1]` | Quote the text exactly as it appears on the page. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-024719.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024719.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5569714321635722` | [TD-TC-024719.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024719.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `0427` | [TD-TC-024719.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024719.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| S-01 | Expiry format for stored credentials is not stated | To confirm with BUYPASS / SME | `0427` | Card Discretionary Block Data (entry mode 10 steps) | Confirm the expiry format for entry mode 10 with BUYPASS. |

<details><summary>Test data - actual, step 1: TD-TC-024719.json (click to expand)</summary>

```json
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "072",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "050"
      },
      "AccountNumber": "5569714321635722",
      "CardDiscretionaryBlockData": "0427",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "247191",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "064",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "101"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        },
        {
          "VariableInformationIndicator": "030",
          "VariableInformationLength": "010",
          "VariableInformation": "0100100004"
        },
        {
          "VariableInformationIndicator": "032",
          "VariableInformationLength": "006",
          "VariableInformation": "08001C"
        },
        {
          "VariableInformationIndicator": "049",
          "VariableInformationLength": "004",
          "VariableInformation": "021C"
        }
      ]
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-024719.json (changed lines end with //)</summary>

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "072",  // I-01: recalculate: 059 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {  // D-11: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '050' = see Appendix E.
        "TransactionType": "0",
        "CardType": "050"
      },
      "AccountNumber": "5569714321635722",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "0427",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "247191",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {  // D-11: Add Table 056 sub-table 09 (MasterCard MIT/CIT category).
      "SegmentType": "111",
      "SegmentLength": "064",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "101"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        },
        {
          "VariableInformationIndicator": "030",
          "VariableInformationLength": "010",
          "VariableInformation": "0100100004"
        },
        {
          "VariableInformationIndicator": "032",
          "VariableInformationLength": "006",
          "VariableInformation": "08001C"
        },
        {
          "VariableInformationIndicator": "049",
          "VariableInformationLength": "004",
          "VariableInformation": "021C"
        }
      ]
    }
  }
}
```

</details>

<a id="tc-024608"></a>

### TC-024608 (BR30_TS1_TC12) - Single rule broken: Purchase/Capture -> Purchase Reversal with Terminal Identifier not matching the original -> declined

**Test name:** BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm). **What the test does:** step 1 sends `0050` (POS Purchase/Capture), expected Response Code `0`; step 2 sends `8050` (Purchase reversal), expected Response Code `1`.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 12](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L12) · **Every field against ATL105:** [Result_MD_Folder/TC-024608.md](Result_MD_Folder/TC-024608.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Prompt Code is not valid | Test data defect | `0050` | [TD-TC-024608.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024608.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '050' = see Appendix E. |
| D-09 | Prompt Code is not valid | Test data defect | `8050` | [TD-TC-024608.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024608.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '8' = Purchase reversal; Card Type '050' = see Appendix E. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-024608.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024608.step1.purchase.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5560870129359706` | [TD-TC-024608.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024608.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `32081019754096187910` | [TD-TC-024608.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024608.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5560870129359706` | [TD-TC-024608.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024608.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `3208` | [TD-TC-024608.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024608.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| C-07 | The 'different terminal' is a generated value not set up at BUYPASS | To confirm with BUYPASS / SME | `JX41894821002` | [TD-TC-024608.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024608.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Use a second real terminal of the same merchant. |
| N-01 | Step 2: same terminal as the original - check failed | Intended violation of a negative test (correct) | `JX41894821002` | [TD-TC-024608.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024608.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `JX41894821001`). |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5560870129359706 / 3208` | [TD-TC-024608.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024608.step2.reversal.json#L14), [TD-TC-024608.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024608.step2.reversal.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5560870129359706=3208. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-024608.step1.purchase.json (click to expand)</summary>

```json
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "088",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "050"
      },
      "AccountNumber": "5560870129359706",
      "CardDiscretionaryBlockData": "32081019754096187910",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "246081",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "026",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "901"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        }
      ]
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-024608.step1.purchase.json (changed lines end with //)</summary>

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "088",  // I-01: recalculate: 075 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {  // D-09: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '050' = see Appendix E.
        "TransactionType": "0",
        "CardType": "050"
      },
      "AccountNumber": "5560870129359706",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "32081019754096187910",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "246081",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "026",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "901"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        }
      ]
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-024608.step2.reversal.json (click to expand)</summary>

```json
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "078",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821002",
      "PromptCode": {
        "TransactionType": "8",
        "CardType": "050"
      },
      "AccountNumber": "5560870129359706",
      "CardDiscretionaryBlockData": "3208",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "246081",
      "ApprovalNumber": "3PJN0D",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "026",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "021"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        }
      ]
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 2: TD-TC-024608.step2.reversal.json (changed lines end with //)</summary>

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "078",  // C-07: recalculate: 065 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<second Terminal Identifier of the same merchant, assigned by BUYPASS>",  // N-01: different from step 1 ('JX41894821001') on purpose - the rule this negative test breaks; keep; C-07: a second real terminal of the same merchant (still different from step 1)
      "PromptCode": {  // D-09: A value that meets: Transaction Type '8' = Purchase reversal; Card Type '050' = see Appendix E.
        "TransactionType": "8",
        "CardType": "050"
      },
      "AccountNumber": "5560870129359706",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "3208",  // INFO: the wire message sends AccountNumber '=' this value: 5560870129359706=3208; I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "246081",
      "ApprovalNumber": "3PJN0D",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "026",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "021"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        }
      ]
    }
  }
}
```

</details>

<a id="tc-024888"></a>

### TC-024888 (BR30_TS15_TC2) - Single rule broken: Mail/Phone Authorization Only -> Mail/Phone Purchase with Sequence Number not matching the original -> declined

**Test name:** BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only, then Mail/Phone Purchase with Sequence Number different from the original → declined (to confirm). **What the test does:** step 1 sends `B050` (Mail/Phone Authorization Only), expected Response Code `2`; step 2 sends `6050` (Mail/Phone Purchase), expected Response Code `1`.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 261](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L261) · **Every field against ATL105:** [Result_MD_Folder/TC-024888.md](Result_MD_Folder/TC-024888.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Prompt Code is not valid | Test data defect | `B050` | [TD-TC-024888.step1.moto-auth-only.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024888.step1.moto-auth-only.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type 'B' = Mail/Phone Authorization Only; Card Type '050' = see Appendix E. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-024888.step1.moto-auth-only.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024888.step1.moto-auth-only.json#L9), [TD-TC-024888.step2.completion.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024888.step2.completion.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5560920540585882` | [TD-TC-024888.step1.moto-auth-only.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024888.step1.moto-auth-only.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `0427` | [TD-TC-024888.step1.moto-auth-only.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024888.step1.moto-auth-only.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5560920540585882` | [TD-TC-024888.step2.completion.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024888.step2.completion.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `0427` | [TD-TC-024888.step2.completion.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024888.step2.completion.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| S-05 | Completion of a Mail/Phone Authorization Only: Transaction Type to confirm | To confirm with BUYPASS / SME | `6050` | [TD-TC-024888.step2.completion.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024888.step2.completion.json#L10) → `Standard Message Data Segment → PromptCode` | Confirm with BUYPASS whether a Mail/Phone Authorization Only is completed with Transaction Type 6 or 0. |
| N-01 | Step 2: same sequence number as the original - check failed | Intended violation of a negative test (correct) | `000002` | [TD-TC-024888.step2.completion.json line 22](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024888.step2.completion.json#L22) → `Standard Message Data Segment → SequenceNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `248881`). |
| V-01 | Card Discretionary Block Data is not valid | AI validator rule not applicable - value checked and correct | `0427` | [TD-TC-024888.step2.completion.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024888.step2.completion.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | This step completes the Authorization Only of step 1 (preauthorized Purchase/Capture). Credit completions send Account Number = YYMM (Section 10.1.8.2), which is what the file has; the AI rule treated the step as a new purchase. |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5560920540585882 / 0427` | [TD-TC-024888.step2.completion.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024888.step2.completion.json#L14), [TD-TC-024888.step2.completion.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024888.step2.completion.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5560920540585882=0427. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-024888.step1.moto-auth-only.json (click to expand)</summary>

```json
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "072",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "B",
        "CardType": "050"
      },
      "AccountNumber": "5560920540585882",
      "CardDiscretionaryBlockData": "0427",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "248881",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "026",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "011"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        }
      ]
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-024888.step1.moto-auth-only.json (changed lines end with //)</summary>

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "072",  // I-01: recalculate: 059 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {  // D-09: A value that meets: Transaction Type 'B' = Mail/Phone Authorization Only; Card Type '050' = see Appendix E.
        "TransactionType": "B",
        "CardType": "050"
      },
      "AccountNumber": "5560920540585882",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "0427",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "248881",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "026",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "011"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        }
      ]
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-024888.step2.completion.json (click to expand)</summary>

```json
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "078",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "6",
        "CardType": "050"
      },
      "AccountNumber": "5560920540585882",
      "CardDiscretionaryBlockData": "0427",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",
      "ApprovalNumber": "B3XGH6",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "026",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "011"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        }
      ]
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 2: TD-TC-024888.step2.completion.json (changed lines end with //)</summary>

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "078",  // I-01: recalculate: 065 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {  // S-05: Confirm with BUYPASS whether a Mail/Phone Authorization Only is completed with Transaction Type 6 or 0.
        "TransactionType": "6",
        "CardType": "050"
      },
      "AccountNumber": "5560920540585882",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "0427",  // INFO: the wire message sends AccountNumber '=' this value: 5560920540585882=0427; I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",  // N-01: different from step 1 ('248881') on purpose - the rule this negative test breaks; keep
      "ApprovalNumber": "B3XGH6",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "026",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "011"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        }
      ]
    }
  }
}
```

</details>

<a id="tc-024915"></a>

### TC-024915 (BR30_TS17_TC8) - Running total / state: Merchandise Return approved -> Totals Request

**Test name:** BUYPASS ATL105 Citi Proprietary MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved. **What the test does:** step 1 sends `7050` (Merchandise return), expected Response Code 0/2; step 2 sends `` (?), expected Response Code 5/6/B/D/N/W.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 285](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L285) · **Every field against ATL105:** [Result_MD_Folder/TC-024915.md](Result_MD_Folder/TC-024915.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Prompt Code is not valid | Test data defect | `7050` | [TD-TC-024915.step1.return.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024915.step1.return.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '7' = Merchandise return; Card Type '050' = see Appendix E. |
| D-11 | Card Label (Totals) is not valid | Test data defect | `PR  ` | [TD-TC-024915.step2.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024915.step2.totals.json#L20) → `Totals Data Segment → CardLabel` | A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket. |
| C-04 | The test case does not state the expected Response Code | Test case issue to correct | `step 1 expected_response` = `null` | test case record [test_cases.jsonl line 285](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L285) → `step 1 expected_response` | State the expected Response Code for this transaction type (from BUYPASS or a reference run). |
| I-05 | The device version fields of the Totals Request are generated values | Awaiting client input / run-time value | `DH67WA0P, LEZANQYE, HJX1IGW1` | [TD-TC-024915.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024915.step2.totals.json#L5) → `Totals Data Segment` | Use the versions of the certified device that runs the test. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-024915.step1.return.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024915.step1.return.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5560877064269360` | [TD-TC-024915.step1.return.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024915.step1.return.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `32021013752437505810` | [TD-TC-024915.step1.return.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024915.step1.return.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| S-06 | The totals do not match the transactions of the flow | To confirm with BUYPASS / SME | `count 00001, amount 00000000, grand total 00000000` | [TD-TC-024915.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024915.step2.totals.json#L5) → `Totals Data Segment` | Confirm with BUYPASS how a negative net amount is reported in the Totals Request. |

<details><summary>Test data - actual, step 1: TD-TC-024915.step1.return.json (click to expand)</summary>

```json
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "088",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "7",
        "CardType": "050"
      },
      "AccountNumber": "5560877064269360",
      "CardDiscretionaryBlockData": "32021013752437505810",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "249151",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "026",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "901"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        }
      ]
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-024915.step1.return.json (changed lines end with //)</summary>

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "088",  // I-01: recalculate: 075 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {  // D-11: A value that meets: Transaction Type '7' = Merchandise return; Card Type '050' = see Appendix E.
        "TransactionType": "7",
        "CardType": "050"
      },
      "AccountNumber": "5560877064269360",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "32021013752437505810",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "249151",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "026",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "901"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        }
      ]
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-024915.step2.totals.json (click to expand)</summary>

```json
{
  "Totals Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "01",
    "Totals Data Segment": {
      "SegmentType": "105",
      "SegmentLength": "101",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": "990",
      "EmployeeNumber": "",
      "Password": "",
      "TotalsDate": "111111",
      "HardwareVersion": "DH67WA0P",
      "SoftwareVersion": "LEZANQYE",
      "FirmwareVersion": "HJX1IGW1",
      "SequenceNumber": "249152",
      "CurrencyCode": "840",
      "GrandTotal": "00000000",
      "CardLabel": "PR  ",
      "CardTypeTotalCount": "00001",
      "CardTypeTotalAmount": "00000000"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 2: TD-TC-024915.step2.totals.json (changed lines end with //)</summary>

```jsonc
{
  "Totals Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "01",
    "Totals Data Segment": {  // I-05: Use the versions of the certified device that runs the test.; S-06: Confirm with BUYPASS how a negative net amount is reported in the Totals Request.
      "SegmentType": "105",
      "SegmentLength": "101",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": "990",
      "EmployeeNumber": "",
      "Password": "",
      "TotalsDate": "111111",
      "HardwareVersion": "DH67WA0P",
      "SoftwareVersion": "LEZANQYE",
      "FirmwareVersion": "HJX1IGW1",
      "SequenceNumber": "249152",
      "CurrencyCode": "840",
      "GrandTotal": "00000000",
      "CardLabel": "PR  ",  // D-11: A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.
      "CardTypeTotalCount": "00001",
      "CardTypeTotalAmount": "00000000"
    }
  }
}
```

</details>

## How to demonstrate the defects during the BA discussion

1. **Follow-on steps send the keyed card's expiry as MMYY instead of YYMM** - open [TC-024669](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L67) and read the test name and objective, then open [TD-TC-024669.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024669.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData`: actual `0732`; expected: `CardDiscretionaryBlockData` = `3207` - the expiry as YYMM (the original's MMYY `0732` with month and year swapped), as every follow-on transaction sends it.
2. **Other negative tests that break a second rule besides the one under test** - open [TC-024669](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L67) and read the test name and objective, then open [TD-TC-024669.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024669.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode`: actual `0050`; expected: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '050' = see Appendix E.
3. **Totals Request does not match the transactions of the flow** - open [TC-024818](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L202) and read the test name and objective, then open [TD-TC-024818.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024818.step3.totals.json#L5) → `Totals Data Segment`: actual `count 00001, amount 00000000, grand total 00000000`; expected: Count 00001, amount 00001500, grand total 00001500
4. **The Terminal Identifier is a generated placeholder, yet the test cases are marked ready** - open [TC-024669](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L67) and read the test name and objective, then open [TD-TC-024669.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024669.step1.purchase.json#L9), [TD-TC-024669.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024669.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier`: actual `JX41894821001`; expected: Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier.
5. **Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)** - open [TC-024818](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L202) and read the test name and objective, then open [TD-TC-024818.step1.auth-only.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024818.step1.auth-only.json#L10) → `Standard Message Data Segment → PromptCode`: actual `3050`; expected: A value that meets: Transaction Type '3' = POS Authorization Only; Card Type '050' = see Appendix E.
6. **'Different terminal' negative tests use a terminal BUYPASS does not know** - open [TC-024608](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L12) and read the test name and objective, then open [TD-TC-024608.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024608.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier`: actual `JX41894821002`; expected: Use a second real terminal of the same merchant.
7. **Mail/Phone Authorization Only completed with Transaction Type 6 - the code is to be confirmed** - open [TC-024888](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L261) and read the test name and objective, then open [TD-TC-024888.step2.completion.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024888.step2.completion.json#L10) → `Standard Message Data Segment → PromptCode`: actual `6050`; expected: Confirm with BUYPASS whether a Mail/Phone Authorization Only is completed with Transaction Type 6 or 0.
8. **Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value)** - open [TC-024669](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L67) and read the test name and objective, then open [TD-TC-024669.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024669.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber`: actual `5560943096470838`; expected: Client to supply the value; recalculate the segment length when it is filled in.
9. **Expiry format for stored credentials (entry mode 10) not stated** - open [TC-024729](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L121) and read the test name and objective, then open Card Discretionary Block Data (entry mode 10 steps): actual `0332`; expected: Confirm the expiry format for entry mode 10 with BUYPASS.
10. **Totals Request device versions are generated placeholders** - open [TC-024818](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L202) and read the test name and objective, then open [TD-TC-024818.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024818.step3.totals.json#L5) → `Totals Data Segment`: actual `6M2JU8X7, VZ560AK3, UJ6UK6Z3`; expected: Use the versions of the certified device that runs the test.
11. **Totals: Authorization Only (AO) bucket after the flow** - open [TC-024818](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L202) and read the test name and objective, then open [TD-TC-024818.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024818.step3.totals.json#L5) → `Totals Data Segment`: actual `PR  `; expected: Confirm with BUYPASS whether the AO bucket is sent after the authorization is completed.
12. **Expected Response Code not stated for a step, or several codes accepted** - open [TC-024596](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L1) and read the test name and objective, then open test case record [test_cases.jsonl line 1](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L1) → `expected_response.response_code (step 2)`: actual `expected_response.response_code (step 2)` = `null`; expected: State the one expected Response Code for this transaction type (from BUYPASS or a reference run).
13. **Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts** - open [TC-024915](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L285) and read the test name and objective, then open [TD-TC-024915.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024915.step2.totals.json#L5) → `Totals Data Segment`: actual `count 00001, amount 00000000, grand total 00000000`; expected: Confirm with BUYPASS how a negative net amount is reported in the Totals Request.
14. **ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context** - open [TC-025020](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L358) and read the test name and objective, then open test case record [test_cases.jsonl line 358](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl#L358) → `spec_basis[6]`: actual `spec_basis[6]` = `p.409: "Sequence Number: N max 6"`; expected: Quote the text exactly as it appears: "Each transaction has a unique Sequence Number.".

## Summary for BA

**14 defects in 15 of the 15 test cases; 5 of them are high priority.**

High priority:

- Follow-on steps send the keyed card's expiry as MMYY instead of YYMM - 3 test case(s) (new in this run (0 test cases in 27-11)).
- Other negative tests that break a second rule besides the one under test - 8 test case(s) (also in 27-11 (3 test cases)).
- Totals Request does not match the transactions of the flow - 2 test case(s) (also in 27-11 (28 test cases)).
- The Terminal Identifier is a generated placeholder, yet the test cases are marked ready - 15 test case(s) (also in 27-11 (838 test cases)).
- Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator) - 7 test case(s) (also in 27-11 (11 test cases)).

Medium and low priority: 'Different terminal' negative tests use a terminal BUYPASS does not know (1); Mail/Phone Authorization Only completed with Transaction Type 6 - the code is to be confirmed (1); Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value) (15); Expiry format for stored credentials (entry mode 10) not stated (3); Totals Request device versions are generated placeholders (4); Totals: Authorization Only (AO) bucket after the flow (2); Expected Response Code not stated for a step, or several codes accepted (3); Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts (1); ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context (3).

The risk is misleading test results and coverage, not a demonstrated host defect: the requests must match the scenario each test claims, and nothing can run before the real client values are supplied.

## ATL105 v2026-5 compendium grounding

The validator quotes the ATL105 specification text of release 2026-4 (above). Every defect kind of this sheet is also linked to the rules of the BUYPASS ATL105 v2026-5 Reference Compendium (847 rules, recorded in `knowledge_base/atl105_knowledge.db`). **Basis** = the compendium rule states the requirement the defect checks; **related** = rules to read with the finding; **outside the compendium** = the requirement is in a chapter the compendium does not cover, so the 2026-4 text quoted above is the only basis. Each rule id below was checked against the knowledge base when this sheet was written.

| Defect id | Defect | Test cases in the run | Compendium basis (v2026-5) | Related rules | Outside the compendium |
|---|---|---:|---|---|---|
| D-16 | Follow-on step sends the keyed card's MMYY expiry instead of YYMM | 80 | - | ELEM-A-RULE-036, ELEM-A-RULE-016, ELEM-A-RULE-015 | The card data of a follow-on (reversal, time-out reversal, cancellation, void, completion) as YYMM is stated in ATL105 Chapter 10 (Sections 10.1.8.2 and 10.1.1.2 of release 2026-4), which the compendium does not cover; the validator quotes that text word for word. |
| D-09 | A negative test breaks more than the one rule it is meant to break | 103 | - | VARINFO-RULE-044, ELEM-A-RULE-112, CODE-RULE-033, ELEM-A-RULE-016 | - |
| D-01 | Totals Request: card bucket count/amount does not match the transactions of the flow | 22 | CODE-RULE-052, CODE-RULE-053, SEG-RULE-058, SEG-RULE-059 | SEG-RULE-057 | - |
| I-01 | Terminal Identifier is a generated placeholder | 372 | - | ELEM-A-RULE-111, ELEM-A-RULE-112, SEG-RULE-008 | - |
| D-11 | Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator) | 269 | - | SEG-RULE-007, SEG-RULE-012, VARINFO-RULE-013, VARINFO-RULE-044, VARINFO-RULE-098, VARINFO-RULE-059, SEG-RULE-116 | - |
| C-07 | 'Different terminal' negative uses a generated terminal that is not set up at BUYPASS | 31 | - | ELEM-A-RULE-112, CODE-RULE-033, VARINFO-RULE-084 | - |
| S-05 | Other points to confirm | 10 | - | - | - |
| C-04 | Expected Response Code not stated for a step, or several codes accepted | 136 | - | ELEM-A-RULE-090, ELEM-A-RULE-091, ELEM-A-RULE-092 | - |
| I-12 | Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value) | 373 | - | SEG-RULE-073, SEG-RULE-002 | - |
| I-05 | Totals Request device versions are generated placeholders | 50 | - | SEG-RULE-055, SEG-RULE-056 | - |
| S-01 | Expiry format for stored credentials (entry mode 10) not stated | 68 | - | CODE-RULE-024, VARINFO-RULE-060, ELEM-A-RULE-036, ELEM-A-RULE-016 | - |
| S-02 | Totals: Authorization Only (AO) bucket after the flow | 8 | - | CODE-RULE-053, SEG-RULE-058 | - |
| S-06 | Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts | 6 | - | CODE-RULE-052 | - |
| Q-03 | Quote is not word-for-word | 22 | - | - | - |

Basis rules, word for word from the compendium:

- **CODE-RULE-052** (compendium p.292; spec p9-8): "Local totals: Purchase +count/+amount; Reversal −count/−amount; Merchandise Return +count/−amount; Account Verify +count only. p9-8"
- **CODE-RULE-053** (compendium p.292; spec p9-8): "Grand total excludes AO, SV1, SV3, SV4, HD; non-gift card cancellations subtract from AO. p9-8"
- **SEG-RULE-058** (compendium p.39; spec p12-20): "Seg 105 card type with no data -> its category total is not sent (sent only when data occurs). (p12-20)"
- **SEG-RULE-059** (compendium p.39; spec p12-20): "Seg 105 category totals -> identified by Card Label (4), Count (5), Amount (8). (p12-20)"

### v2026-5 rule changes that touch this run

Segments sent by the run's requests: 100 (613), 105 (50), 111 (613). Appendix I tables sent in Segment 111: 003 (6), 004 (1), 005 (613), 006 (6), 007 (6), 012 (6), 014 (6), 018 (6), 028 (4), 029 (4), 030 (116), 031 (613), 032 (116), 041 (6), 042 (6), 049 (116), 055 (6), 060 (6), 082 (8).

13 rule(s) of these segments / tables are new or updated in v2026-5 - the AI review checks each one against the test data ([ATL105_AI_Review_Worklist.md](ATL105_AI_Review_Worklist.md), part A):

- **CODE-RULE-063** (compendium p.293; spec pAF-1, pI-88) [new in v2026-5]: "Incremental Auth (App AF): Seg 111 Table 082 Incremental Auth Data (Terminal Transaction Number, unique per terminal for each open IA) should be on all IA transaction types; mandatory for Discover; optional but strongly recommended for Visa/MC/Amex (with Table 063). (new v2026-5) pAF-1, pI-88" - about segment 111
- **ELEM-B-RULE-140** (compendium p.215; spec p13-159) [new in v2026-5]: "Non-Fuel products in DS 102 (especially MasterCard Enhanced Fleet EMV) 243 identifies the Non-Fuel product measurement code; repeated for up to 10 Non-Fuel products; carried in Variable Information Data Segment (DS 111) Table ID 78, sub-table ID 14 (new v2026-5) p13-159" - about segment 111
- **VARINFO-RULE-195** (compendium p.263; spec pI-87–pI-88) [new in v2026-5]: "Discover Original/Estimated Auth and all subsequent txns (Incremental Auths, partial/full reversals, IA completions) → Table 082 Terminal Transaction Number (length 004) mandatory (new v2026-5) pI-87–pI-88" - about info table I-082
- **VARINFO-RULE-196** (compendium p.263; spec pI-88) [new in v2026-5]: "Table 082 → TTN unique per Original (Estimated) Auth; identical value on all subsequent txns tied to that original until the IA series completes (new v2026-5) pI-88" - about info table I-082
- **VARINFO-RULE-197** (compendium p.263; spec pI-88) [new in v2026-5]: "Visa/MasterCard/Amex → Table 082 optional (highly encouraged with Table 063); absence not an error (new v2026-5) pI-88" - about info table I-082
- **VARINFO-RULE-167** (compendium p.262; spec pI-27) [new in v2026-5]: "Table 032 sub-table 11 → Reserved; not interpreted as Online Refund/Refund Authorization Indicator (new v2026-5) pI-27" - about info table I-032
- **ADDINFO-RULE-046** (compendium p.264; spec pK-26) [updated in v2026-5]: "Visa Fleet EMV 2.0 or MasterCard Enhanced Fleet EMV + I-049/18 = 2/3 + network returns → Table 034 (≤32); I-049/18 = 0/1 or absent → not returned (updated v2026-5) pK-26" - about info table I-049
- **ADDINFO-RULE-051** (compendium p.264; spec pK-31) [updated in v2026-5]: "MasterCard/Maestro + I-049/22 = Y → Table 038 Transaction Link ID (ans, 22, special characters allowed); otherwise absent (updated v2026-5) pK-31" - about info table I-049
- **ADDINFO-RULE-058** (compendium p.265; spec pK-30–pK-31) [new in v2026-5]: "Table 039 returned only when request had I-049/26; Table Length 001; value ∈ {1,2,3} (new v2026-5) pK-30–pK-31" - about info table I-049
- **ADDINFO-RULE-060** (compendium p.265; spec pK-33) [new in v2026-5]: "Table 044 Merchant Tran ID echoed only if I-049/25 = Y; ≤95; Moneris ≤15 (new v2026-5) pK-33" - about info table I-049
- **ADDINFO-RULE-061** (compendium p.265; spec pK-33) [new in v2026-5]: "Table 045 Applied Special Service (length 001, numeric) returned only if I-049/27 = Y (new v2026-5) pK-33" - about info table I-049
- **ADDINFO-RULE-062** (compendium p.265; spec pK-33) [new in v2026-5]: "Table 046 Voyager Restriction Code (length 001, N1) returned only if I-049/28 = Y (new v2026-5) pK-33" - about info table I-049
- **ADDINFO-RULE-063** (compendium p.265; spec pK-33–pK-34) [new in v2026-5]: "Table 047 Visa Category Code returned only for card type Visa with I-049/30 in request; length 001; value ∈ {1 Issuer never approves, 2 cannot approve at this time, 3 data quality/revalidate} (new v2026-5) pK-33–pK-34" - about info table I-049

Retired in v2026-5 and never used as a basis: VARINFO-RULE-063, VARINFO-RULE-160 (Online Refund - Table 032 sub-table 11 and Appendix X are Reserved).

## AI review (Copilot) - recorded in the ATL105 knowledge base

<!-- ATL105-KB:AI-REVIEW:BEGIN -->
Run key `citi_proprietary:main:20261130-172004-841fc3` - 31 result(s) recorded by the AI / SME review between 2026-11-30T18:10 and 2026-11-30T18:23: NEEDS_SME 16 · REJECTED 6 · COMPLIANT 5 · CONFIRMED 4. Every rule id and quote was checked against the ATL105 v2026-5 compendium when it was recorded (`add-finding` refuses anything else); corrected results are replaced by their correction.

| # | Result id | Verdict | Test case | Defect id | Field | Observed | Expected | Compendium basis | Confidence | Rationale | By |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | `aef0fdb5` | **COMPLIANT** | TC-024596 | NONE | Segment 111 -> Table 082 | `Table 082 (absent)` | Table 082 on Incremental Authorization transaction types | CODE-RULE-063 | high | Worklist main A1: Opened TD-TC-024596.step1.purchase.json, TD-TC-024596.step2.reversal.json and its sidecar. The test case is a Purchase/Capture (returns Universal Unique Identifier) -> Purchase Reversal sending Table 029 Universal Unique Identifier (BR30_TS1_TC1), not an Incremental Authorization s | copilot |
| 2 | `6c85136f` | **COMPLIANT** | TC-024596 | NONE | Segments 102/111 -> non-fuel product measurement | `No Segment 102 or Table 078` | Apply when non-fuel product data is carried | ELEM-B-RULE-140 | high | Worklist main A2: Opened TD-TC-024596.step1.purchase.json, TD-TC-024596.step2.reversal.json and its sidecar. The request has no product-code segment or Table 078; compliance is limited to the absence of this conditional payload - no fleet product payload was validated. | copilot |
| 3 | `a0514645` | **COMPLIANT** | TC-024614 | NONE | Segment 111 -> Table 082 | `Present, length 004, value 0138` | Table 082 with a 4-character Terminal Transaction Number | VARINFO-RULE-195 | high | Worklist main A3: Opened TD-TC-024614.json and its sidecar. The 'Decision table: Purchase/Capture with incremental = original' (BR30_TS1_TC17) request sends Table 082 with length 004 (0138, an awaited client value). The mandate is for Discover only; the Citi Proprietary request carries the table in  | copilot |
| 4 | `6fe5b465` | **NEEDS_SME** | TC-024614 | NONE | Segment 111 -> Table 082 | `0138; awaiting_client_value` | Unique TTN per open original IA; retained across its series | VARINFO-RULE-196 | medium | Worklist main A4: Opened TD-TC-024614.json and its sidecar, which explicitly awaits a unique client/simulator transaction ID for Table 082. A single original request with a provisional value cannot establish terminal-wide uniqueness or retention across subsequent transactions of the series. | copilot |
| 5 | `e40eadd6` | **COMPLIANT** | TC-024614 | NONE | Segment 111 -> Table 082 | `Present, length 004, value 0138` | Table 082 may be sent; the optionality statement covers Visa / MasterCard / Amex | VARINFO-RULE-197 | high | Worklist main A5: Opened TD-TC-024614.json and its sidecar. The rule makes Table 082 optional for Visa, MasterCard and Amex; the Citi Proprietary request sends it anyway, so its presence cannot break the rule. | copilot |
| 6 | `6c87df73` | **COMPLIANT** | TC-024719 | NONE | Segment 111 -> Table 032 | `08001C` | Do not send or interpret sub-table 11 as a refund authorization indicator | VARINFO-RULE-167 | high | Worklist main A6: Opened TD-TC-024719.json and its sidecar; Table 032 carries sub-table(s) 08, not the reserved sub-table 11. | copilot |
| 7 | `b1cebdb4` | **NEEDS_SME** | TC-024719 | NONE | Request I-049/18; response K-034 | `I-049=021C; gating sub-table 18 absent; no captured response` | Check a returned Table 034 against its request gate | ADDINFO-RULE-046 | medium | Worklist main A7: Opened TD-TC-024719.json and its sidecar. The request lacks Table 049 sub-table 18, but no actual Segment 112 response is supplied; the response table's presence, value and length cannot be certified from a request. | copilot |
| 8 | `5e31856f` | **NEEDS_SME** | TC-024719 | NONE | Request I-049/22; response K-038 | `I-049=021C; gating sub-table 22 absent; no captured response` | Check a returned Table 038 against its request gate | ADDINFO-RULE-051 | medium | Worklist main A8: Opened TD-TC-024719.json and its sidecar. The request lacks Table 049 sub-table 22, but no actual Segment 112 response is supplied; the response table's presence, value and length cannot be certified from a request. | copilot |
| 9 | `c5aaeee2` | **NEEDS_SME** | TC-024719 | NONE | Request I-049/26; response K-039 | `I-049=021C; gating sub-table 26 absent; no captured response` | Check a returned Table 039 against its request gate | ADDINFO-RULE-058 | medium | Worklist main A9: Opened TD-TC-024719.json and its sidecar. The request lacks Table 049 sub-table 26, but no actual Segment 112 response is supplied; the response table's presence, value and length cannot be certified from a request. | copilot |
| 10 | `b50c688a` | **NEEDS_SME** | TC-024719 | NONE | Request I-049/25; response K-044 | `I-049=021C; gating sub-table 25 absent; no captured response` | Check a returned Table 044 against its request gate | ADDINFO-RULE-060 | medium | Worklist main A10: Opened TD-TC-024719.json and its sidecar. The request lacks Table 049 sub-table 25, but no actual Segment 112 response is supplied; the response table's presence, value and length cannot be certified from a request. | copilot |
| 11 | `e917fdfb` | **NEEDS_SME** | TC-024719 | NONE | Request I-049/27; response K-045 | `I-049=021C; gating sub-table 27 absent; no captured response` | Check a returned Table 045 against its request gate | ADDINFO-RULE-061 | medium | Worklist main A11: Opened TD-TC-024719.json and its sidecar. The request lacks Table 049 sub-table 27, but no actual Segment 112 response is supplied; the response table's presence, value and length cannot be certified from a request. | copilot |
| 12 | `f53e8445` | **NEEDS_SME** | TC-024719 | NONE | Request I-049/28; response K-046 | `I-049=021C; gating sub-table 28 absent; no captured response` | Check a returned Table 046 against its request gate | ADDINFO-RULE-062 | medium | Worklist main A12: Opened TD-TC-024719.json and its sidecar. The request lacks Table 049 sub-table 28, but no actual Segment 112 response is supplied; the response table's presence, value and length cannot be certified from a request. | copilot |
| 13 | `0ea356df` | **NEEDS_SME** | TC-024719 | NONE | Request I-049/30; response K-047 | `I-049=021C; gating sub-table 30 absent; no captured response` | Check a returned Table 047 against its request gate | ADDINFO-RULE-063 | medium | Worklist main A13: Opened TD-TC-024719.json and its sidecar. The request lacks Table 049 sub-table 30, but no actual Segment 112 response is supplied; the response table's presence, value and length cannot be certified from a request. | copilot |
| 14 | `24360dc1` | **NEEDS_SME** | TC-024669 | D-16 (FIELD_12) | Step 2 Segment 100 -> CardDiscretionaryBlockData | `0732 (step 1 keyed MMYY 0732; Table 005=011)` | BUYPASS-confirmed follow-on card data format for Citi Proprietary (if YYMM as for credit, debit and stored value: 3207) | - | medium | Worklist main C1: Opened TD-TC-024669.step1.purchase.json and TD-TC-024669.step2.reversal.json (line 15) with their sidecars. Step 2 is a follow-on of the keyed step 1 (expiry MMYY 0732) and repeats 0732, which read in the storage format YYMM is month 32 - not a valid month. ATL105 states the YYMM f | copilot |
| 15 | `78b4cdea` | **REJECTED** | TC-024607 | D-09 (FIELD_78) | Segment 100 -> PromptCode -> CardType | `0050 (card type 050)` | An Appendix E-2b financial card type of the proprietary card family (050 is listed as '050 Valero Energy Corporation Proprietary'); not 020 Credit | - | high | Worklist main C2: Opened TD-TC-024607.step1.purchase.json. The validator expects card type 020 (Credit) on every request, but this is a Citi Proprietary test and Appendix E-2b lists 050 as a financial Prompt Code card type of the proprietary card family; the 'not 020' finding is a framework false po | copilot |
| 16 | `0076c2ea` | **CONFIRMED** | TC-024818 | D-01 (TOTALS_FLOW_MISMATCH) | Step 3 Segment 105 -> totals | `PR count 00001, amount 00000000, grand total 00000000` | count 00001, amount 00001500, grand total 00001500 for this flow | CODE-RULE-052 | high | Worklist main C3: Opened all 3 requests and sidecars and recomputed the Section 9.2 effect of the financial legs (step1 type 3 authorization only (AO bucket, outside the grand total) 1500; step2 type 0 purchase 1500): the expected card bucket is count 00001, amount 00001500, grand total 00001500, bu | copilot |
| 17 | `435d763d` | **REJECTED** | TC-024596 | D-11 (FIELD_78) | Segment 100 -> PromptCode -> CardType | `0050 (card type 050)` | An Appendix E-2b financial card type of the proprietary card family (050 is listed as '050 Valero Energy Corporation Proprietary'); not 020 Credit | - | high | Worklist main C4: Opened TD-TC-024596.step1.purchase.json. The validator expects card type 020 (Credit) on every request, but this is a Citi Proprietary test and Appendix E-2b lists 050 as a financial Prompt Code card type of the proprietary card family; the 'not 020' finding is a framework false po | copilot |
| 18 | `b3be72f2` | **REJECTED** | TC-024608 | C-07 (X_NEG_RANDOM_TERMINAL) | Step 2 Segment 100 -> TerminalIdentifier | `JX41894821002 (step 1 JX41894821001)` | A second terminal assigned and set up by BUYPASS for execution | - | high | Worklist main C5: Opened TD-TC-024608.step1.purchase.json, TD-TC-024608.step2.reversal.json and their sidecars. The different-terminal step deliberately uses a second generated Terminal Identifier (JX41894821002); the recorded BA/dev decision for C-07 classes this generated terminal as an environmen | copilot |
| 19 | `3d375c66` | **NEEDS_SME** | TC-024888 | S-05 (X_MOTO_COMPLETION_CODE) | Step 2 Segment 100 -> PromptCode | `6050` | BUYPASS-confirmed Mail/Phone completion Transaction Type | - | medium | Worklist main C6: Opened both Mail/Phone requests and sidecars. The completion step sends Transaction Type 6; the worklist names the completion-code choice as unresolved and no compendium rule read here decides it, so no other code is substituted. Files opened: TD-TC-024888.step1.moto-auth-only.json | copilot |
| 20 | `46d80966` | **NEEDS_SME** | TC-024596 | C-04 (EXPECTED_RESPONSE_OPEN) | Expected Response Code | `any of 0, 2` | An operation-specific Response Code oracle | - | medium | Worklist main C7: Opened the test case definition, its request(s) and sidecar(s); the definition accepts several Response Codes (any of 0, 2) instead of one. Keep the unresolved oracle for the SME rather than assert a code not supplied by verified evidence. Files opened: TD-TC-024596.step1.purchase. | copilot |
| 21 | `ea005f97` | **NEEDS_SME** | TC-024719 | S-01 (COF_EXPIRY_FORMAT) | Segment 100 -> CardDiscretionaryBlockData | `0427` | Clarify the expiry format for stored credentials | ELEM-A-RULE-036 | medium | Worklist main C8: Opened TD-TC-024719.json. The opened request uses stored-credential entry mode 10, not manual entry. The cited MMYY rule is conditional on manually keyed cards and cannot decide the stored-credential layout. | copilot |
| 22 | `fe0d1208` | **NEEDS_SME** | TC-024818 | S-02 (TOTALS_AO_BUCKET) | Segment 105 -> AO bucket | `PR  ` | Clarify the AO bucket treatment after the flow | CODE-RULE-053 | medium | Worklist main C9: Opened the flow and its sidecars. The grand-total exclusion of AO is stated, but the rules read do not settle a separate AO bucket after this flow; the arithmetic finding of the same flow is reviewed separately and is not extended to this point. Files opened: TD-TC-024818.step1.aut | copilot |
| 23 | `0bcfbdf8` | **NEEDS_SME** | TC-024915 | S-06 (TOTALS_NEGATIVE_NET) | Segment 105 -> totals | `count 00001, amount 00000000, grand total 00000000` | BUYPASS-confirmed encoding of a negative amount after the return | CODE-RULE-052 | medium | Worklist main C10: Opened both requests and sidecars. The return reduces the dollar total, but no signed representation of a negative amount is established and the sidecar awaits the device totals. Files opened: TD-TC-024915.step1.return.json, TD-TC-024915.step2.totals.json. | copilot |
| 24 | `3de53c10` | **CONFIRMED** | TC-024596 | I-12 (KB_DECLARED_STAND_IN) | Standard Message Data Segment -> AccountNumber | `5532731153382433` | Replace with the client value declared by the matching sidecar | - | high | Worklist main E1: Opened TD-TC-024596.step1.purchase.json (line 14) and its test_data_meta sidecar; valueSubstitutions declares this exact wireKey and sentValue as awaiting_client_value. The comparison-only finding is awaiting input, not a test-data defect; unrelated format/content findings are not  | copilot |
| 25 | `bd62eff0` | **CONFIRMED** | TC-024607 | I-12 (KB_DECLARED_STAND_IN) | Standard Message Data Segment -> AccountNumber | `5533378433887812` | Replace with the client value declared by the matching sidecar | - | high | Worklist main E2: Opened TD-TC-024607.step1.purchase.json (line 14) and its test_data_meta sidecar; valueSubstitutions declares this exact wireKey and sentValue as awaiting_client_value. The comparison-only finding is awaiting input, not a test-data defect; unrelated format/content findings are not  | copilot |
| 26 | `48df57dc` | **NEEDS_SME** | TC-024669 | D-16 (FIELD_12) | Step 2 Segment 100 -> CardDiscretionaryBlockData | `0732 (step 1 keyed MMYY 0732; Table 005=011)` | BUYPASS-confirmed follow-on card data format for Citi Proprietary (if YYMM as for credit, debit and stored value: 3207) | - | medium | Worklist main E3: Opened TD-TC-024669.step1.purchase.json and TD-TC-024669.step2.reversal.json (line 15) with their sidecars. Step 2 is a follow-on of the keyed step 1 (expiry MMYY 0732) and repeats 0732, which read in the storage format YYMM is month 32 - not a valid month. ATL105 states the YYMM f | copilot |
| 27 | `eb731652` | **NEEDS_SME** | TC-024607 | C-05 | Segment 100 -> PromptCode -> CardType | `0050 (050 Valero Energy Corporation Proprietary); card type 050 in 611 of 611 test data files with a financial Prompt Co` | The Appendix E-2b card type BUYPASS uses for Citi Proprietary | - | medium | Additional review (not in the worklist): opened TD-TC-024607.step1.purchase.json and counted the card types of the network's test data. This is the Citi Proprietary business requirement (Appendix C authorizer 32 Citi Proprietary), but its requests use the card type that Appendix E-2b assigns to '050 | copilot |
| 28 | `89a48e4d` | **REJECTED** | TC-024729 | D-09 (COF_INDICATORS_MISSING) | Step 1 Segment 111 -> Table 056 sub-table 09 | `Table 005=101, 032=08001C, 049=021C; Table 056 not sent` | No Table 056 sub-table 09 for a Citi Proprietary card; the COF indicators 032/08 and 049/02 are sent | - | high | Additional review of easy-read card P3 (COF_INDICATORS_MISSING, not in the worklist): opened TD-TC-024729.step1.purchase.json and its sidecar. The subsequent credential-on-file request already sends Table 032/08=C and Table 049/02=C. The only item the validator misses is Table 056 sub-table 09, the  | copilot |
| 29 | `317ed538` | **CONFIRMED** | TC-025020 | D-09 (TABLE_030_MISSING) | Step 1 Segment 111 -> Table 030 | `tables sent: 005, 031` | Table 030 (10 characters) for the certified terminal | VARINFO-RULE-044 | high | Additional review of easy-read card P4 (TABLE_030_MISSING, not in the worklist): opened TD-TC-025020.json and its sidecar. The step is a credential-on-file transaction (entry mode 10) and sends no Table 030; the negative objective ('Required field Sequence Number sent empty') targets another rule, s | copilot |
| 30 | `a452d2a6` | **REJECTED** | TC-024719 | D-11 (COF_INDICATORS_MISSING) | Step 1 Segment 111 -> Table 056 sub-table 09 | `Table 005=101, 032=08001C, 049=021C; Table 056 not sent` | No Table 056 sub-table 09 for a Citi Proprietary card; the COF indicators 032/08 and 049/02 are sent | - | high | Additional review of easy-read card P8 (COF_INDICATORS_MISSING, not in the worklist): opened TD-TC-024719.json and its sidecar. The subsequent credential-on-file request already sends Table 032/08=C and Table 049/02=C. The only item the validator misses is Table 056 sub-table 09, the MasterCard MIT/ | copilot |
| 31 | `ae3fc620` | **REJECTED** | TC-024623 | D-11 (FIELD_105_13) | Step 2 Segment 105 -> CardLabel | `'PR'` | 'PR' (Section 9.2 category of this flow), as sent | - | high | Additional review of easy-read card P9 (FIELD_105_13, not in the worklist): opened TD-TC-024623.step1.purchase.json, TD-TC-024623.step2.totals.json. The totals request (line 20) uses the 'PR' category and proprietary card transactions, which Section 9.2 groups under 'PR'. The validator expects the C | copilot |

Quoted compendium text (word for word, with the source it was verified in):

- **CODE-RULE-063** (compendium p.293; spec pAF-1, pI-88) [result 1]: "should be on all IA transaction types; mandatory for Discover; optional but strongly recommended for Visa/MC/Amex (with Table 063)"
- **ELEM-B-RULE-140** (compendium p.215; spec p13-159) [result 2]: "carried in Variable Information Data Segment (DS 111) Table ID 78, sub-table ID 14"
- **VARINFO-RULE-195** (compendium p.263; spec pI-87–pI-88) [result 3]: "Table 082 Terminal Transaction Number (length 004) mandatory"
- **VARINFO-RULE-196** (compendium p.263; spec pI-88) [result 4]: "TTN unique per Original (Estimated) Auth; identical value on all subsequent txns tied to that original until the IA series completes"
- **VARINFO-RULE-197** (compendium p.263; spec pI-88) [result 5]: "Table 082 optional (highly encouraged with Table 063); absence not an error"
- **VARINFO-RULE-167** (compendium p.262; spec pI-27) [result 6]: "Table 032 sub-table 11 → Reserved"
- **ADDINFO-RULE-046** (compendium p.264; spec pK-26) [result 7]: "I-049/18 = 0/1 or absent → not returned"
- **ADDINFO-RULE-051** (compendium p.264; spec pK-31) [result 8]: "MasterCard/Maestro + I-049/22 = Y → Table 038 Transaction Link ID (ans, 22, special characters allowed); otherwise absent"
- **ADDINFO-RULE-058** (compendium p.265; spec pK-30–pK-31) [result 9]: "Table 039 returned only when request had I-049/26"
- **ADDINFO-RULE-060** (compendium p.265; spec pK-33) [result 10]: "Table 044 Merchant Tran ID echoed only if I-049/25 = Y"
- **ADDINFO-RULE-061** (compendium p.265; spec pK-33) [result 11]: "Table 045 Applied Special Service (length 001, numeric) returned only if I-049/27 = Y"
- **ADDINFO-RULE-062** (compendium p.265; spec pK-33) [result 12]: "Table 046 Voyager Restriction Code (length 001, N1) returned only if I-049/28 = Y"
- **ADDINFO-RULE-063** (compendium p.265; spec pK-33–pK-34) [result 13]: "Table 047 Visa Category Code returned only for card type Visa with I-049/30 in request"
- **ATL105 2026-3, PDF p.92** [result 14]: "followed by the 4 digit Expiration Date (Storage format – YYMM)"
- **compendium p.274** [result 15]: "050 Valero Energy Corporation Proprietary"
- **CODE-RULE-052** (compendium p.292; spec p9-8) [result 16]: "Local totals: Purchase +count/+amount; Reversal −count/−amount; Merchandise Return +count/−amount"
- **compendium p.274** [result 17]: "050 Valero Energy Corporation Proprietary"
- **ELEM-A-RULE-036** (compendium p.80; spec p13-32) [result 21]: "Manually keyed card → expiration date MMYY in No. 12"
- **CODE-RULE-053** (compendium p.292; spec p9-8) [result 22]: "Grand total excludes AO, SV1, SV3, SV4, HD"
- **CODE-RULE-052** (compendium p.292; spec p9-8) [result 23]: "Merchandise Return +count/−amount"
- **ATL105 2026-3, PDF p.92** [result 26]: "followed by the 4 digit Expiration Date (Storage format – YYMM)"
- **compendium p.274** [result 27]: "050 Valero Energy Corporation Proprietary"
- **ATL105 2026-3, PDF p.142** [result 28]: "used to indicate category and subcategory data for Cardholder initiated transaction (CIT) and Merchant initiated transactions (MIT) for MasterCard card type"
- **VARINFO-RULE-044** (compendium p.258; spec pI-19) [result 29]: "EMV, internet (mCommerce, eCommerce, In-App) or COF txn → Table 030 present, 10 chars"
- **ATL105 2026-3, PDF p.142** [result 30]: "used to indicate category and subcategory data for Cardholder initiated transaction (CIT) and Merchant initiated transactions (MIT) for MasterCard card type"
- **ATL105 2026-3, PDF p.69** [result 31]: "PR Proprietary"
<!-- ATL105-KB:AI-REVIEW:END -->

<a id="appendix"></a>

## Appendix - run files checked, documents and how this sheet was produced

The run's `MANIFEST.json` lists 1,398 files with their SHA-256; 1,398 of them are in the folder. Files these test cases use:

| File | SHA-256 | Same as MANIFEST.json |
|---|---|---|
| [test_cases/test_cases.jsonl](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_cases/test_cases.jsonl) | `a3dcae8ee68e019c…` | yes |
| [test_data/TD-TC-024669.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024669.step1.purchase.json) | `5806b99e6a35e4e4…` | yes |
| [test_data/TD-TC-024669.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024669.step2.reversal.json) | `5b9ac76056b38cd2…` | yes |
| [test_data/TD-TC-024699.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024699.step1.purchase.json) | `c5cbf080ddfd370f…` | yes |
| [test_data/TD-TC-024699.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024699.step2.reversal.json) | `a64bf026dec31d56…` | yes |
| [test_data/TD-TC-024607.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024607.step1.purchase.json) | `5f035210b0ffc940…` | yes |
| [test_data/TD-TC-024607.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024607.step2.reversal.json) | `b1c9b76b214a012f…` | yes |
| [test_data/TD-TC-024729.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024729.step1.purchase.json) | `c2d68c17a971e087…` | yes |
| [test_data/TD-TC-024729.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024729.step2.reversal.json) | `035ac479ea5ce3a6…` | yes |
| [test_data/TD-TC-025020.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-025020.json) | `66b55a2b02322489…` | yes |
| [test_data/TD-TC-025022.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-025022.json) | `dfe3cd7184fb1e99…` | yes |
| [test_data/TD-TC-024818.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024818.step1.auth-only.json) | `e15620a8d328de4d…` | yes |
| [test_data/TD-TC-024818.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024818.step2.completion.json) | `42b010f9840eca76…` | yes |
| [test_data/TD-TC-024818.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024818.step3.totals.json) | `844b1af163e2d541…` | yes |
| [test_data/TD-TC-024831.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024831.step1.auth-only.json) | `e33c2e914995a254…` | yes |
| [test_data/TD-TC-024831.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024831.step2.completion.json) | `c0ca38cbc24a9bc5…` | yes |
| [test_data/TD-TC-024831.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024831.step3.totals.json) | `de47c94317729094…` | yes |
| [test_data/TD-TC-024596.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024596.step1.purchase.json) | `56ce013d7cd841bb…` | yes |
| [test_data/TD-TC-024596.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024596.step2.reversal.json) | `f119a38fac6095bc…` | yes |
| [test_data/TD-TC-024623.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024623.step1.purchase.json) | `04ee421a3438fa48…` | yes |
| [test_data/TD-TC-024623.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024623.step2.totals.json) | `0d58ad22a143d6b0…` | yes |
| [test_data/TD-TC-024627.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024627.json) | `09547b039f237627…` | yes |
| [test_data/TD-TC-024719.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024719.json) | `3a3a4f18a087f84b…` | yes |
| [test_data/TD-TC-024608.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024608.step1.purchase.json) | `34f927d2e36cd879…` | yes |
| [test_data/TD-TC-024608.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024608.step2.reversal.json) | `60c7ebb930fefb0b…` | yes |
| [test_data/TD-TC-024888.step1.moto-auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024888.step1.moto-auth-only.json) | `f8d061e1f190b944…` | yes |
| [test_data/TD-TC-024888.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024888.step2.completion.json) | `11dbf6cbf30b0cbb…` | yes |
| [test_data/TD-TC-024915.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024915.step1.return.json) | `7515135af965bdfe…` | yes |
| [test_data/TD-TC-024915.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/citi_proprietary/test_data/TD-TC-024915.step2.totals.json) | `d630d962f9db345d…` | yes |

The other 635 test data files of the run were read as well, for the checks across test cases (Sequence Number per terminal, identical requests).

| Document | What it is |
|---|---|
| [Result_MD_Folder/ATL105-TD-Validation-Summary.md](Result_MD_Folder/ATL105-TD-Validation-Summary.md) | Summary: every finding with the ATL105 section, PDF page, printed page and exact text, how to check it by hand and the fix |
| [Result_MD_Folder/TC-024669.md](Result_MD_Folder/TC-024669.md) | BR30_TS3_TC10: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-024699.md](Result_MD_Folder/TC-024699.md) | BR30_TS4_TC10: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-024607.md](Result_MD_Folder/TC-024607.md) | BR30_TS1_TC11: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-024729.md](Result_MD_Folder/TC-024729.md) | BR30_TS5_TC10: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-025020.md](Result_MD_Folder/TC-025020.md) | BR30_TS21_TC1: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-025022.md](Result_MD_Folder/TC-025022.md) | BR30_TS89_TC1: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-024818.md](Result_MD_Folder/TC-024818.md) | BR30_TS9_TC10: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-024831.md](Result_MD_Folder/TC-024831.md) | BR30_TS10_TC9: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-024596.md](Result_MD_Folder/TC-024596.md) | BR30_TS1_TC1: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-024623.md](Result_MD_Folder/TC-024623.md) | BR30_TS1_TC26: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-024627.md](Result_MD_Folder/TC-024627.md) | BR30_TS1_TC29: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-024719.md](Result_MD_Folder/TC-024719.md) | BR30_TS5_TC1: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-024608.md](Result_MD_Folder/TC-024608.md) | BR30_TS1_TC12: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-024888.md](Result_MD_Folder/TC-024888.md) | BR30_TS15_TC2: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-024915.md](Result_MD_Folder/TC-024915.md) | BR30_TS17_TC8: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Manual Validation/TC-024669-Manual-Validation.md](Manual%20Validation/TC-024669-Manual-Validation.md) | BR30_TS3_TC10: step-by-step manual validation guide with the ATL105 extracts |
| [Manual Validation/TC-024699-Manual-Validation.md](Manual%20Validation/TC-024699-Manual-Validation.md) | BR30_TS4_TC10: step-by-step manual validation guide with the ATL105 extracts |
| [Manual Validation/TC-024607-Manual-Validation.md](Manual%20Validation/TC-024607-Manual-Validation.md) | BR30_TS1_TC11: step-by-step manual validation guide with the ATL105 extracts |
| [Manual Validation/TC-024729-Manual-Validation.md](Manual%20Validation/TC-024729-Manual-Validation.md) | BR30_TS5_TC10: step-by-step manual validation guide with the ATL105 extracts |
| [Manual Validation/TC-025020-Manual-Validation.md](Manual%20Validation/TC-025020-Manual-Validation.md) | BR30_TS21_TC1: step-by-step manual validation guide with the ATL105 extracts |

Produced with (from `core-auth-ai-validation-framework/regression-artifact-validator`): `python knowledge_base/atl105_kb.py validate-run --run C:\Users\F5QGZOJ\Downloads\65_BR_dump_27_11\citi_proprietary --out "C:\Users\F5QGZOJ\OneDrive - Fiserv Corp\Desktop\TestAISol\core-auth-ai-validation-framework\regression-artifact-validator\65_BR_dump_27_11_output\citi_proprietary" --label 65BR-27-11 --compare-to mastercard_Credit_27_11_24:main:20261127-171107-62a3bc`. The validator ran on all 373 test cases of the run; this sheet covers the test cases above.

