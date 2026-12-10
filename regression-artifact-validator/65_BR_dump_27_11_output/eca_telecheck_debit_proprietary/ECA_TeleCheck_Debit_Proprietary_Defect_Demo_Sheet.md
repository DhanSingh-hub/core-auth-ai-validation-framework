# ECA/TeleCheck Debit Proprietary run 65BR-27-11: defect demo sheet for the BA review

> <!-- ATL105-KB:EASY-READ --> **Easier to read:** [ECA_TeleCheck_Debit_Proprietary_Defect_Sheet_Easy_Read.md](ECA_TeleCheck_Debit_Proprietary_Defect_Sheet_Easy_Read.md) lists only the defects, each with one example test case - test data, where the issue is, actual and expected value, what is wrong, and the ATL105 2026-3 PDF page to check it by hand. This sheet keeps the full technical detail.

## Purpose and scope

This sheet validates the AI-generated run `eca_telecheck_debit_proprietary` (main run, 373 test cases) with the ATL105 validator and the ATL105 v2026-5 knowledge base. It shows what changed since the previous recorded run, every defect the validator finds with all affected test cases, and the actual and expected test data of representative test cases. Every finding was produced by the ATL105 validator from the test case definitions and their test data files, every ATL105 text quoted here was found word for word on its PDF page, and every compendium rule cited was checked against the knowledge base.

| Item | Value |
|---|---|
| Run | [eca_telecheck_debit_proprietary](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/) - MasterCard Credit run of 27 Nov 2026, build `atl105-full-generated-10babe84cd` (only this run was used; its files were checked against the run's own MANIFEST.json - see the appendix) |
| Specification | BUYPASS Platform ATL105 Message Format Specifications, release 2026-4 (October 09, 2026) - the attached `BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-4 (1).pdf` |
| Test cases | [TC-026290](#tc-026290), [TC-026320](#tc-026320), [TC-026228](#tc-026228), [TC-026350](#tc-026350), [TC-026641](#tc-026641), [TC-026643](#tc-026643), [TC-026439](#tc-026439), [TC-026452](#tc-026452), [TC-026217](#tc-026217), [TC-026244](#tc-026244), [TC-026248](#tc-026248), [TC-026340](#tc-026340), [TC-026229](#tc-026229), [TC-026509](#tc-026509), [TC-026536](#tc-026536) |
| AI result | FAIL 15 |
| Readiness | 15 `pending_sme` |

- **TC** = test case: what the test says it will exercise (`test_cases.jsonl`, one test case per line).
- **TD** = test data: the request prepared for transmission to the host (`test_data/TD-TC-....json`).
- **DS** = data segment (Segment 100, 111, ...); **on the wire** = actually included in the transmitted request.
- **Element** = ATL105 data element (Chapter 13); **Table** = Variable Information table in Segment 111 (Appendix I).
- **FAIL** = must be fixed; **BLOCKED** = cannot run until a client or run-time value is supplied; **REVIEW** = to correct or to confirm with BUYPASS.

These are composition defects in the delivered test cases and test data, found by reading them against ATL105 - not observed production failures. No host transactions were executed for this review.

## What changed since the 27-11 run

The same validator (same ATL105 rules) was run on the 27-11 run (`mastercard_Credit_27_11_24`, 839 test cases, 1,440 test data files: FAIL 34 · BLOCKED 804 · REVIEW 1) and on this run (373 test cases, 663 test data files: FAIL 372 · BLOCKED 1), so the counts below can be compared. Both runs are recorded in the ATL105 knowledge base (run keys `mastercard_Credit_27_11_24:main:20261127-171107-62a3bc` and `eca_telecheck_debit_proprietary:main:20261130-174118-d7fe6b`). A regenerated run changes test case ids, names and scenario numbers, so the defects are compared by kind.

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

[TC-026290](#tc-026290), [TC-026291](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L68), [TC-026292](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L69), [TC-026293](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L70), [TC-026298](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L74), [TC-026299](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L75), [TC-026300](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L76), [TC-026301](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L77), [TC-026302](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L78), [TC-026303](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L79), [TC-026304](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L80), [TC-026305](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L81), [TC-026320](#tc-026320), [TC-026321](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L95), [TC-026322](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L96), [TC-026323](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L97), [TC-026328](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L101), [TC-026329](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L102), [TC-026330](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L103), [TC-026331](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L104), [TC-026332](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L105), [TC-026333](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L106), [TC-026334](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L107), [TC-026335](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L108), [TC-026350](#tc-026350), [TC-026351](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L122), [TC-026352](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L123), [TC-026353](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L124), [TC-026356](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L127), [TC-026357](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L128), [TC-026358](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L129), [TC-026359](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L130), [TC-026360](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L131), [TC-026361](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L132), [TC-026362](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L133), [TC-026363](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L134), [TC-026400](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L166), [TC-026402](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L168), [TC-026403](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L169), [TC-026404](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L170), [TC-026405](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L171), [TC-026407](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L173), [TC-026408](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L174), [TC-026409](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L175), [TC-026410](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L176), [TC-026411](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L177), [TC-026412](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L178), [TC-026417](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L181), [TC-026418](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L182), [TC-026419](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L183), [TC-026420](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L184), [TC-026422](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L186), [TC-026423](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L187), [TC-026424](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L188), [TC-026425](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L189), [TC-026426](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L190), [TC-026427](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L191), [TC-026461](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L220), [TC-026462](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L221), [TC-026474](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L231), [TC-026475](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L232), [TC-026487](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L242), [TC-026488](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L243), [TC-026549](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L294), [TC-026550](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L295), [TC-026551](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L296), [TC-026552](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L297), [TC-026553](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L298), [TC-026558](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L301), [TC-026559](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L302), [TC-026560](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L303), [TC-026561](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L304), [TC-026562](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L305), [TC-026567](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L308), [TC-026568](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L309), [TC-026569](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L310), [TC-026570](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L311), [TC-026571](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L312), [TC-026618](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L343), [TC-026621](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L345)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-026290](#tc-026290) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L67)) | `pending_sme` | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-026290.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026290.step1.purchase.json), [TD-TC-026290.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026290.step2.reversal.json) |
| [TC-026320](#tc-026320) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L94)) | `pending_sme` | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-026320.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026320.step1.purchase.json), [TD-TC-026320.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026320.step2.reversal.json) |
| [TC-026350](#tc-026350) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L121)) | `pending_sme` | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-026350.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026350.step1.purchase.json), [TD-TC-026350.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026350.step2.reversal.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-026290 | 2 | [TD-TC-026290.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026290.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `1027` | Card Discretionary Block Data is not valid |
| TC-026320 | 2 | [TD-TC-026320.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026320.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `0831` | Card Discretionary Block Data is not valid |
| TC-026350 | 2 | [TD-TC-026350.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026350.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `0129` | Card Discretionary Block Data is not valid |

### Expected behavior

- `CardDiscretionaryBlockData` = `2710` - the expiry as YYMM (the original's MMYY `1027` with month and year swapped), as every follow-on transaction sends it.

### Why this is a defect

- Note: test_data_meta/TD-TC-026290.step2.reversal.meta.json declares CardDiscretionaryBlockData as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '1027' (October 2027). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '2710'; the file repeats '1027', which read as YYMM is month '27' - not a valid month.
- Note: test_data_meta/TD-TC-026320.step2.reversal.meta.json declares CardDiscretionaryBlockData as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '0831' (August 2031). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '3108'; the file repeats '0831', which read as YYMM is month '31' - not a valid month.
- Note: test_data_meta/TD-TC-026350.step2.reversal.meta.json declares CardDiscretionaryBlockData as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '0129' (January 2029). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '2901'; the file repeats '0129', which read as YYMM is month '29' - not a valid month.

**BA explanation:** "A reversal, time-out reversal, cancellation or void is built from the card data stored with the original transaction, and ATL105 sends that card data as Account Number = YYMM. These follow-on steps copy the keyed MMYY expiry of the original (for example 0131 = January 2031), which read as YYMM is month 31. The follow-on can be rejected or not matched for a reason the test does not intend."

### Acceptance criteria

- Every follow-on step of a keyed original (Table 005 entry mode 01) sends the expiry as YYMM: month and year of the original's MMYY swapped (0131 -> 3101).
- The Segment 100 length does not change (4 characters either way).
- A regression check compares the follow-on expiry with the original's MMYY.

**Specification reference (ATL105, word for word):**

- Section 10.1.8.2 Track Support Requirements, PDF p.94 (printed 10-15): "The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date (Storage format – YYMM)." ([ATL105 text line 4564](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L4564))
- Section 10.1.1.2 Track Support, PDF p.81 (printed 10-2): "All follow-up transactions should use truncated Track 2 or truncated Track 2 facsimile." ([ATL105 text line 4062](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L4062))

**Test data excerpt - [TC-026290](#tc-026290), step 2, `TD-TC-026290.step2.reversal.json` (selected fields, actual then expected):**

```jsonc
// actual - line 15
"CardDiscretionaryBlockData": "1027",
// expected
"CardDiscretionaryBlockData": "2710",  // INFO: the wire message sends AccountNumber '=' this value: 5560839525250686=1027; D-16: expiry as YYMM - the original's MMYY 1027 with month and year swapped (follow-on transaction, Section 10.1.8.2); I-12: Client to supply the value; recalculate the segment length when it is filled in.
```

<a id="d2"></a>

## Defect 2: Other negative tests that break a second rule besides the one under test

**Priority:** High · **Kind:** Test data defect · **Test cases:** 8 shown (103 in the run) · **Defect id:** D-09 (also in 27-11 (3 test cases))

<details><summary>All 103 test cases of the run with this defect (click to expand)</summary>

[TC-026228](#tc-026228), [TC-026229](#tc-026229), [TC-026230](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L13), [TC-026231](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L14), [TC-026238](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L20), [TC-026239](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L21), [TC-026249](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L30), [TC-026260](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L40), [TC-026261](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L41), [TC-026262](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L42), [TC-026263](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L43), [TC-026270](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L49), [TC-026271](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L50), [TC-026290](#tc-026290), [TC-026291](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L68), [TC-026292](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L69), [TC-026293](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L70), [TC-026300](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L76), [TC-026301](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L77), [TC-026320](#tc-026320), [TC-026321](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L95), [TC-026322](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L96), [TC-026323](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L97), [TC-026330](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L103), [TC-026331](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L104), [TC-026350](#tc-026350), [TC-026351](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L122), [TC-026352](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L123), [TC-026353](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L124), [TC-026358](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L129), [TC-026359](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L130), [TC-026380](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L148), [TC-026381](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L149), [TC-026382](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L150), [TC-026383](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L151), [TC-026390](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L157), [TC-026391](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L158), [TC-026402](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L168), [TC-026403](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L169), [TC-026404](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L170), [TC-026405](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L171), [TC-026409](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L175), [TC-026410](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L176), [TC-026417](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L181), [TC-026418](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L182), [TC-026419](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L183), [TC-026420](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L184), [TC-026424](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L188), [TC-026425](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L189), [TC-026432](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L195), [TC-026433](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L196), [TC-026442](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L204), [TC-026445](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L206), [TC-026446](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L207), [TC-026455](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L215), [TC-026458](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L217), [TC-026459](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L218), [TC-026468](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L226), [TC-026471](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L228), [TC-026472](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L229), [TC-026481](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L237), [TC-026484](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L239), [TC-026485](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L240), [TC-026493](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L248), [TC-026496](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L250), [TC-026497](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L251), [TC-026506](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L259), [TC-026509](#tc-026509), [TC-026510](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L262), [TC-026515](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L266), [TC-026517](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L267), [TC-026518](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L268), [TC-026519](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L269), [TC-026520](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L270), [TC-026522](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L272), [TC-026523](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L273), [TC-026527](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L277), [TC-026531](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L280), [TC-026532](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L281), [TC-026534](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L283), [TC-026540](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L287), [TC-026541](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L288), [TC-026543](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L290), [TC-026549](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L294), [TC-026550](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L295), [TC-026552](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L297), [TC-026558](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L301), [TC-026559](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L302), [TC-026561](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L304), [TC-026567](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L308), [TC-026568](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L309), [TC-026570](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L311), [TC-026575](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L315), [TC-026576](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L316), [TC-026578](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L318), [TC-026612](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L339), [TC-026615](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L341), [TC-026618](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L343), [TC-026621](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L345), [TC-026624](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L347), [TC-026641](#tc-026641), [TC-026642](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L359), [TC-026643](#tc-026643)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-026290](#tc-026290) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L67)) | `pending_sme` | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-026290.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026290.step1.purchase.json), [TD-TC-026290.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026290.step2.reversal.json) |
| [TC-026320](#tc-026320) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L94)) | `pending_sme` | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-026320.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026320.step1.purchase.json), [TD-TC-026320.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026320.step2.reversal.json) |
| [TC-026228](#tc-026228) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L11)) | `pending_sme` | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-026228.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026228.step1.purchase.json), [TD-TC-026228.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026228.step2.reversal.json) |
| [TC-026350](#tc-026350) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L121)) | `pending_sme` | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-026350.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026350.step1.purchase.json), [TD-TC-026350.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026350.step2.reversal.json) |
| [TC-026641](#tc-026641) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L358)) | `pending_sme` | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary MERCHANT 01 POS Credential on File Merchandise Return Required field Sequence Number sent empty → declined | Required field Sequence Number sent empty | [TD-TC-026641.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026641.json) |
| [TC-026643](#tc-026643) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L360)) | `pending_sme` | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary SAMPLE Petroleum POS Magnetic Stripe Merchandise Return Required field Prompt Code omitted → declined | Required field Prompt Code omitted | [TD-TC-026643.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026643.json) |
| [TC-026229](#tc-026229) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L12)) | `pending_sme` | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Terminal Identifier not matching the original -> declined | [TD-TC-026229.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026229.step1.purchase.json), [TD-TC-026229.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026229.step2.reversal.json) |
| [TC-026509](#tc-026509) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L261)) | `pending_sme` | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only, then Mail/Phone Purchase with Sequence Number different from the original → declined (to confirm) | Single rule broken: Mail/Phone Authorization Only -> Mail/Phone Purchase with Sequence Number not matching the original -> declined | [TD-TC-026509.step1.moto-auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026509.step1.moto-auth-only.json), [TD-TC-026509.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026509.step2.completion.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-026290 | 1 | [TD-TC-026290.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026290.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | `0050` | Prompt Code is not valid |
| TC-026290 | 2 | [TD-TC-026290.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026290.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | `8050` | Prompt Code is not valid |
| TC-026320 | 1 | [TD-TC-026320.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026320.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | `0050` | Prompt Code is not valid |
| TC-026320 | 2 | [TD-TC-026320.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026320.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | `8050` | Prompt Code is not valid |
| TC-026228 | 1 | [TD-TC-026228.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026228.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | `0050` | Prompt Code is not valid |
| TC-026228 | 2 | [TD-TC-026228.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026228.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | `8050` | Prompt Code is not valid |
| TC-026350 | 1 | [TD-TC-026350.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026350.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | `0050` | Prompt Code is not valid |
| TC-026350 | 1 | [TD-TC-026350.step1.purchase.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026350.step1.purchase.json#L27) → `Variable Information Data Segment` | `tables sent: 005, 031, 030, 032, 049` | The Credential on File indicators are missing |
| TC-026350 | 2 | [TD-TC-026350.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026350.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | `8050` | Prompt Code is not valid |
| TC-026350 | 2 | [TD-TC-026350.step2.reversal.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026350.step2.reversal.json#L27) → `Variable Information Data Segment` | `tables sent: 005, 031, 030, 032, 049` | The Credential on File indicators are missing |
| TC-026641 | 1 | [TD-TC-026641.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026641.json#L10) → `Standard Message Data Segment → PromptCode` | `7050` | Prompt Code is not valid |
| TC-026641 | 1 | [TD-TC-026641.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026641.json#L27) → `Variable Information Data Segment` | `tables sent: 005, 031` | Table 030 (POS Condition Code) is missing |
| TC-026641 | 1 | [TD-TC-026641.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026641.json#L27) → `Variable Information Data Segment` | `tables sent: 005, 031` | The Credential on File indicators are missing |
| TC-026643 | 1 | [TD-TC-026643.json line 24](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026643.json#L24) → `Variable Information Data Segment → VariableInformationSection[0]` | `021` | Table 005 value is not valid |
| TC-026229 | 1 | [TD-TC-026229.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026229.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | `0050` | Prompt Code is not valid |
| TC-026229 | 2 | [TD-TC-026229.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026229.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | `8050` | Prompt Code is not valid |
| TC-026509 | 1 | [TD-TC-026509.step1.moto-auth-only.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026509.step1.moto-auth-only.json#L10) → `Standard Message Data Segment → PromptCode` | `B050` | Prompt Code is not valid |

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

**Test data excerpt - [TC-026290](#tc-026290), step 1, `TD-TC-026290.step1.purchase.json` (selected fields, actual then expected):**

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

[TC-026439](#tc-026439), [TC-026440](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L203), [TC-026452](#tc-026452), [TC-026453](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L214), [TC-026465](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L224), [TC-026466](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L225), [TC-026478](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L235), [TC-026479](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L236), [TC-026491](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L246), [TC-026492](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L247), [TC-026503](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L257), [TC-026504](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L258), [TC-026512](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L264), [TC-026513](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L265), [TC-026525](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L275), [TC-026526](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L276), [TC-026535](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L284), [TC-026544](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L291), [TC-026553](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L298), [TC-026562](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L305), [TC-026571](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L312), [TC-026579](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L319)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-026439](#tc-026439) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L202)) | `pending_sme` | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-026439.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026439.step1.auth-only.json), [TD-TC-026439.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026439.step2.completion.json), [TD-TC-026439.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026439.step3.totals.json) |
| [TC-026452](#tc-026452) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L213)) | `pending_sme` | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-026452.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026452.step1.auth-only.json), [TD-TC-026452.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026452.step2.completion.json), [TD-TC-026452.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026452.step3.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-026439 | 3 | [TD-TC-026439.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026439.step3.totals.json#L5) → `Totals Data Segment` | `count 00001, amount 00000000, grand total 00000000` | The totals do not match the transactions of the flow |
| TC-026452 | 3 | [TD-TC-026452.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026452.step3.totals.json#L5) → `Totals Data Segment` | `count 00001, amount 00000000, grand total 00000000` | The totals do not match the transactions of the flow |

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

**Test data excerpt - [TC-026439](#tc-026439), step 3, `TD-TC-026439.step3.totals.json` (selected fields, actual then expected):**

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

[TC-026217](#tc-026217), [TC-026218](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L2), [TC-026219](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L3), [TC-026220](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L4), [TC-026221](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L5), [TC-026222](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L6), [TC-026224](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L7), [TC-026225](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L8), [TC-026226](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L9), [TC-026227](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L10), [TC-026228](#tc-026228), [TC-026229](#tc-026229), [TC-026230](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L13), [TC-026231](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L14), [TC-026232](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L15), [TC-026234](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L16), [TC-026235](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L17), [TC-026236](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L18), [TC-026237](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L19), [TC-026238](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L20), [TC-026239](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L21), [TC-026240](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L22), [TC-026241](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L23), [TC-026242](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L24), [TC-026243](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L25), [TC-026244](#tc-026244), [TC-026245](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L27), [TC-026246](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L28), [TC-026248](#tc-026248), [TC-026249](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L30), [TC-026250](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L31), [TC-026251](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L32), [TC-026252](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L33), [TC-026253](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L34), [TC-026254](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L35), [TC-026256](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L36), [TC-026257](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L37), [TC-026258](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L38), [TC-026259](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L39), [TC-026260](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L40), [TC-026261](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L41), [TC-026262](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L42), [TC-026263](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L43), [TC-026264](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L44), [TC-026266](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L45), [TC-026267](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L46), [TC-026268](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L47), [TC-026269](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L48), [TC-026270](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L49), [TC-026271](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L50), [TC-026272](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L51), [TC-026273](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L52), [TC-026274](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L53), [TC-026275](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L54), [TC-026276](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L55), [TC-026277](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L56), [TC-026278](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L57), [TC-026280](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L58), [TC-026281](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L59), [TC-026282](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L60), [TC-026283](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L61), [TC-026284](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L62), [TC-026286](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L63), [TC-026287](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L64), [TC-026288](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L65), [TC-026289](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L66), [TC-026290](#tc-026290), [TC-026291](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L68), [TC-026292](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L69), [TC-026293](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L70), [TC-026294](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L71), [TC-026296](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L72), [TC-026297](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L73), [TC-026298](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L74), [TC-026299](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L75), [TC-026300](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L76), [TC-026301](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L77), [TC-026302](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L78), [TC-026303](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L79), [TC-026304](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L80), [TC-026305](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L81), [TC-026306](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L82), [TC-026307](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L83), [TC-026308](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L84), [TC-026310](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L85), [TC-026311](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L86), [TC-026312](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L87), [TC-026313](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L88), [TC-026314](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L89), [TC-026316](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L90), [TC-026317](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L91), [TC-026318](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L92), [TC-026319](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L93), [TC-026320](#tc-026320), [TC-026321](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L95), [TC-026322](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L96), [TC-026323](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L97), [TC-026324](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L98), [TC-026326](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L99), [TC-026327](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L100), [TC-026328](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L101), [TC-026329](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L102), [TC-026330](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L103), [TC-026331](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L104), [TC-026332](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L105), [TC-026333](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L106), [TC-026334](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L107), [TC-026335](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L108), [TC-026336](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L109), [TC-026337](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L110), [TC-026338](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L111), [TC-026340](#tc-026340), [TC-026341](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L113), [TC-026342](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L114), [TC-026343](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L115), [TC-026344](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L116), [TC-026346](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L117), [TC-026347](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L118), [TC-026348](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L119), [TC-026349](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L120), [TC-026350](#tc-026350), [TC-026351](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L122), [TC-026352](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L123), [TC-026353](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L124), [TC-026354](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L125), [TC-026355](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L126), [TC-026356](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L127), [TC-026357](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L128), [TC-026358](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L129), [TC-026359](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L130), [TC-026360](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L131), [TC-026361](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L132), [TC-026362](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L133), [TC-026363](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L134), [TC-026364](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L135), [TC-026365](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L136), [TC-026366](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L137), [TC-026369](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L138), [TC-026370](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L139), [TC-026371](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L140), [TC-026372](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L141), [TC-026373](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L142), [TC-026374](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L143), [TC-026376](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L144), [TC-026377](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L145), [TC-026378](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L146), [TC-026379](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L147), [TC-026380](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L148), [TC-026381](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L149), [TC-026382](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L150), [TC-026383](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L151), [TC-026384](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L152), [TC-026386](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L153), [TC-026387](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L154), [TC-026388](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L155), [TC-026389](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L156), [TC-026390](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L157), [TC-026391](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L158), [TC-026392](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L159), [TC-026393](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L160), [TC-026394](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L161), [TC-026395](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L162), [TC-026396](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L163), [TC-026397](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L164), [TC-026398](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L165), [TC-026400](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L166), [TC-026401](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L167), [TC-026402](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L168), [TC-026403](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L169), [TC-026404](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L170), [TC-026405](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L171), [TC-026406](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L172), [TC-026407](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L173), [TC-026408](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L174), [TC-026409](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L175), [TC-026410](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L176), [TC-026411](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L177), [TC-026412](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L178), [TC-026413](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L179), [TC-026416](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L180), [TC-026417](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L181), [TC-026418](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L182), [TC-026419](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L183), [TC-026420](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L184), [TC-026421](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L185), [TC-026422](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L186), [TC-026423](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L187), [TC-026424](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L188), [TC-026425](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L189), [TC-026426](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L190), [TC-026427](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L191), [TC-026428](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L192), [TC-026430](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L193), [TC-026431](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L194), [TC-026432](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L195), [TC-026433](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L196), [TC-026434](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L197), [TC-026435](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L198), [TC-026436](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L199), [TC-026437](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L200), [TC-026438](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L201), [TC-026439](#tc-026439), [TC-026440](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L203), [TC-026442](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L204), [TC-026444](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L205), [TC-026445](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L206), [TC-026446](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L207), [TC-026447](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L208), [TC-026448](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L209), [TC-026449](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L210), [TC-026450](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L211), [TC-026451](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L212), [TC-026452](#tc-026452), [TC-026453](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L214), [TC-026455](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L215), [TC-026457](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L216), [TC-026458](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L217), [TC-026459](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L218), [TC-026460](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L219), [TC-026461](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L220), [TC-026462](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L221), [TC-026463](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L222), [TC-026464](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L223), [TC-026465](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L224), [TC-026466](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L225), [TC-026468](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L226), [TC-026470](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L227), [TC-026471](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L228), [TC-026472](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L229), [TC-026473](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L230), [TC-026474](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L231), [TC-026475](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L232), [TC-026476](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L233), [TC-026477](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L234), [TC-026478](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L235), [TC-026479](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L236), [TC-026481](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L237), [TC-026483](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L238), [TC-026484](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L239), [TC-026485](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L240), [TC-026486](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L241), [TC-026487](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L242), [TC-026488](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L243), [TC-026489](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L244), [TC-026490](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L245), [TC-026491](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L246), [TC-026492](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L247), [TC-026493](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L248), [TC-026495](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L249), [TC-026496](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L250) and 122 more - every one is in [Defects_in_the_run.csv](Defects_in_the_run.csv)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-026290](#tc-026290) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L67)) | `pending_sme` | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-026290.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026290.step1.purchase.json), [TD-TC-026290.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026290.step2.reversal.json) |
| [TC-026320](#tc-026320) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L94)) | `pending_sme` | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-026320.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026320.step1.purchase.json), [TD-TC-026320.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026320.step2.reversal.json) |
| [TC-026228](#tc-026228) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L11)) | `pending_sme` | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-026228.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026228.step1.purchase.json), [TD-TC-026228.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026228.step2.reversal.json) |
| [TC-026350](#tc-026350) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L121)) | `pending_sme` | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-026350.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026350.step1.purchase.json), [TD-TC-026350.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026350.step2.reversal.json) |
| [TC-026641](#tc-026641) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L358)) | `pending_sme` | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary MERCHANT 01 POS Credential on File Merchandise Return Required field Sequence Number sent empty → declined | Required field Sequence Number sent empty | [TD-TC-026641.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026641.json) |
| [TC-026643](#tc-026643) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L360)) | `pending_sme` | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary SAMPLE Petroleum POS Magnetic Stripe Merchandise Return Required field Prompt Code omitted → declined | Required field Prompt Code omitted | [TD-TC-026643.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026643.json) |
| [TC-026439](#tc-026439) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L202)) | `pending_sme` | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-026439.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026439.step1.auth-only.json), [TD-TC-026439.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026439.step2.completion.json), [TD-TC-026439.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026439.step3.totals.json) |
| [TC-026452](#tc-026452) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L213)) | `pending_sme` | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-026452.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026452.step1.auth-only.json), [TD-TC-026452.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026452.step2.completion.json), [TD-TC-026452.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026452.step3.totals.json) |
| [TC-026217](#tc-026217) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L1)) | `pending_sme` | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved | Happy path: Purchase/Capture (returns Universal Unique Identifier) -> Purchase Reversal sending Table 029 Universal Unique Identifier | [TD-TC-026217.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026217.step1.purchase.json), [TD-TC-026217.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026217.step2.reversal.json) |
| [TC-026244](#tc-026244) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L26)) | `pending_sme` | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture approved -> Totals Request | [TD-TC-026244.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026244.step1.purchase.json), [TD-TC-026244.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026244.step2.totals.json) |
| [TC-026248](#tc-026248) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L29)) | `pending_sme` | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → approved | Happy path: Cancellation as described on p.85 (support to confirm) | [TD-TC-026248.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026248.json) |
| [TC-026340](#tc-026340) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L112)) | `pending_sme` | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved | Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information | [TD-TC-026340.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026340.json) |
| + 3 more: [TC-026229](#tc-026229), [TC-026509](#tc-026509), [TC-026536](#tc-026536) | | | | |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-026290 | - | [TD-TC-026290.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026290.step1.purchase.json#L9), [TD-TC-026290.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026290.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-026320 | - | [TD-TC-026320.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026320.step1.purchase.json#L9), [TD-TC-026320.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026320.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-026228 | - | [TD-TC-026228.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026228.step1.purchase.json#L9), [TD-TC-026228.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026228.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-026350 | - | [TD-TC-026350.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026350.step1.purchase.json#L9), [TD-TC-026350.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026350.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-026641 | - | [TD-TC-026641.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026641.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-026643 | - | [TD-TC-026643.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026643.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `KC47645707001` | The Terminal Identifier is a placeholder |
| TC-026439 | - | [TD-TC-026439.step1.auth-only.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026439.step1.auth-only.json#L9), [TD-TC-026439.step2.completion.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026439.step2.completion.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-026452 | - | [TD-TC-026452.step1.auth-only.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026452.step1.auth-only.json#L9), [TD-TC-026452.step2.completion.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026452.step2.completion.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-026217 | - | [TD-TC-026217.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026217.step1.purchase.json#L9), [TD-TC-026217.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026217.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-026244 | - | [TD-TC-026244.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026244.step1.purchase.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-026248 | - | [TD-TC-026248.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026248.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-026340 | - | [TD-TC-026340.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026340.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-026229 | - | [TD-TC-026229.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026229.step1.purchase.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-026509 | - | [TD-TC-026509.step1.moto-auth-only.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026509.step1.moto-auth-only.json#L9), [TD-TC-026509.step2.completion.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026509.step2.completion.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-026536 | - | [TD-TC-026536.step1.return.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026536.step1.return.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |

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

**Test data excerpt - [TC-026290](#tc-026290), step 1, `TD-TC-026290.step1.purchase.json` (selected fields, actual then expected):**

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

[TC-026217](#tc-026217), [TC-026218](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L2), [TC-026219](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L3), [TC-026220](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L4), [TC-026221](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L5), [TC-026222](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L6), [TC-026224](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L7), [TC-026225](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L8), [TC-026226](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L9), [TC-026227](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L10), [TC-026232](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L15), [TC-026234](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L16), [TC-026235](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L17), [TC-026236](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L18), [TC-026237](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L19), [TC-026240](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L22), [TC-026241](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L23), [TC-026242](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L24), [TC-026243](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L25), [TC-026244](#tc-026244), [TC-026245](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L27), [TC-026246](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L28), [TC-026248](#tc-026248), [TC-026250](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L31), [TC-026251](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L32), [TC-026252](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L33), [TC-026253](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L34), [TC-026254](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L35), [TC-026256](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L36), [TC-026257](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L37), [TC-026258](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L38), [TC-026259](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L39), [TC-026264](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L44), [TC-026266](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L45), [TC-026267](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L46), [TC-026268](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L47), [TC-026269](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L48), [TC-026272](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L51), [TC-026273](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L52), [TC-026274](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L53), [TC-026275](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L54), [TC-026276](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L55), [TC-026277](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L56), [TC-026278](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L57), [TC-026280](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L58), [TC-026281](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L59), [TC-026282](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L60), [TC-026283](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L61), [TC-026284](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L62), [TC-026286](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L63), [TC-026287](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L64), [TC-026288](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L65), [TC-026289](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L66), [TC-026294](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L71), [TC-026296](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L72), [TC-026297](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L73), [TC-026298](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L74), [TC-026299](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L75), [TC-026302](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L78), [TC-026303](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L79), [TC-026304](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L80), [TC-026305](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L81), [TC-026306](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L82), [TC-026307](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L83), [TC-026308](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L84), [TC-026310](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L85), [TC-026311](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L86), [TC-026312](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L87), [TC-026313](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L88), [TC-026314](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L89), [TC-026316](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L90), [TC-026317](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L91), [TC-026318](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L92), [TC-026319](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L93), [TC-026324](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L98), [TC-026326](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L99), [TC-026327](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L100), [TC-026328](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L101), [TC-026329](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L102), [TC-026332](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L105), [TC-026333](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L106), [TC-026334](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L107), [TC-026335](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L108), [TC-026336](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L109), [TC-026337](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L110), [TC-026338](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L111), [TC-026340](#tc-026340), [TC-026341](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L113), [TC-026342](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L114), [TC-026343](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L115), [TC-026344](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L116), [TC-026346](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L117), [TC-026347](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L118), [TC-026348](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L119), [TC-026349](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L120), [TC-026354](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L125), [TC-026355](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L126), [TC-026356](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L127), [TC-026357](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L128), [TC-026360](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L131), [TC-026361](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L132), [TC-026362](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L133), [TC-026363](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L134), [TC-026364](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L135), [TC-026365](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L136), [TC-026366](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L137), [TC-026369](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L138), [TC-026370](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L139), [TC-026371](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L140), [TC-026372](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L141), [TC-026373](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L142), [TC-026374](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L143), [TC-026376](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L144), [TC-026377](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L145), [TC-026378](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L146), [TC-026379](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L147), [TC-026384](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L152), [TC-026386](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L153), [TC-026387](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L154), [TC-026388](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L155), [TC-026389](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L156), [TC-026392](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L159), [TC-026393](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L160), [TC-026394](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L161), [TC-026395](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L162), [TC-026396](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L163), [TC-026397](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L164), [TC-026398](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L165), [TC-026400](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L166), [TC-026401](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L167), [TC-026406](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L172), [TC-026407](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L173), [TC-026408](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L174), [TC-026411](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L177), [TC-026412](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L178), [TC-026413](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L179), [TC-026416](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L180), [TC-026421](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L185), [TC-026422](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L186), [TC-026423](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L187), [TC-026426](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L190), [TC-026427](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L191), [TC-026428](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L192), [TC-026430](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L193), [TC-026431](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L194), [TC-026434](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L197), [TC-026435](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L198), [TC-026436](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L199), [TC-026437](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L200), [TC-026438](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L201), [TC-026439](#tc-026439), [TC-026440](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L203), [TC-026444](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L205), [TC-026447](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L208), [TC-026448](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L209), [TC-026449](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L210), [TC-026450](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L211), [TC-026451](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L212), [TC-026452](#tc-026452), [TC-026453](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L214), [TC-026457](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L216), [TC-026460](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L219), [TC-026461](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L220), [TC-026462](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L221), [TC-026463](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L222), [TC-026464](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L223), [TC-026465](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L224), [TC-026466](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L225), [TC-026470](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L227), [TC-026473](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L230), [TC-026474](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L231), [TC-026475](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L232), [TC-026476](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L233), [TC-026477](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L234), [TC-026478](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L235), [TC-026479](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L236), [TC-026483](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L238), [TC-026486](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L241), [TC-026487](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L242), [TC-026488](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L243), [TC-026489](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L244), [TC-026490](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L245), [TC-026491](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L246), [TC-026492](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L247), [TC-026495](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L249), [TC-026498](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L252), [TC-026499](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L253), [TC-026500](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L254), [TC-026501](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L255), [TC-026502](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L256), [TC-026503](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L257), [TC-026504](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L258), [TC-026508](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L260), [TC-026511](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L263), [TC-026512](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L264), [TC-026513](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L265), [TC-026521](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L271), [TC-026524](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L274), [TC-026525](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L275), [TC-026526](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L276), [TC-026529](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L278), [TC-026530](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L279), [TC-026533](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L282), [TC-026535](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L284), [TC-026536](#tc-026536), [TC-026539](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L286), [TC-026542](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L289), [TC-026544](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L291), [TC-026545](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L292), [TC-026548](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L293), [TC-026551](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L296), [TC-026553](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L298), [TC-026554](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L299), [TC-026557](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L300), [TC-026560](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L303), [TC-026562](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L305), [TC-026563](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L306), [TC-026566](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L307), [TC-026569](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L310), [TC-026571](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L312), [TC-026572](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L313), [TC-026574](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L314), [TC-026577](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L317), [TC-026579](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L319), [TC-026580](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L320), [TC-026583](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L321), [TC-026584](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L322), [TC-026587](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L323), [TC-026588](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L324), [TC-026591](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L325), [TC-026592](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L326), [TC-026595](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L327), [TC-026596](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L328), [TC-026599](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L329), [TC-026600](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L330), [TC-026602](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L331), [TC-026603](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L332), [TC-026606](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L333), [TC-026607](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L334), [TC-026608](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L335), [TC-026609](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L336), [TC-026610](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L337), [TC-026611](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L338), [TC-026614](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L340), [TC-026617](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L342), [TC-026620](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L344), [TC-026623](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L346), [TC-026626](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L348), [TC-026628](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L349), [TC-026630](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L350) and 19 more - every one is in [Defects_in_the_run.csv](Defects_in_the_run.csv)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-026439](#tc-026439) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L202)) | `pending_sme` | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-026439.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026439.step1.auth-only.json), [TD-TC-026439.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026439.step2.completion.json), [TD-TC-026439.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026439.step3.totals.json) |
| [TC-026452](#tc-026452) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L213)) | `pending_sme` | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-026452.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026452.step1.auth-only.json), [TD-TC-026452.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026452.step2.completion.json), [TD-TC-026452.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026452.step3.totals.json) |
| [TC-026217](#tc-026217) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L1)) | `pending_sme` | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved | Happy path: Purchase/Capture (returns Universal Unique Identifier) -> Purchase Reversal sending Table 029 Universal Unique Identifier | [TD-TC-026217.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026217.step1.purchase.json), [TD-TC-026217.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026217.step2.reversal.json) |
| [TC-026244](#tc-026244) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L26)) | `pending_sme` | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture approved -> Totals Request | [TD-TC-026244.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026244.step1.purchase.json), [TD-TC-026244.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026244.step2.totals.json) |
| [TC-026248](#tc-026248) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L29)) | `pending_sme` | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → approved | Happy path: Cancellation as described on p.85 (support to confirm) | [TD-TC-026248.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026248.json) |
| [TC-026340](#tc-026340) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L112)) | `pending_sme` | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved | Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information | [TD-TC-026340.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026340.json) |
| [TC-026536](#tc-026536) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L285)) | `pending_sme` | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return approved -> Totals Request | [TD-TC-026536.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026536.step1.return.json), [TD-TC-026536.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026536.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-026439 | 1 | [TD-TC-026439.step1.auth-only.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026439.step1.auth-only.json#L10) → `Standard Message Data Segment → PromptCode` | `3050` | Prompt Code is not valid |
| TC-026439 | 2 | [TD-TC-026439.step2.completion.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026439.step2.completion.json#L10) → `Standard Message Data Segment → PromptCode` | `0050` | Prompt Code is not valid |
| TC-026439 | 3 | [TD-TC-026439.step3.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026439.step3.totals.json#L20) → `Totals Data Segment → CardLabel` | `PR  ` | Card Label (Totals) is not valid |
| TC-026452 | 1 | [TD-TC-026452.step1.auth-only.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026452.step1.auth-only.json#L10) → `Standard Message Data Segment → PromptCode` | `3050` | Prompt Code is not valid |
| TC-026452 | 2 | [TD-TC-026452.step2.completion.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026452.step2.completion.json#L10) → `Standard Message Data Segment → PromptCode` | `0050` | Prompt Code is not valid |
| TC-026452 | 3 | [TD-TC-026452.step3.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026452.step3.totals.json#L20) → `Totals Data Segment → CardLabel` | `PR  ` | Card Label (Totals) is not valid |
| TC-026217 | 1 | [TD-TC-026217.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026217.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | `0050` | Prompt Code is not valid |
| TC-026217 | 2 | [TD-TC-026217.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026217.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | `8050` | Prompt Code is not valid |
| TC-026244 | 1 | [TD-TC-026244.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026244.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | `0050` | Prompt Code is not valid |
| TC-026244 | 2 | [TD-TC-026244.step2.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026244.step2.totals.json#L20) → `Totals Data Segment → CardLabel` | `PR  ` | Card Label (Totals) is not valid |
| TC-026248 | 1 | [TD-TC-026248.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026248.json#L10) → `Standard Message Data Segment → PromptCode` | `S050` | Prompt Code is not valid |
| TC-026248 | 1 | [TD-TC-026248.json line 23](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026248.json#L23) → `Standard Message Data Segment → ApprovalNumber` | `(empty)` | Approval Number is empty |
| TC-026340 | 1 | [TD-TC-026340.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026340.json#L10) → `Standard Message Data Segment → PromptCode` | `0050` | Prompt Code is not valid |
| TC-026340 | 1 | [TD-TC-026340.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026340.json#L27) → `Variable Information Data Segment` | `tables sent: 005, 031, 030, 032, 049` | The Credential on File indicators are missing |
| TC-026536 | 1 | [TD-TC-026536.step1.return.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026536.step1.return.json#L10) → `Standard Message Data Segment → PromptCode` | `7050` | Prompt Code is not valid |
| TC-026536 | 2 | [TD-TC-026536.step2.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026536.step2.totals.json#L20) → `Totals Data Segment → CardLabel` | `PR  ` | Card Label (Totals) is not valid |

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

**Test data excerpt - [TC-026439](#tc-026439), step 1, `TD-TC-026439.step1.auth-only.json` (selected fields, actual then expected):**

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

[TC-026229](#tc-026229), [TC-026231](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L14), [TC-026261](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L41), [TC-026263](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L43), [TC-026291](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L68), [TC-026293](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L70), [TC-026321](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L95), [TC-026323](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L97), [TC-026351](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L122), [TC-026353](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L124), [TC-026381](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L149), [TC-026383](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L151), [TC-026403](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L169), [TC-026405](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L171), [TC-026418](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L182), [TC-026420](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L184), [TC-026433](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L196), [TC-026446](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L207), [TC-026459](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L218), [TC-026472](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L229), [TC-026485](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L240), [TC-026497](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L251), [TC-026510](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L262), [TC-026523](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L273), [TC-026532](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L281), [TC-026541](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L288), [TC-026550](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L295), [TC-026559](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L302), [TC-026568](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L309), [TC-026576](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L316), [TC-026642](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L359)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-026229](#tc-026229) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L12)) | `pending_sme` | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Terminal Identifier not matching the original -> declined | [TD-TC-026229.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026229.step1.purchase.json), [TD-TC-026229.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026229.step2.reversal.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-026229 | 2 | [TD-TC-026229.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026229.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821002` | The 'different terminal' is a generated value not set up at BUYPASS |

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

**Test data excerpt - [TC-026229](#tc-026229), step 2, `TD-TC-026229.step2.reversal.json` (selected fields, actual then expected):**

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

[TC-026509](#tc-026509), [TC-026510](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L262), [TC-026511](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L263), [TC-026512](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L264), [TC-026515](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L266), [TC-026522](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L272), [TC-026523](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L273), [TC-026524](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L274), [TC-026525](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L275), [TC-026527](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L277)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-026509](#tc-026509) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L261)) | `pending_sme` | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only, then Mail/Phone Purchase with Sequence Number different from the original → declined (to confirm) | Single rule broken: Mail/Phone Authorization Only -> Mail/Phone Purchase with Sequence Number not matching the original -> declined | [TD-TC-026509.step1.moto-auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026509.step1.moto-auth-only.json), [TD-TC-026509.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026509.step2.completion.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-026509 | 2 | [TD-TC-026509.step2.completion.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026509.step2.completion.json#L10) → `Standard Message Data Segment → PromptCode` | `6050` | Completion of a Mail/Phone Authorization Only: Transaction Type to confirm |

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

**Test data excerpt - [TC-026509](#tc-026509), step 2, `TD-TC-026509.step2.completion.json` (selected fields, actual then expected):**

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

[TC-026217](#tc-026217), [TC-026218](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L2), [TC-026219](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L3), [TC-026220](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L4), [TC-026221](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L5), [TC-026222](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L6), [TC-026224](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L7), [TC-026225](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L8), [TC-026226](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L9), [TC-026227](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L10), [TC-026228](#tc-026228), [TC-026229](#tc-026229), [TC-026230](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L13), [TC-026231](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L14), [TC-026232](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L15), [TC-026234](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L16), [TC-026235](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L17), [TC-026236](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L18), [TC-026237](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L19), [TC-026238](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L20), [TC-026239](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L21), [TC-026240](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L22), [TC-026241](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L23), [TC-026242](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L24), [TC-026243](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L25), [TC-026244](#tc-026244), [TC-026245](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L27), [TC-026246](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L28), [TC-026248](#tc-026248), [TC-026249](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L30), [TC-026250](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L31), [TC-026251](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L32), [TC-026252](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L33), [TC-026253](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L34), [TC-026254](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L35), [TC-026256](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L36), [TC-026257](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L37), [TC-026258](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L38), [TC-026259](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L39), [TC-026260](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L40), [TC-026261](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L41), [TC-026262](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L42), [TC-026263](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L43), [TC-026264](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L44), [TC-026266](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L45), [TC-026267](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L46), [TC-026268](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L47), [TC-026269](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L48), [TC-026270](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L49), [TC-026271](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L50), [TC-026272](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L51), [TC-026273](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L52), [TC-026274](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L53), [TC-026275](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L54), [TC-026276](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L55), [TC-026277](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L56), [TC-026278](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L57), [TC-026280](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L58), [TC-026281](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L59), [TC-026282](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L60), [TC-026283](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L61), [TC-026284](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L62), [TC-026286](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L63), [TC-026287](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L64), [TC-026288](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L65), [TC-026289](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L66), [TC-026290](#tc-026290), [TC-026291](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L68), [TC-026292](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L69), [TC-026293](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L70), [TC-026294](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L71), [TC-026296](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L72), [TC-026297](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L73), [TC-026298](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L74), [TC-026299](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L75), [TC-026300](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L76), [TC-026301](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L77), [TC-026302](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L78), [TC-026303](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L79), [TC-026304](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L80), [TC-026305](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L81), [TC-026306](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L82), [TC-026307](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L83), [TC-026308](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L84), [TC-026310](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L85), [TC-026311](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L86), [TC-026312](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L87), [TC-026313](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L88), [TC-026314](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L89), [TC-026316](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L90), [TC-026317](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L91), [TC-026318](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L92), [TC-026319](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L93), [TC-026320](#tc-026320), [TC-026321](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L95), [TC-026322](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L96), [TC-026323](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L97), [TC-026324](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L98), [TC-026326](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L99), [TC-026327](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L100), [TC-026328](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L101), [TC-026329](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L102), [TC-026330](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L103), [TC-026331](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L104), [TC-026332](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L105), [TC-026333](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L106), [TC-026334](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L107), [TC-026335](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L108), [TC-026336](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L109), [TC-026337](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L110), [TC-026338](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L111), [TC-026340](#tc-026340), [TC-026341](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L113), [TC-026342](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L114), [TC-026343](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L115), [TC-026344](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L116), [TC-026346](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L117), [TC-026347](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L118), [TC-026348](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L119), [TC-026349](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L120), [TC-026350](#tc-026350), [TC-026351](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L122), [TC-026352](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L123), [TC-026353](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L124), [TC-026354](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L125), [TC-026355](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L126), [TC-026356](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L127), [TC-026357](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L128), [TC-026358](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L129), [TC-026359](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L130), [TC-026360](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L131), [TC-026361](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L132), [TC-026362](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L133), [TC-026363](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L134), [TC-026364](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L135), [TC-026365](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L136), [TC-026366](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L137), [TC-026369](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L138), [TC-026370](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L139), [TC-026371](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L140), [TC-026372](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L141), [TC-026373](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L142), [TC-026374](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L143), [TC-026376](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L144), [TC-026377](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L145), [TC-026378](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L146), [TC-026379](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L147), [TC-026380](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L148), [TC-026381](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L149), [TC-026382](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L150), [TC-026383](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L151), [TC-026384](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L152), [TC-026386](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L153), [TC-026387](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L154), [TC-026388](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L155), [TC-026389](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L156), [TC-026390](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L157), [TC-026391](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L158), [TC-026392](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L159), [TC-026393](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L160), [TC-026394](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L161), [TC-026395](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L162), [TC-026396](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L163), [TC-026397](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L164), [TC-026398](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L165), [TC-026400](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L166), [TC-026401](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L167), [TC-026402](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L168), [TC-026403](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L169), [TC-026404](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L170), [TC-026405](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L171), [TC-026406](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L172), [TC-026407](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L173), [TC-026408](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L174), [TC-026409](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L175), [TC-026410](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L176), [TC-026411](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L177), [TC-026412](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L178), [TC-026413](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L179), [TC-026416](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L180), [TC-026417](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L181), [TC-026418](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L182), [TC-026419](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L183), [TC-026420](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L184), [TC-026421](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L185), [TC-026422](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L186), [TC-026423](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L187), [TC-026424](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L188), [TC-026425](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L189), [TC-026426](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L190), [TC-026427](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L191), [TC-026428](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L192), [TC-026430](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L193), [TC-026431](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L194), [TC-026432](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L195), [TC-026433](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L196), [TC-026434](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L197), [TC-026435](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L198), [TC-026436](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L199), [TC-026437](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L200), [TC-026438](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L201), [TC-026439](#tc-026439), [TC-026440](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L203), [TC-026442](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L204), [TC-026444](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L205), [TC-026445](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L206), [TC-026446](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L207), [TC-026447](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L208), [TC-026448](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L209), [TC-026449](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L210), [TC-026450](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L211), [TC-026451](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L212), [TC-026452](#tc-026452), [TC-026453](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L214), [TC-026455](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L215), [TC-026457](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L216), [TC-026458](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L217), [TC-026459](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L218), [TC-026460](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L219), [TC-026461](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L220), [TC-026462](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L221), [TC-026463](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L222), [TC-026464](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L223), [TC-026465](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L224), [TC-026466](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L225), [TC-026468](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L226), [TC-026470](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L227), [TC-026471](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L228), [TC-026472](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L229), [TC-026473](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L230), [TC-026474](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L231), [TC-026475](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L232), [TC-026476](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L233), [TC-026477](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L234), [TC-026478](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L235), [TC-026479](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L236), [TC-026481](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L237), [TC-026483](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L238), [TC-026484](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L239), [TC-026485](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L240), [TC-026486](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L241), [TC-026487](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L242), [TC-026488](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L243), [TC-026489](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L244), [TC-026490](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L245), [TC-026491](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L246), [TC-026492](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L247), [TC-026493](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L248), [TC-026495](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L249), [TC-026496](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L250) and 123 more - every one is in [Defects_in_the_run.csv](Defects_in_the_run.csv)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-026290](#tc-026290) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L67)) | `pending_sme` | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-026290.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026290.step1.purchase.json), [TD-TC-026290.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026290.step2.reversal.json) |
| [TC-026320](#tc-026320) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L94)) | `pending_sme` | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-026320.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026320.step1.purchase.json), [TD-TC-026320.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026320.step2.reversal.json) |
| [TC-026228](#tc-026228) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L11)) | `pending_sme` | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-026228.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026228.step1.purchase.json), [TD-TC-026228.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026228.step2.reversal.json) |
| [TC-026350](#tc-026350) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L121)) | `pending_sme` | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-026350.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026350.step1.purchase.json), [TD-TC-026350.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026350.step2.reversal.json) |
| [TC-026641](#tc-026641) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L358)) | `pending_sme` | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary MERCHANT 01 POS Credential on File Merchandise Return Required field Sequence Number sent empty → declined | Required field Sequence Number sent empty | [TD-TC-026641.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026641.json) |
| [TC-026643](#tc-026643) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L360)) | `pending_sme` | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary SAMPLE Petroleum POS Magnetic Stripe Merchandise Return Required field Prompt Code omitted → declined | Required field Prompt Code omitted | [TD-TC-026643.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026643.json) |
| [TC-026439](#tc-026439) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L202)) | `pending_sme` | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-026439.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026439.step1.auth-only.json), [TD-TC-026439.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026439.step2.completion.json), [TD-TC-026439.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026439.step3.totals.json) |
| [TC-026452](#tc-026452) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L213)) | `pending_sme` | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-026452.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026452.step1.auth-only.json), [TD-TC-026452.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026452.step2.completion.json), [TD-TC-026452.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026452.step3.totals.json) |
| [TC-026217](#tc-026217) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L1)) | `pending_sme` | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved | Happy path: Purchase/Capture (returns Universal Unique Identifier) -> Purchase Reversal sending Table 029 Universal Unique Identifier | [TD-TC-026217.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026217.step1.purchase.json), [TD-TC-026217.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026217.step2.reversal.json) |
| [TC-026244](#tc-026244) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L26)) | `pending_sme` | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture approved -> Totals Request | [TD-TC-026244.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026244.step1.purchase.json), [TD-TC-026244.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026244.step2.totals.json) |
| [TC-026248](#tc-026248) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L29)) | `pending_sme` | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → approved | Happy path: Cancellation as described on p.85 (support to confirm) | [TD-TC-026248.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026248.json) |
| [TC-026340](#tc-026340) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L112)) | `pending_sme` | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved | Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information | [TD-TC-026340.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026340.json) |
| + 3 more: [TC-026229](#tc-026229), [TC-026509](#tc-026509), [TC-026536](#tc-026536) | | | | |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-026290 | 1 | [TD-TC-026290.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026290.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | `5560839525250686` | Declared stand-in (awaiting_client_value): Account Number |
| TC-026290 | 1 | [TD-TC-026290.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026290.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `1027` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-026290 | 2 | [TD-TC-026290.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026290.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | `5560839525250686` | Declared stand-in (awaiting_client_value): Account Number |
| TC-026290 | 2 | [TD-TC-026290.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026290.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `1027` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-026320 | 1 | [TD-TC-026320.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026320.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | `5532326930024240` | Declared stand-in (awaiting_client_value): Account Number |
| TC-026320 | 1 | [TD-TC-026320.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026320.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `0831` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-026320 | 2 | [TD-TC-026320.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026320.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | `5532326930024240` | Declared stand-in (awaiting_client_value): Account Number |
| TC-026320 | 2 | [TD-TC-026320.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026320.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `0831` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-026228 | 1 | [TD-TC-026228.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026228.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | `5564659267442309` | Declared stand-in (awaiting_client_value): Account Number |
| TC-026228 | 1 | [TD-TC-026228.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026228.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `27071011763272900210` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-026228 | 2 | [TD-TC-026228.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026228.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | `5564659267442309` | Declared stand-in (awaiting_client_value): Account Number |
| TC-026228 | 2 | [TD-TC-026228.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026228.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `2707` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-026350 | 1 | [TD-TC-026350.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026350.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | `5532646284818206` | Declared stand-in (awaiting_client_value): Account Number |
| TC-026350 | 1 | [TD-TC-026350.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026350.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `0129` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-026350 | 2 | [TD-TC-026350.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026350.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | `5532646284818206` | Declared stand-in (awaiting_client_value): Account Number |
| TC-026350 | 2 | [TD-TC-026350.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026350.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `0129` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-026641 | 1 | [TD-TC-026641.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026641.json#L14) → `Standard Message Data Segment → AccountNumber` | `5532524287055243` | Declared stand-in (awaiting_client_value): Account Number |
| TC-026641 | 1 | [TD-TC-026641.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026641.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `0727` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-026643 | 1 | [TD-TC-026643.json line 11](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026643.json#L11) → `Standard Message Data Segment → AccountNumber` | `5532746879094955` | Declared stand-in (awaiting_client_value): Account Number |
| TC-026643 | 1 | [TD-TC-026643.json line 12](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026643.json#L12) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `27061010087468125310` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-026439 | 1 | [TD-TC-026439.step1.auth-only.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026439.step1.auth-only.json#L14) → `Standard Message Data Segment → AccountNumber` | `5532859739456361` | Declared stand-in (awaiting_client_value): Account Number |
| TC-026439 | 1 | [TD-TC-026439.step1.auth-only.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026439.step1.auth-only.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `29081012883129940510` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-026439 | 2 | [TD-TC-026439.step2.completion.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026439.step2.completion.json#L14) → `Standard Message Data Segment → AccountNumber` | `5532859739456361` | Declared stand-in (awaiting_client_value): Account Number |
| TC-026439 | 2 | [TD-TC-026439.step2.completion.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026439.step2.completion.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `2908` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| + 8 more with the same kind of finding: [TC-026452](#tc-026452), [TC-026217](#tc-026217), [TC-026244](#tc-026244), [TC-026248](#tc-026248), [TC-026340](#tc-026340), [TC-026229](#tc-026229), [TC-026509](#tc-026509), [TC-026536](#tc-026536) | | | | |

### Expected behavior

- Client to supply the value; recalculate the segment length when it is filled in.

### Why it matters

- Declared stand-in: test_data_meta/TD-TC-026290.step1.purchase.meta.json lists AccountNumber = '5560839525250686' as awaiting_client_value. The validator reported D-09 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5560839525250686'.
- Declared stand-in: test_data_meta/TD-TC-026290.step1.purchase.meta.json lists CardDiscretionaryBlockData = '1027' as awaiting_client_value (replaced by data read from the card (p.371) of the client's test card, together with its Account Number). The validator reported D-09 X_TD_DIFFERS_FROM_TC: Card Discretionary Block Data is sent although the test case omits it - The test case leaves Card Discretionary Block Data out (method awaiting_client_value), but the file sends '1027'.
- Declared stand-in: test_data_meta/TD-TC-026290.step2.reversal.meta.json lists AccountNumber = '5560839525250686' as awaiting_client_value. The validator reported D-09 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5560839525250686'.
- Declared stand-in: test_data_meta/TD-TC-026290.step2.reversal.meta.json lists CardDiscretionaryBlockData = '1027' as awaiting_client_value (replaced by expiration date YYMM (follow-on, p.105) of the client's test card, together with its Account Number). The validator reported D-09 X_TD_DIFFERS_FROM_TC: Card Discretionary Block Data is sent although the test case omits it - The test case leaves Card Discretionary Block Data out (method awaiting_client_value), but the file sends '1027'.
- Declared stand-in: test_data_meta/TD-TC-026641.meta.json lists AccountNumber = '5532524287055243' as awaiting_client_value. The validator reported D-09 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5532524287055243'.
- Declared stand-in: test_data_meta/TD-TC-026641.meta.json lists CardDiscretionaryBlockData = '0727' as awaiting_client_value (replaced by data read from the card (p.371) of the client's test card, together with its Account Number). The validator reported D-09 X_TD_DIFFERS_FROM_TC: Card Discretionary Block Data is sent although the test case omits it - The test case leaves Card Discretionary Block Data out (method awaiting_client_value), but the file sends '0727'.
- Declared stand-in: test_data_meta/TD-TC-026439.step1.auth-only.meta.json lists AccountNumber = '5532859739456361' as awaiting_client_value. The validator reported D-06 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5532859739456361'.
- Declared stand-in: test_data_meta/TD-TC-026439.step1.auth-only.meta.json lists CardDiscretionaryBlockData = '29081012883129940510' as awaiting_client_value (replaced by data read from the card (p.371) of the client's test card, together with its Account Number). The validator reported D-06 X_TD_DIFFERS_FROM_TC: Card Discretionary Block Data is sent although the test case omits it - The test case leaves Card Discretionary Block Data out (method awaiting_client_value), but the file sends '29081012883129940510'.
- Declared stand-in: test_data_meta/TD-TC-026439.step2.completion.meta.json lists AccountNumber = '5532859739456361' as awaiting_client_value. The validator reported D-06 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5532859739456361'.
- Declared stand-in: test_data_meta/TD-TC-026439.step2.completion.meta.json lists CardDiscretionaryBlockData = '2908' as awaiting_client_value (replaced by expiration date YYMM (follow-on, p.105) of the client's test card, together with its Account Number). The validator reported D-06 X_TD_DIFFERS_FROM_TC: Card Discretionary Block Data is sent although the test case omits it - The test case leaves Card Discretionary Block Data out (method awaiting_client_value), but the file sends '2908'.
- Declared stand-in: test_data_meta/TD-TC-026248.meta.json lists CardDiscretionaryBlockData = '2911' as awaiting_client_value (replaced by expiration date YYMM (follow-on, p.105) of the client's test card, together with its Account Number). The validator reported D-06 X_TD_DIFFERS_FROM_TC: Card Discretionary Block Data is sent although the test case omits it - The test case leaves Card Discretionary Block Data out (method awaiting_client_value), but the file sends '2911'.
- Declared stand-in: test_data_meta/TD-TC-026509.step1.moto-auth-only.meta.json lists AccountNumber = '5569599591064343' as awaiting_client_value. The validator reported D-09 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5569599591064343'.
- Declared stand-in: test_data_meta/TD-TC-026509.step1.moto-auth-only.meta.json lists CardDiscretionaryBlockData = '0528' as awaiting_client_value (replaced by data read from the card (p.371) of the client's test card, together with its Account Number). The validator reported D-09 X_TD_DIFFERS_FROM_TC: Card Discretionary Block Data is sent although the test case omits it - The test case leaves Card Discretionary Block Data out (method awaiting_client_value), but the file sends '0528'.
- Declared stand-in: test_data_meta/TD-TC-026536.step1.return.meta.json lists AccountNumber = '5568162629812000' as awaiting_client_value. The validator reported D-06 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5568162629812000'.
- Declared stand-in: test_data_meta/TD-TC-026536.step1.return.meta.json lists CardDiscretionaryBlockData = '30071015387571188510' as awaiting_client_value (replaced by data read from the card (p.371) of the client's test card, together with its Account Number). The validator reported D-06 X_TD_DIFFERS_FROM_TC: Card Discretionary Block Data is sent although the test case omits it - The test case leaves Card Discretionary Block Data out (method awaiting_client_value), but the file sends '30071015387571188510'.

### Acceptance criteria

- Client to supply the value; recalculate the segment length when it is filled in.

**Test data excerpt - [TC-026290](#tc-026290), step 1, `TD-TC-026290.step1.purchase.json` (selected fields, actual then expected):**

```jsonc
// actual - line 14
"AccountNumber": "5560839525250686",
// expected
"AccountNumber": "5560839525250686",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
// actual - line 15
"CardDiscretionaryBlockData": "1027",
// expected
"CardDiscretionaryBlockData": "1027",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
```

<a id="d9"></a>

## Defect 9: Expiry format for stored credentials (entry mode 10) not stated

**Priority:** Medium · **Kind:** To confirm with BUYPASS / SME · **Test cases:** 3 shown (68 in the run) · **Defect id:** S-01 (also in 27-11 (95 test cases))

<details><summary>All 68 test cases of the run with this defect (click to expand)</summary>

[TC-026340](#tc-026340), [TC-026341](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L113), [TC-026342](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L114), [TC-026343](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L115), [TC-026344](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L116), [TC-026346](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L117), [TC-026347](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L118), [TC-026348](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L119), [TC-026349](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L120), [TC-026350](#tc-026350), [TC-026351](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L122), [TC-026352](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L123), [TC-026353](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L124), [TC-026354](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L125), [TC-026355](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L126), [TC-026356](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L127), [TC-026357](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L128), [TC-026358](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L129), [TC-026359](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L130), [TC-026360](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L131), [TC-026361](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L132), [TC-026362](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L133), [TC-026363](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L134), [TC-026364](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L135), [TC-026365](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L136), [TC-026366](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L137), [TC-026369](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L138), [TC-026416](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L180), [TC-026417](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L181), [TC-026418](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L182), [TC-026419](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L183), [TC-026420](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L184), [TC-026421](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L185), [TC-026422](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L186), [TC-026423](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L187), [TC-026424](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L188), [TC-026425](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L189), [TC-026426](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L190), [TC-026427](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L191), [TC-026428](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L192), [TC-026483](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L238), [TC-026484](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L239), [TC-026485](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L240), [TC-026486](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L241), [TC-026487](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L242), [TC-026488](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L243), [TC-026489](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L244), [TC-026490](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L245), [TC-026491](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L246), [TC-026492](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L247), [TC-026493](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L248), [TC-026521](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L271), [TC-026522](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L272), [TC-026523](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L273), [TC-026524](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L274), [TC-026525](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L275), [TC-026526](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L276), [TC-026527](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L277), [TC-026566](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L307), [TC-026567](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L308), [TC-026568](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L309), [TC-026569](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L310), [TC-026570](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L311), [TC-026571](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L312), [TC-026572](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L313), [TC-026599](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L329), [TC-026600](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L330), [TC-026641](#tc-026641)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-026350](#tc-026350) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L121)) | `pending_sme` | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-026350.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026350.step1.purchase.json), [TD-TC-026350.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026350.step2.reversal.json) |
| [TC-026641](#tc-026641) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L358)) | `pending_sme` | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary MERCHANT 01 POS Credential on File Merchandise Return Required field Sequence Number sent empty → declined | Required field Sequence Number sent empty | [TD-TC-026641.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026641.json) |
| [TC-026340](#tc-026340) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L112)) | `pending_sme` | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved | Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information | [TD-TC-026340.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026340.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-026350 | - | Card Discretionary Block Data (entry mode 10 steps) | `0129` | Expiry format for stored credentials is not stated |
| TC-026641 | - | Card Discretionary Block Data (entry mode 10 steps) | `0727` | Expiry format for stored credentials is not stated |
| TC-026340 | - | Card Discretionary Block Data (entry mode 10 steps) | `0132` | Expiry format for stored credentials is not stated |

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

[TC-026243](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L25), [TC-026244](#tc-026244), [TC-026275](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L54), [TC-026276](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L55), [TC-026305](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L81), [TC-026306](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L82), [TC-026335](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L108), [TC-026336](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L109), [TC-026363](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L134), [TC-026364](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L135), [TC-026395](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L162), [TC-026396](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L163), [TC-026412](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L178), [TC-026413](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L179), [TC-026427](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L191), [TC-026428](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L192), [TC-026439](#tc-026439), [TC-026440](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L203), [TC-026452](#tc-026452), [TC-026453](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L214), [TC-026465](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L224), [TC-026466](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L225), [TC-026478](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L235), [TC-026479](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L236), [TC-026491](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L246), [TC-026492](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L247), [TC-026503](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L257), [TC-026504](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L258), [TC-026512](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L264), [TC-026513](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L265), [TC-026525](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L275), [TC-026526](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L276), [TC-026535](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L284), [TC-026536](#tc-026536), [TC-026544](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L291), [TC-026545](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L292), [TC-026553](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L298), [TC-026554](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L299), [TC-026562](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L305), [TC-026563](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L306), [TC-026571](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L312), [TC-026572](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L313), [TC-026579](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L319), [TC-026580](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L320), [TC-026584](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L322), [TC-026588](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L324), [TC-026592](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L326), [TC-026596](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L328), [TC-026600](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L330), [TC-026603](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L332)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-026439](#tc-026439) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L202)) | `pending_sme` | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-026439.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026439.step1.auth-only.json), [TD-TC-026439.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026439.step2.completion.json), [TD-TC-026439.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026439.step3.totals.json) |
| [TC-026452](#tc-026452) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L213)) | `pending_sme` | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-026452.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026452.step1.auth-only.json), [TD-TC-026452.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026452.step2.completion.json), [TD-TC-026452.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026452.step3.totals.json) |
| [TC-026244](#tc-026244) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L26)) | `pending_sme` | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture approved -> Totals Request | [TD-TC-026244.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026244.step1.purchase.json), [TD-TC-026244.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026244.step2.totals.json) |
| [TC-026536](#tc-026536) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L285)) | `pending_sme` | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return approved -> Totals Request | [TD-TC-026536.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026536.step1.return.json), [TD-TC-026536.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026536.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-026439 | 3 | [TD-TC-026439.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026439.step3.totals.json#L5) → `Totals Data Segment` | `F7UHCUCU, LT3D6CA7, 2FVBPBSS` | The device version fields of the Totals Request are generated values |
| TC-026452 | 3 | [TD-TC-026452.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026452.step3.totals.json#L5) → `Totals Data Segment` | `SWBC7YCZ, S8RMEE8I, LQJFH751` | The device version fields of the Totals Request are generated values |
| TC-026244 | 2 | [TD-TC-026244.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026244.step2.totals.json#L5) → `Totals Data Segment` | `ACLLEVOG, Z5N6B7JZ, 15R9AQ4V` | The device version fields of the Totals Request are generated values |
| TC-026536 | 2 | [TD-TC-026536.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026536.step2.totals.json#L5) → `Totals Data Segment` | `AEX316ZQ, VFQ1FBEY, 4Y8TNHS7` | The device version fields of the Totals Request are generated values |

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

**Test data excerpt - [TC-026439](#tc-026439), step 3, `TD-TC-026439.step3.totals.json` (selected fields, actual then expected):**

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

[TC-026439](#tc-026439), [TC-026452](#tc-026452), [TC-026465](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L224), [TC-026478](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L235), [TC-026491](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L246), [TC-026503](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L257), [TC-026512](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L264), [TC-026525](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L275)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-026439](#tc-026439) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L202)) | `pending_sme` | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-026439.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026439.step1.auth-only.json), [TD-TC-026439.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026439.step2.completion.json), [TD-TC-026439.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026439.step3.totals.json) |
| [TC-026452](#tc-026452) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L213)) | `pending_sme` | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-026452.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026452.step1.auth-only.json), [TD-TC-026452.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026452.step2.completion.json), [TD-TC-026452.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026452.step3.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-026439 | 3 | [TD-TC-026439.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026439.step3.totals.json#L5) → `Totals Data Segment` | `PR  ` | The Authorization Only step has no AO bucket in the totals |
| TC-026452 | 3 | [TD-TC-026452.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026452.step3.totals.json#L5) → `Totals Data Segment` | `PR  ` | The Authorization Only step has no AO bucket in the totals |

### Expected behavior

- Confirm with BUYPASS whether the AO bucket is sent after the authorization is completed.

### Why it matters

- Section 12.6 lists Preauthorization (AO) as bucket 4, and the grand total leaves the AO bucket out. This flow has an approved Authorization Only, but only the PR bucket is sent. ATL105 says cancellations subtract from the AO bucket; it does not say whether a completed authorization stays in it.

### Acceptance criteria

- Confirm with BUYPASS.

**Specification reference (ATL105, word for word):**

- Section 12.6 Totals Data Segment, PDF p.237 (printed 12-20): "Field Nos. 15–17 are sent up to a maximum of 18 times—once for each of the following card types—in the order shown and only when data occurs for a card type." ([ATL105 text line 13692](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L13692))
- Section 9.2 Local Totals, PDF p.72 (printed 9-8): "The grand total includes all transactions except the non-financial transactions grouped in the following categories: • AO—Authorization only" ([ATL105 text line 3719](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L3719))

**Test data excerpt - [TC-026439](#tc-026439), step 3, `TD-TC-026439.step3.totals.json` (selected fields, actual then expected):**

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

[TC-026217](#tc-026217), [TC-026236](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L18), [TC-026237](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L19), [TC-026238](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L20), [TC-026240](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L22), [TC-026241](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L23), [TC-026242](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L24), [TC-026243](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L25), [TC-026248](#tc-026248), [TC-026268](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L47), [TC-026269](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L48), [TC-026270](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L49), [TC-026272](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L51), [TC-026273](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L52), [TC-026274](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L53), [TC-026275](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L54), [TC-026298](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L74), [TC-026299](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L75), [TC-026300](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L76), [TC-026302](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L78), [TC-026303](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L79), [TC-026304](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L80), [TC-026305](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L81), [TC-026328](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L101), [TC-026329](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L102), [TC-026330](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L103), [TC-026332](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L105), [TC-026333](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L106), [TC-026334](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L107), [TC-026335](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L108), [TC-026356](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L127), [TC-026357](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L128), [TC-026358](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L129), [TC-026360](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L131), [TC-026361](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L132), [TC-026362](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L133), [TC-026363](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L134), [TC-026388](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L155), [TC-026389](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L156), [TC-026390](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L157), [TC-026392](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L159), [TC-026393](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L160), [TC-026394](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L161), [TC-026395](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L162), [TC-026400](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L166), [TC-026407](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L173), [TC-026408](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L174), [TC-026409](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L175), [TC-026410](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L176), [TC-026411](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L177), [TC-026412](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L178), [TC-026422](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L186), [TC-026423](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L187), [TC-026424](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L188), [TC-026425](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L189), [TC-026426](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L190), [TC-026427](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L191), [TC-026435](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L198), [TC-026436](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L199), [TC-026448](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L209), [TC-026449](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L210), [TC-026461](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L220), [TC-026462](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L221), [TC-026474](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L231), [TC-026475](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L232), [TC-026487](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L242), [TC-026488](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L243), [TC-026499](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L253), [TC-026500](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L254), [TC-026529](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L278), [TC-026530](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L279), [TC-026531](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L280), [TC-026532](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L281), [TC-026533](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L282), [TC-026534](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L283), [TC-026535](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L284), [TC-026536](#tc-026536), [TC-026539](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L286), [TC-026540](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L287), [TC-026541](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L288), [TC-026542](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L289), [TC-026543](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L290), [TC-026544](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L291), [TC-026545](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L292), [TC-026548](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L293), [TC-026549](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L294), [TC-026550](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L295), [TC-026551](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L296), [TC-026552](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L297), [TC-026553](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L298), [TC-026554](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L299), [TC-026557](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L300), [TC-026558](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L301), [TC-026559](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L302), [TC-026560](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L303), [TC-026561](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L304), [TC-026562](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L305), [TC-026563](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L306), [TC-026566](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L307), [TC-026567](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L308), [TC-026568](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L309), [TC-026569](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L310), [TC-026570](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L311), [TC-026571](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L312), [TC-026572](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L313), [TC-026574](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L314), [TC-026575](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L315), [TC-026576](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L316), [TC-026577](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L317), [TC-026578](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L318), [TC-026579](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L319), [TC-026580](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L320), [TC-026583](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L321), [TC-026584](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L322), [TC-026587](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L323), [TC-026588](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L324), [TC-026591](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L325), [TC-026592](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L326), [TC-026595](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L327), [TC-026596](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L328), [TC-026599](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L329), [TC-026600](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L330), [TC-026602](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L331), [TC-026603](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L332), [TC-026612](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L339), [TC-026615](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L341), [TC-026618](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L343), [TC-026621](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L345), [TC-026624](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L347), [TC-026636](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L353), [TC-026637](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L354), [TC-026638](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L355), [TC-026639](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L356), [TC-026640](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L357), [TC-026648](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L363), [TC-026654](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L369)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-026217](#tc-026217) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L1)) | `pending_sme` | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved | Happy path: Purchase/Capture (returns Universal Unique Identifier) -> Purchase Reversal sending Table 029 Universal Unique Identifier | [TD-TC-026217.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026217.step1.purchase.json), [TD-TC-026217.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026217.step2.reversal.json) |
| [TC-026248](#tc-026248) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L29)) | `pending_sme` | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → approved | Happy path: Cancellation as described on p.85 (support to confirm) | [TD-TC-026248.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026248.json) |
| [TC-026536](#tc-026536) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L285)) | `pending_sme` | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return approved -> Totals Request | [TD-TC-026536.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026536.step1.return.json), [TD-TC-026536.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026536.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-026217 | - | test case record [test_cases.jsonl line 1](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L1) → `expected_response.response_code (step 2)` | `expected_response.response_code (step 2)` = `null` | The test case accepts several Response Codes instead of one |
| TC-026248 | - | test case record [test_cases.jsonl line 29](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L29) → `expected_response.response_code (step 1)` | `expected_response.response_code (step 1)` = `null` | The test case accepts several Response Codes instead of one |
| TC-026536 | - | test case record [test_cases.jsonl line 285](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L285) → `step 1 expected_response` | `step 1 expected_response` = `null` | The test case does not state the expected Response Code |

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

[TC-026536](#tc-026536), [TC-026545](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L292), [TC-026554](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L299), [TC-026563](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L306), [TC-026572](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L313), [TC-026580](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L320)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-026536](#tc-026536) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L285)) | `pending_sme` | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return approved -> Totals Request | [TD-TC-026536.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026536.step1.return.json), [TD-TC-026536.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026536.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-026536 | 2 | [TD-TC-026536.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026536.step2.totals.json#L5) → `Totals Data Segment` | `count 00001, amount 00000000, grand total 00000000` | The totals do not match the transactions of the flow |

### Expected behavior

- Confirm with BUYPASS how a negative net amount is reported in the Totals Request.

### Why it matters

- Section 9.2: a Merchandise Return increases the count and decreases the dollar amount, so the card bucket nets to count 00001 and amount -$15.00. Card Type Total Amount (Element 15) is a fixed-length unsigned 8-digit amount and ATL105 does not say how a negative net amount is sent; the file sends 00000000.

### Acceptance criteria

- Confirm with BUYPASS how a negative net amount is reported in the Totals Request.

**Specification reference (ATL105, word for word):**

- Section 9.2 Local Totals, PDF p.72 (printed 9-8): "A Merchandise Return increases the count and decreases the dollar amount for the corresponding category as well as the grand total." ([ATL105 text line 3733](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L3733))
- Element 15 Card Type Total Amount (Chapter 13), PDF p.374 (printed 13-34): "Fixed length of eight digits with two assumed decimal places" ([ATL105 text line 21868](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L21868))

**Test data excerpt - [TC-026536](#tc-026536), step 2, `TD-TC-026536.step2.totals.json` (selected fields, actual then expected):**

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

[TC-026218](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L2), [TC-026224](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L7), [TC-026232](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L15), [TC-026250](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L31), [TC-026256](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L36), [TC-026264](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L44), [TC-026280](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L58), [TC-026286](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L63), [TC-026294](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L71), [TC-026310](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L85), [TC-026316](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L90), [TC-026324](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L98), [TC-026340](#tc-026340), [TC-026346](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L117), [TC-026354](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L125), [TC-026370](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L139), [TC-026376](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L144), [TC-026384](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L152), [TC-026641](#tc-026641), [TC-026642](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L359), [TC-026643](#tc-026643), [TC-026644](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L361)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-026641](#tc-026641) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L358)) | `pending_sme` | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary MERCHANT 01 POS Credential on File Merchandise Return Required field Sequence Number sent empty → declined | Required field Sequence Number sent empty | [TD-TC-026641.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026641.json) |
| [TC-026643](#tc-026643) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L360)) | `pending_sme` | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary SAMPLE Petroleum POS Magnetic Stripe Merchandise Return Required field Prompt Code omitted → declined | Required field Prompt Code omitted | [TD-TC-026643.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026643.json) |
| [TC-026340](#tc-026340) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L112)) | `pending_sme` | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved | Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information | [TD-TC-026340.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026340.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-026641 | - | test case record [test_cases.jsonl line 358](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L358) → `spec_basis[6]` | `spec_basis[6]` = `p.409: "Sequence Number: N max 6"` | The quote cited for p.409 is not word-for-word in ATL105 |
| TC-026643 | - | test case record [test_cases.jsonl line 360](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L360) → `spec_basis[2]` | `spec_basis[2]` = `p.400: "Prompt Code: AN max 4"` | The quote cited for p.400 is not word-for-word in ATL105 |
| TC-026340 | - | test case record [test_cases.jsonl line 112](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L112) → `spec_basis[1]` | `spec_basis[1]` = `p.153: "stored credential POS Entry Mode value of '10'"` | The quote cited for p.153 is not word-for-word in ATL105 |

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
| Information | Join Account Number and expiry with '=' in the wire message | [TC-026290](#tc-026290), [TC-026320](#tc-026320), [TC-026228](#tc-026228), [TC-026350](#tc-026350), [TC-026439](#tc-026439), [TC-026452](#tc-026452), [TC-026217](#tc-026217), [TC-026248](#tc-026248), [TC-026229](#tc-026229), [TC-026509](#tc-026509) | `5560839525250686 / 1027` | [TD-TC-026290.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026290.step2.reversal.json#L14), [TD-TC-026290.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026290.step2.reversal.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5560839525250686=1027. No change in the test data. |
| Intended violation of a negative test (correct) | Step 2: same sequence number as the original - check failed | [TC-026290](#tc-026290), [TC-026320](#tc-026320), [TC-026228](#tc-026228), [TC-026350](#tc-026350), [TC-026509](#tc-026509) | `000002` | [TD-TC-026290.step2.reversal.json line 22](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026290.step2.reversal.json#L22) → `Standard Message Data Segment → SequenceNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `262901`). |
| Intended violation of a negative test (correct) | Sequence Number is empty | [TC-026641](#tc-026641), [TC-026643](#tc-026643) | `(empty)` | [TD-TC-026641.json line 22](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026641.json#L22) → `Standard Message Data Segment → SequenceNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `Populate Sequence Number.`). |
| Intended violation of a negative test (correct) | Step 2: same terminal as the original - check failed | [TC-026229](#tc-026229) | `JX41894821002` | [TD-TC-026229.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026229.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `JX41894821001`). |
| AI validator rule not applicable - value checked and correct | Card Discretionary Block Data is not valid | [TC-026509](#tc-026509) | `0528` | [TD-TC-026509.step2.completion.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026509.step2.completion.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | This step completes the Authorization Only of step 1 (preauthorized Purchase/Capture). Credit completions send Account Number = YYMM (Section 10.1.8.2), which is what the file has; the AI rule treated the step as a new purchase. |

<a id="test-data"></a>

## Test data - actual and expected, per test case

For each test case: its findings (actual value, where it is, what it should be), the test data as delivered (click to expand) and the expected test data - the same file with every change; each changed line ends with a `//` comment naming the defect id. Values in `<...>` must come from the client, BUYPASS or the previous response.

<a id="tc-026290"></a>

### TC-026290 (BR34_TS3_TC10) - Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined

**Test name:** BUYPASS ATL105 ECA/TeleCheck Debit Proprietary MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm). **What the test does:** step 1 sends `0050` (POS Purchase/Capture), expected Response Code `0`; step 2 sends `8050` (Purchase reversal), expected Response Code `1`.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 67](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L67) · **Every field against ATL105:** [Result_MD_Folder/TC-026290.md](Result_MD_Folder/TC-026290.md) · **Step-by-step guide:** [TC-026290-Manual-Validation.md](Manual%20Validation/TC-026290-Manual-Validation.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Prompt Code is not valid | Test data defect | `0050` | [TD-TC-026290.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026290.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '050' = see Appendix E. |
| D-09 | Prompt Code is not valid | Test data defect | `8050` | [TD-TC-026290.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026290.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '8' = Purchase reversal; Card Type '050' = see Appendix E. |
| D-16 | Card Discretionary Block Data is not valid | Test data defect | `1027` | [TD-TC-026290.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026290.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `CardDiscretionaryBlockData` = `2710` - the expiry as YYMM (the original's MMYY `1027` with month and year swapped), as every follow-on transaction sends it. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-026290.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026290.step1.purchase.json#L9), [TD-TC-026290.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026290.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5560839525250686` | [TD-TC-026290.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026290.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `1027` | [TD-TC-026290.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026290.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5560839525250686` | [TD-TC-026290.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026290.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `1027` | [TD-TC-026290.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026290.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| N-01 | Step 2: same sequence number as the original - check failed | Intended violation of a negative test (correct) | `000002` | [TD-TC-026290.step2.reversal.json line 22](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026290.step2.reversal.json#L22) → `Standard Message Data Segment → SequenceNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `262901`). |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5560839525250686 / 1027` | [TD-TC-026290.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026290.step2.reversal.json#L14), [TD-TC-026290.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026290.step2.reversal.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5560839525250686=1027. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-026290.step1.purchase.json (click to expand)</summary>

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
      "AccountNumber": "5560839525250686",
      "CardDiscretionaryBlockData": "1027",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "262901",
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

<details open><summary>Test data - expected, step 1: TD-TC-026290.step1.purchase.json (changed lines end with //)</summary>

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
      "AccountNumber": "5560839525250686",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "1027",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "262901",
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

<details><summary>Test data - actual, step 2: TD-TC-026290.step2.reversal.json (click to expand)</summary>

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
      "AccountNumber": "5560839525250686",
      "CardDiscretionaryBlockData": "1027",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",
      "ApprovalNumber": "O4ECUO",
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

<details open><summary>Test data - expected, step 2: TD-TC-026290.step2.reversal.json (changed lines end with //)</summary>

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
      "AccountNumber": "5560839525250686",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "2710",  // INFO: the wire message sends AccountNumber '=' this value: 5560839525250686=1027; D-16: expiry as YYMM - the original's MMYY 1027 with month and year swapped (follow-on transaction, Section 10.1.8.2); I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",  // N-01: different from step 1 ('262901') on purpose - the rule this negative test breaks; keep
      "ApprovalNumber": "O4ECUO",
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

<a id="tc-026320"></a>

### TC-026320 (BR34_TS4_TC10) - Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined

**Test name:** BUYPASS ATL105 ECA/TeleCheck Debit Proprietary MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm). **What the test does:** step 1 sends `0050` (POS Purchase/Capture), expected Response Code `0`; step 2 sends `8050` (Purchase reversal), expected Response Code `1`.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 94](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L94) · **Every field against ATL105:** [Result_MD_Folder/TC-026320.md](Result_MD_Folder/TC-026320.md) · **Step-by-step guide:** [TC-026320-Manual-Validation.md](Manual%20Validation/TC-026320-Manual-Validation.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Prompt Code is not valid | Test data defect | `0050` | [TD-TC-026320.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026320.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '050' = see Appendix E. |
| D-09 | Prompt Code is not valid | Test data defect | `8050` | [TD-TC-026320.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026320.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '8' = Purchase reversal; Card Type '050' = see Appendix E. |
| D-16 | Card Discretionary Block Data is not valid | Test data defect | `0831` | [TD-TC-026320.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026320.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `CardDiscretionaryBlockData` = `3108` - the expiry as YYMM (the original's MMYY `0831` with month and year swapped), as every follow-on transaction sends it. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-026320.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026320.step1.purchase.json#L9), [TD-TC-026320.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026320.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5532326930024240` | [TD-TC-026320.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026320.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `0831` | [TD-TC-026320.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026320.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5532326930024240` | [TD-TC-026320.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026320.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `0831` | [TD-TC-026320.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026320.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| N-01 | Step 2: same sequence number as the original - check failed | Intended violation of a negative test (correct) | `000002` | [TD-TC-026320.step2.reversal.json line 22](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026320.step2.reversal.json#L22) → `Standard Message Data Segment → SequenceNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `263201`). |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5532326930024240 / 0831` | [TD-TC-026320.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026320.step2.reversal.json#L14), [TD-TC-026320.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026320.step2.reversal.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5532326930024240=0831. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-026320.step1.purchase.json (click to expand)</summary>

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
      "AccountNumber": "5532326930024240",
      "CardDiscretionaryBlockData": "0831",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "263201",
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

<details open><summary>Test data - expected, step 1: TD-TC-026320.step1.purchase.json (changed lines end with //)</summary>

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
      "AccountNumber": "5532326930024240",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "0831",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "263201",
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

<details><summary>Test data - actual, step 2: TD-TC-026320.step2.reversal.json (click to expand)</summary>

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
      "AccountNumber": "5532326930024240",
      "CardDiscretionaryBlockData": "0831",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",
      "ApprovalNumber": "Z9Y566",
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

<details open><summary>Test data - expected, step 2: TD-TC-026320.step2.reversal.json (changed lines end with //)</summary>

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
      "AccountNumber": "5532326930024240",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "3108",  // INFO: the wire message sends AccountNumber '=' this value: 5532326930024240=0831; D-16: expiry as YYMM - the original's MMYY 0831 with month and year swapped (follow-on transaction, Section 10.1.8.2); I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",  // N-01: different from step 1 ('263201') on purpose - the rule this negative test breaks; keep
      "ApprovalNumber": "Z9Y566",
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

<a id="tc-026228"></a>

### TC-026228 (BR34_TS1_TC11) - Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined

**Test name:** BUYPASS ATL105 ECA/TeleCheck Debit Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm). **What the test does:** step 1 sends `0050` (POS Purchase/Capture), expected Response Code `0`; step 2 sends `8050` (Purchase reversal), expected Response Code `1`.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 11](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L11) · **Every field against ATL105:** [Result_MD_Folder/TC-026228.md](Result_MD_Folder/TC-026228.md) · **Step-by-step guide:** [TC-026228-Manual-Validation.md](Manual%20Validation/TC-026228-Manual-Validation.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Prompt Code is not valid | Test data defect | `0050` | [TD-TC-026228.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026228.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '050' = see Appendix E. |
| D-09 | Prompt Code is not valid | Test data defect | `8050` | [TD-TC-026228.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026228.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '8' = Purchase reversal; Card Type '050' = see Appendix E. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-026228.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026228.step1.purchase.json#L9), [TD-TC-026228.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026228.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5564659267442309` | [TD-TC-026228.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026228.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `27071011763272900210` | [TD-TC-026228.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026228.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5564659267442309` | [TD-TC-026228.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026228.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `2707` | [TD-TC-026228.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026228.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| N-01 | Step 2: same sequence number as the original - check failed | Intended violation of a negative test (correct) | `000002` | [TD-TC-026228.step2.reversal.json line 22](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026228.step2.reversal.json#L22) → `Standard Message Data Segment → SequenceNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `262281`). |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5564659267442309 / 2707` | [TD-TC-026228.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026228.step2.reversal.json#L14), [TD-TC-026228.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026228.step2.reversal.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5564659267442309=2707. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-026228.step1.purchase.json (click to expand)</summary>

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
      "AccountNumber": "5564659267442309",
      "CardDiscretionaryBlockData": "27071011763272900210",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "262281",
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

<details open><summary>Test data - expected, step 1: TD-TC-026228.step1.purchase.json (changed lines end with //)</summary>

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
      "AccountNumber": "5564659267442309",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "27071011763272900210",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "262281",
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

<details><summary>Test data - actual, step 2: TD-TC-026228.step2.reversal.json (click to expand)</summary>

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
      "AccountNumber": "5564659267442309",
      "CardDiscretionaryBlockData": "2707",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",
      "ApprovalNumber": "0XSZ6F",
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

<details open><summary>Test data - expected, step 2: TD-TC-026228.step2.reversal.json (changed lines end with //)</summary>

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
      "AccountNumber": "5564659267442309",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "2707",  // INFO: the wire message sends AccountNumber '=' this value: 5564659267442309=2707; I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",  // N-01: different from step 1 ('262281') on purpose - the rule this negative test breaks; keep
      "ApprovalNumber": "0XSZ6F",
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

<a id="tc-026350"></a>

### TC-026350 (BR34_TS5_TC10) - Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined

**Test name:** BUYPASS ATL105 ECA/TeleCheck Debit Proprietary MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm). **What the test does:** step 1 sends `0050` (POS Purchase/Capture), expected Response Code `0`; step 2 sends `8050` (Purchase reversal), expected Response Code `1`.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 121](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L121) · **Every field against ATL105:** [Result_MD_Folder/TC-026350.md](Result_MD_Folder/TC-026350.md) · **Step-by-step guide:** [TC-026350-Manual-Validation.md](Manual%20Validation/TC-026350-Manual-Validation.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Prompt Code is not valid | Test data defect | `0050` | [TD-TC-026350.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026350.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '050' = see Appendix E. |
| D-09 | The Credential on File indicators are missing | Test data defect | `tables sent: 005, 031, 030, 032, 049` | [TD-TC-026350.step1.purchase.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026350.step1.purchase.json#L27) → `Variable Information Data Segment` | Add Table 056 sub-table 09 (MasterCard MIT/CIT category). |
| D-09 | Prompt Code is not valid | Test data defect | `8050` | [TD-TC-026350.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026350.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '8' = Purchase reversal; Card Type '050' = see Appendix E. |
| D-16 | Card Discretionary Block Data is not valid | Test data defect | `0129` | [TD-TC-026350.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026350.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `CardDiscretionaryBlockData` = `2901` - the expiry as YYMM (the original's MMYY `0129` with month and year swapped), as every follow-on transaction sends it. |
| D-09 | The Credential on File indicators are missing | Test data defect | `tables sent: 005, 031, 030, 032, 049` | [TD-TC-026350.step2.reversal.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026350.step2.reversal.json#L27) → `Variable Information Data Segment` | Add Table 056 sub-table 09 (MasterCard MIT/CIT category). |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-026350.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026350.step1.purchase.json#L9), [TD-TC-026350.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026350.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5532646284818206` | [TD-TC-026350.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026350.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `0129` | [TD-TC-026350.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026350.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5532646284818206` | [TD-TC-026350.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026350.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `0129` | [TD-TC-026350.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026350.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| S-01 | Expiry format for stored credentials is not stated | To confirm with BUYPASS / SME | `0129` | Card Discretionary Block Data (entry mode 10 steps) | Confirm the expiry format for entry mode 10 with BUYPASS. |
| N-01 | Step 2: same sequence number as the original - check failed | Intended violation of a negative test (correct) | `000002` | [TD-TC-026350.step2.reversal.json line 22](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026350.step2.reversal.json#L22) → `Standard Message Data Segment → SequenceNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `263501`). |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5532646284818206 / 0129` | [TD-TC-026350.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026350.step2.reversal.json#L14), [TD-TC-026350.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026350.step2.reversal.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5532646284818206=0129. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-026350.step1.purchase.json (click to expand)</summary>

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
      "AccountNumber": "5532646284818206",
      "CardDiscretionaryBlockData": "0129",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "263501",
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

<details open><summary>Test data - expected, step 1: TD-TC-026350.step1.purchase.json (changed lines end with //)</summary>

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
      "AccountNumber": "5532646284818206",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "0129",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "263501",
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

<details><summary>Test data - actual, step 2: TD-TC-026350.step2.reversal.json (click to expand)</summary>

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
      "AccountNumber": "5532646284818206",
      "CardDiscretionaryBlockData": "0129",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",
      "ApprovalNumber": "BCMVB8",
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

<details open><summary>Test data - expected, step 2: TD-TC-026350.step2.reversal.json (changed lines end with //)</summary>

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
      "AccountNumber": "5532646284818206",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "2901",  // INFO: the wire message sends AccountNumber '=' this value: 5532646284818206=0129; D-16: expiry as YYMM - the original's MMYY 0129 with month and year swapped (follow-on transaction, Section 10.1.8.2); I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",  // N-01: different from step 1 ('263501') on purpose - the rule this negative test breaks; keep
      "ApprovalNumber": "BCMVB8",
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

<a id="tc-026641"></a>

### TC-026641 (BR34_TS21_TC1) - Required field Sequence Number sent empty

**Test name:** BUYPASS ATL105 ECA/TeleCheck Debit Proprietary MERCHANT 01 POS Credential on File Merchandise Return Required field Sequence Number sent empty → declined. **What the test does:** step 1 sends `7050` (Merchandise return), expected Response Code `1`.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 358](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L358) · **Every field against ATL105:** [Result_MD_Folder/TC-026641.md](Result_MD_Folder/TC-026641.md) · **Step-by-step guide:** [TC-026641-Manual-Validation.md](Manual%20Validation/TC-026641-Manual-Validation.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Prompt Code is not valid | Test data defect | `7050` | [TD-TC-026641.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026641.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '7' = Merchandise return; Card Type '050' = see Appendix E. |
| D-09 | Table 030 (POS Condition Code) is missing | Test data defect | `tables sent: 005, 031` | [TD-TC-026641.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026641.json#L27) → `Variable Information Data Segment` | Add Table 030 (10 digits, values from Appendix Q) for the certified terminal. |
| D-09 | The Credential on File indicators are missing | Test data defect | `tables sent: 005, 031` | [TD-TC-026641.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026641.json#L27) → `Variable Information Data Segment` | Add Table 032 sub-table 08 = 'C' (Credential on File); Table 049 sub-table 02 (Transaction Initiation Indicator 'C' or 'M'); Table 056 sub-table 09 (MasterCard MIT/CIT category). |
| Q-03 | The quote cited for p.409 is not word-for-word in ATL105 | Citation issue | `spec_basis[6]` = `p.409: "Sequence Number: N max 6"` | test case record [test_cases.jsonl line 358](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L358) → `spec_basis[6]` | Quote the text exactly as it appears: "Each transaction has a unique Sequence Number.". |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-026641.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026641.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5532524287055243` | [TD-TC-026641.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026641.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `0727` | [TD-TC-026641.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026641.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| S-01 | Expiry format for stored credentials is not stated | To confirm with BUYPASS / SME | `0727` | Card Discretionary Block Data (entry mode 10 steps) | Confirm the expiry format for entry mode 10 with BUYPASS. |
| N-01 | Sequence Number is empty | Intended violation of a negative test (correct) | `(empty)` | [TD-TC-026641.json line 22](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026641.json#L22) → `Standard Message Data Segment → SequenceNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `Populate Sequence Number.`). |

<details><summary>Test data - actual, step 1: TD-TC-026641.json (click to expand)</summary>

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
      "AccountNumber": "5532524287055243",
      "CardDiscretionaryBlockData": "0727",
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

<details open><summary>Test data - expected, step 1: TD-TC-026641.json (changed lines end with //)</summary>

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
      "AccountNumber": "5532524287055243",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "0727",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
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

<a id="tc-026643"></a>

### TC-026643 (BR34_TS89_TC1) - Required field Prompt Code omitted

**Test name:** BUYPASS ATL105 ECA/TeleCheck Debit Proprietary SAMPLE Petroleum POS Magnetic Stripe Merchandise Return Required field Prompt Code omitted → declined. **What the test does:** step 1 sends `` (?), expected Response Code `1`.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 360](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L360) · **Every field against ATL105:** [Result_MD_Folder/TC-026643.md](Result_MD_Folder/TC-026643.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Table 005 value is not valid | Test data defect | `021` | [TD-TC-026643.json line 24](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026643.json#L24) → `Variable Information Data Segment → VariableInformationSection[0]` | 021 |
| Q-03 | The quote cited for p.400 is not word-for-word in ATL105 | Citation issue | `spec_basis[2]` = `p.400: "Prompt Code: AN max 4"` | test case record [test_cases.jsonl line 360](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L360) → `spec_basis[2]` | Quote the text exactly as it appears: "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters).". |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `KC47645707001` | [TD-TC-026643.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026643.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5532746879094955` | [TD-TC-026643.json line 11](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026643.json#L11) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `27061010087468125310` | [TD-TC-026643.json line 12](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026643.json#L12) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| N-01 | Prompt Code is empty | Intended violation of a negative test (correct) | `(empty)` | [TD-TC-026643.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026643.json#L10) → `Standard Message Data Segment → PromptCode` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `Populate Prompt Code.`). |

<details><summary>Test data - actual, step 1: TD-TC-026643.json (click to expand)</summary>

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
      "AccountNumber": "5532746879094955",
      "CardDiscretionaryBlockData": "27061010087468125310",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "266431",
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

<details open><summary>Test data - expected, step 1: TD-TC-026643.json (changed lines end with //)</summary>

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
      "AccountNumber": "5532746879094955",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "27061010087468125310",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "266431",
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

<a id="tc-026439"></a>

### TC-026439 (BR34_TS9_TC10) - Running total / state: Authorization Only -> Purchase/Capture -> Totals Request

**Test name:** BUYPASS ATL105 ECA/TeleCheck Debit Proprietary MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved. **What the test does:** step 1 sends `3050` (POS Authorization Only), expected Response Code `2`; step 2 sends `0050` (POS Purchase/Capture), expected Response Code `0`; step 3 sends `` (?), expected Response Code 5/6/B/D/N/W.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 202](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L202) · **Every field against ATL105:** [Result_MD_Folder/TC-026439.md](Result_MD_Folder/TC-026439.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Prompt Code is not valid | Test data defect | `3050` | [TD-TC-026439.step1.auth-only.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026439.step1.auth-only.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '3' = POS Authorization Only; Card Type '050' = see Appendix E. |
| D-11 | Prompt Code is not valid | Test data defect | `0050` | [TD-TC-026439.step2.completion.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026439.step2.completion.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '050' = see Appendix E. |
| D-11 | Card Label (Totals) is not valid | Test data defect | `PR  ` | [TD-TC-026439.step3.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026439.step3.totals.json#L20) → `Totals Data Segment → CardLabel` | A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket. |
| D-01 | The totals do not match the transactions of the flow | Test data defect | `count 00001, amount 00000000, grand total 00000000` | [TD-TC-026439.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026439.step3.totals.json#L5) → `Totals Data Segment` | Count 00001, amount 00001500, grand total 00001500 |
| I-05 | The device version fields of the Totals Request are generated values | Awaiting client input / run-time value | `F7UHCUCU, LT3D6CA7, 2FVBPBSS` | [TD-TC-026439.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026439.step3.totals.json#L5) → `Totals Data Segment` | Use the versions of the certified device that runs the test. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-026439.step1.auth-only.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026439.step1.auth-only.json#L9), [TD-TC-026439.step2.completion.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026439.step2.completion.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5532859739456361` | [TD-TC-026439.step1.auth-only.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026439.step1.auth-only.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `29081012883129940510` | [TD-TC-026439.step1.auth-only.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026439.step1.auth-only.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5532859739456361` | [TD-TC-026439.step2.completion.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026439.step2.completion.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `2908` | [TD-TC-026439.step2.completion.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026439.step2.completion.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| S-02 | The Authorization Only step has no AO bucket in the totals | To confirm with BUYPASS / SME | `PR  ` | [TD-TC-026439.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026439.step3.totals.json#L5) → `Totals Data Segment` | Confirm with BUYPASS whether the AO bucket is sent after the authorization is completed. |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5532859739456361 / 2908` | [TD-TC-026439.step2.completion.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026439.step2.completion.json#L14), [TD-TC-026439.step2.completion.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026439.step2.completion.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5532859739456361=2908. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-026439.step1.auth-only.json (click to expand)</summary>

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
      "AccountNumber": "5532859739456361",
      "CardDiscretionaryBlockData": "29081012883129940510",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "264391",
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

<details open><summary>Test data - expected, step 1: TD-TC-026439.step1.auth-only.json (changed lines end with //)</summary>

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
      "AccountNumber": "5532859739456361",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "29081012883129940510",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "264391",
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

<details><summary>Test data - actual, step 2: TD-TC-026439.step2.completion.json (click to expand)</summary>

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
      "AccountNumber": "5532859739456361",
      "CardDiscretionaryBlockData": "2908",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "264391",
      "ApprovalNumber": "OB4NF9",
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

<details open><summary>Test data - expected, step 2: TD-TC-026439.step2.completion.json (changed lines end with //)</summary>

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
      "AccountNumber": "5532859739456361",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "2908",  // INFO: the wire message sends AccountNumber '=' this value: 5532859739456361=2908; I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "264391",
      "ApprovalNumber": "OB4NF9",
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

<details><summary>Test data - actual, step 3: TD-TC-026439.step3.totals.json (click to expand)</summary>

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
      "HardwareVersion": "F7UHCUCU",
      "SoftwareVersion": "LT3D6CA7",
      "FirmwareVersion": "2FVBPBSS",
      "SequenceNumber": "264392",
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

<details open><summary>Test data - expected, step 3: TD-TC-026439.step3.totals.json (changed lines end with //)</summary>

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
      "HardwareVersion": "F7UHCUCU",
      "SoftwareVersion": "LT3D6CA7",
      "FirmwareVersion": "2FVBPBSS",
      "SequenceNumber": "264392",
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

<a id="tc-026452"></a>

### TC-026452 (BR34_TS10_TC9) - Running total / state: Authorization Only -> Purchase/Capture -> Totals Request

**Test name:** BUYPASS ATL105 ECA/TeleCheck Debit Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved. **What the test does:** step 1 sends `3050` (POS Authorization Only), expected Response Code `2`; step 2 sends `0050` (POS Purchase/Capture), expected Response Code `0`; step 3 sends `` (?), expected Response Code 5/6/B/D/N/W.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 213](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L213) · **Every field against ATL105:** [Result_MD_Folder/TC-026452.md](Result_MD_Folder/TC-026452.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Prompt Code is not valid | Test data defect | `3050` | [TD-TC-026452.step1.auth-only.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026452.step1.auth-only.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '3' = POS Authorization Only; Card Type '050' = see Appendix E. |
| D-11 | Prompt Code is not valid | Test data defect | `0050` | [TD-TC-026452.step2.completion.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026452.step2.completion.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '050' = see Appendix E. |
| D-11 | Card Label (Totals) is not valid | Test data defect | `PR  ` | [TD-TC-026452.step3.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026452.step3.totals.json#L20) → `Totals Data Segment → CardLabel` | A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket. |
| D-01 | The totals do not match the transactions of the flow | Test data defect | `count 00001, amount 00000000, grand total 00000000` | [TD-TC-026452.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026452.step3.totals.json#L5) → `Totals Data Segment` | Count 00001, amount 00001500, grand total 00001500 |
| I-05 | The device version fields of the Totals Request are generated values | Awaiting client input / run-time value | `SWBC7YCZ, S8RMEE8I, LQJFH751` | [TD-TC-026452.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026452.step3.totals.json#L5) → `Totals Data Segment` | Use the versions of the certified device that runs the test. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-026452.step1.auth-only.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026452.step1.auth-only.json#L9), [TD-TC-026452.step2.completion.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026452.step2.completion.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5560872119082868` | [TD-TC-026452.step1.auth-only.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026452.step1.auth-only.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `30072018742760766810` | [TD-TC-026452.step1.auth-only.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026452.step1.auth-only.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5560872119082868` | [TD-TC-026452.step2.completion.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026452.step2.completion.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `3007` | [TD-TC-026452.step2.completion.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026452.step2.completion.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| S-02 | The Authorization Only step has no AO bucket in the totals | To confirm with BUYPASS / SME | `PR  ` | [TD-TC-026452.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026452.step3.totals.json#L5) → `Totals Data Segment` | Confirm with BUYPASS whether the AO bucket is sent after the authorization is completed. |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5560872119082868 / 3007` | [TD-TC-026452.step2.completion.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026452.step2.completion.json#L14), [TD-TC-026452.step2.completion.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026452.step2.completion.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5560872119082868=3007. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-026452.step1.auth-only.json (click to expand)</summary>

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
      "AccountNumber": "5560872119082868",
      "CardDiscretionaryBlockData": "30072018742760766810",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "264521",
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

<details open><summary>Test data - expected, step 1: TD-TC-026452.step1.auth-only.json (changed lines end with //)</summary>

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
      "AccountNumber": "5560872119082868",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "30072018742760766810",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "264521",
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

<details><summary>Test data - actual, step 2: TD-TC-026452.step2.completion.json (click to expand)</summary>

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
      "AccountNumber": "5560872119082868",
      "CardDiscretionaryBlockData": "3007",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "264521",
      "ApprovalNumber": "ZUJ36J",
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

<details open><summary>Test data - expected, step 2: TD-TC-026452.step2.completion.json (changed lines end with //)</summary>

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
      "AccountNumber": "5560872119082868",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "3007",  // INFO: the wire message sends AccountNumber '=' this value: 5560872119082868=3007; I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "264521",
      "ApprovalNumber": "ZUJ36J",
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

<details><summary>Test data - actual, step 3: TD-TC-026452.step3.totals.json (click to expand)</summary>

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
      "HardwareVersion": "SWBC7YCZ",
      "SoftwareVersion": "S8RMEE8I",
      "FirmwareVersion": "LQJFH751",
      "SequenceNumber": "264522",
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

<details open><summary>Test data - expected, step 3: TD-TC-026452.step3.totals.json (changed lines end with //)</summary>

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
      "HardwareVersion": "SWBC7YCZ",
      "SoftwareVersion": "S8RMEE8I",
      "FirmwareVersion": "LQJFH751",
      "SequenceNumber": "264522",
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

<a id="tc-026217"></a>

### TC-026217 (BR34_TS1_TC1) - Happy path: Purchase/Capture (returns Universal Unique Identifier) -> Purchase Reversal sending Table 029 Universal Unique Identifier

**Test name:** BUYPASS ATL105 ECA/TeleCheck Debit Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved. **What the test does:** step 1 sends `0050` (POS Purchase/Capture), expected Response Code `0`; step 2 sends `8050` (Purchase reversal), expected Response Code 0/2.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 1](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L1) · **Every field against ATL105:** [Result_MD_Folder/TC-026217.md](Result_MD_Folder/TC-026217.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Prompt Code is not valid | Test data defect | `0050` | [TD-TC-026217.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026217.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '050' = see Appendix E. |
| D-11 | Prompt Code is not valid | Test data defect | `8050` | [TD-TC-026217.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026217.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '8' = Purchase reversal; Card Type '050' = see Appendix E. |
| C-04 | The test case accepts several Response Codes instead of one | Test case issue to correct | `expected_response.response_code (step 2)` = `null` | test case record [test_cases.jsonl line 1](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L1) → `expected_response.response_code (step 2)` | State the one expected Response Code for this transaction type (from BUYPASS or a reference run). |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-026217.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026217.step1.purchase.json#L9), [TD-TC-026217.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026217.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5560854192790674` | [TD-TC-026217.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026217.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `30111014347580143510` | [TD-TC-026217.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026217.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5560854192790674` | [TD-TC-026217.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026217.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `3011` | [TD-TC-026217.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026217.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5560854192790674 / 3011` | [TD-TC-026217.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026217.step2.reversal.json#L14), [TD-TC-026217.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026217.step2.reversal.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5560854192790674=3011. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-026217.step1.purchase.json (click to expand)</summary>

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
      "AccountNumber": "5560854192790674",
      "CardDiscretionaryBlockData": "30111014347580143510",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "262171",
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

<details open><summary>Test data - expected, step 1: TD-TC-026217.step1.purchase.json (changed lines end with //)</summary>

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
      "AccountNumber": "5560854192790674",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "30111014347580143510",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "262171",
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

<details><summary>Test data - actual, step 2: TD-TC-026217.step2.reversal.json (click to expand)</summary>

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
      "AccountNumber": "5560854192790674",
      "CardDiscretionaryBlockData": "3011",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "262171",
      "ApprovalNumber": "7JR94Y",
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

<details open><summary>Test data - expected, step 2: TD-TC-026217.step2.reversal.json (changed lines end with //)</summary>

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
      "AccountNumber": "5560854192790674",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "3011",  // INFO: the wire message sends AccountNumber '=' this value: 5560854192790674=3011; I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "262171",
      "ApprovalNumber": "7JR94Y",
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

<a id="tc-026244"></a>

### TC-026244 (BR34_TS1_TC26) - Running total / state: Purchase/Capture approved -> Totals Request

**Test name:** BUYPASS ATL105 ECA/TeleCheck Debit Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals include it) → approved. **What the test does:** step 1 sends `0050` (POS Purchase/Capture), expected Response Code `0`; step 2 sends `` (?), expected Response Code 5/6/B/D/N/W.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 26](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L26) · **Every field against ATL105:** [Result_MD_Folder/TC-026244.md](Result_MD_Folder/TC-026244.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Prompt Code is not valid | Test data defect | `0050` | [TD-TC-026244.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026244.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '050' = see Appendix E. |
| D-11 | Card Label (Totals) is not valid | Test data defect | `PR  ` | [TD-TC-026244.step2.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026244.step2.totals.json#L20) → `Totals Data Segment → CardLabel` | A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket. |
| I-05 | The device version fields of the Totals Request are generated values | Awaiting client input / run-time value | `ACLLEVOG, Z5N6B7JZ, 15R9AQ4V` | [TD-TC-026244.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026244.step2.totals.json#L5) → `Totals Data Segment` | Use the versions of the certified device that runs the test. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-026244.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026244.step1.purchase.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5563880279134475` | [TD-TC-026244.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026244.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `30091010261924919410` | [TD-TC-026244.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026244.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |

<details><summary>Test data - actual, step 1: TD-TC-026244.step1.purchase.json (click to expand)</summary>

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
      "AccountNumber": "5563880279134475",
      "CardDiscretionaryBlockData": "30091010261924919410",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "262441",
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

<details open><summary>Test data - expected, step 1: TD-TC-026244.step1.purchase.json (changed lines end with //)</summary>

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
      "AccountNumber": "5563880279134475",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "30091010261924919410",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "262441",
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

<details><summary>Test data - actual, step 2: TD-TC-026244.step2.totals.json (click to expand)</summary>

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
      "HardwareVersion": "ACLLEVOG",
      "SoftwareVersion": "Z5N6B7JZ",
      "FirmwareVersion": "15R9AQ4V",
      "SequenceNumber": "262442",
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

<details open><summary>Test data - expected, step 2: TD-TC-026244.step2.totals.json (changed lines end with //)</summary>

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
      "HardwareVersion": "ACLLEVOG",
      "SoftwareVersion": "Z5N6B7JZ",
      "FirmwareVersion": "15R9AQ4V",
      "SequenceNumber": "262442",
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

<a id="tc-026248"></a>

### TC-026248 (BR34_TS1_TC29) - Happy path: Cancellation as described on p.85 (support to confirm)

**Test name:** BUYPASS ATL105 ECA/TeleCheck Debit Proprietary MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → approved. **What the test does:** step 1 sends `S050` (Cancellation), expected Response Code 0/2.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 29](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L29) · **Every field against ATL105:** [Result_MD_Folder/TC-026248.md](Result_MD_Folder/TC-026248.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Prompt Code is not valid | Test data defect | `S050` | [TD-TC-026248.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026248.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type 'S' = Cancellation; Card Type '050' = see Appendix E. |
| D-11 | Approval Number is empty | Test data defect | `(empty)` | [TD-TC-026248.json line 23](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026248.json#L23) → `Standard Message Data Segment → ApprovalNumber` | Populate Approval Number. |
| C-04 | The test case accepts several Response Codes instead of one | Test case issue to correct | `expected_response.response_code (step 1)` = `null` | test case record [test_cases.jsonl line 29](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L29) → `expected_response.response_code (step 1)` | State the one expected Response Code for this transaction type (from BUYPASS or a reference run). |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-026248.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026248.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5560915594721516` | [TD-TC-026248.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026248.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `2911` | [TD-TC-026248.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026248.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5560915594721516 / 2911` | [TD-TC-026248.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026248.json#L14), [TD-TC-026248.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026248.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5560915594721516=2911. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-026248.json (click to expand)</summary>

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
      "AccountNumber": "5560915594721516",
      "CardDiscretionaryBlockData": "2911",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "262481",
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

<details open><summary>Test data - expected, step 1: TD-TC-026248.json (changed lines end with //)</summary>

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
      "AccountNumber": "5560915594721516",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "2911",  // INFO: the wire message sends AccountNumber '=' this value: 5560915594721516=2911; I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "262481",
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

<a id="tc-026340"></a>

### TC-026340 (BR34_TS5_TC1) - Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information

**Test name:** BUYPASS ATL105 ECA/TeleCheck Debit Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved. **What the test does:** step 1 sends `0050` (POS Purchase/Capture), expected Response Code `0`.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 112](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L112) · **Every field against ATL105:** [Result_MD_Folder/TC-026340.md](Result_MD_Folder/TC-026340.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Prompt Code is not valid | Test data defect | `0050` | [TD-TC-026340.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026340.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '050' = see Appendix E. |
| D-11 | The Credential on File indicators are missing | Test data defect | `tables sent: 005, 031, 030, 032, 049` | [TD-TC-026340.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026340.json#L27) → `Variable Information Data Segment` | Add Table 056 sub-table 09 (MasterCard MIT/CIT category). |
| Q-03 | The quote cited for p.153 is not word-for-word in ATL105 | Citation issue | `spec_basis[1]` = `p.153: "stored credential POS Entry Mode value of '10'"` | test case record [test_cases.jsonl line 112](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L112) → `spec_basis[1]` | Quote the text exactly as it appears on the page. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-026340.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026340.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5532573609724937` | [TD-TC-026340.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026340.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `0132` | [TD-TC-026340.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026340.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| S-01 | Expiry format for stored credentials is not stated | To confirm with BUYPASS / SME | `0132` | Card Discretionary Block Data (entry mode 10 steps) | Confirm the expiry format for entry mode 10 with BUYPASS. |

<details><summary>Test data - actual, step 1: TD-TC-026340.json (click to expand)</summary>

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
      "AccountNumber": "5532573609724937",
      "CardDiscretionaryBlockData": "0132",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "263401",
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

<details open><summary>Test data - expected, step 1: TD-TC-026340.json (changed lines end with //)</summary>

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
      "AccountNumber": "5532573609724937",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "0132",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "263401",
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

<a id="tc-026229"></a>

### TC-026229 (BR34_TS1_TC12) - Single rule broken: Purchase/Capture -> Purchase Reversal with Terminal Identifier not matching the original -> declined

**Test name:** BUYPASS ATL105 ECA/TeleCheck Debit Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm). **What the test does:** step 1 sends `0050` (POS Purchase/Capture), expected Response Code `0`; step 2 sends `8050` (Purchase reversal), expected Response Code `1`.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 12](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L12) · **Every field against ATL105:** [Result_MD_Folder/TC-026229.md](Result_MD_Folder/TC-026229.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Prompt Code is not valid | Test data defect | `0050` | [TD-TC-026229.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026229.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '050' = see Appendix E. |
| D-09 | Prompt Code is not valid | Test data defect | `8050` | [TD-TC-026229.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026229.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '8' = Purchase reversal; Card Type '050' = see Appendix E. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-026229.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026229.step1.purchase.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5533391964684250` | [TD-TC-026229.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026229.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `28071016120135396610` | [TD-TC-026229.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026229.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5533391964684250` | [TD-TC-026229.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026229.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `2807` | [TD-TC-026229.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026229.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| C-07 | The 'different terminal' is a generated value not set up at BUYPASS | To confirm with BUYPASS / SME | `JX41894821002` | [TD-TC-026229.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026229.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Use a second real terminal of the same merchant. |
| N-01 | Step 2: same terminal as the original - check failed | Intended violation of a negative test (correct) | `JX41894821002` | [TD-TC-026229.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026229.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `JX41894821001`). |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5533391964684250 / 2807` | [TD-TC-026229.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026229.step2.reversal.json#L14), [TD-TC-026229.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026229.step2.reversal.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5533391964684250=2807. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-026229.step1.purchase.json (click to expand)</summary>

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
      "AccountNumber": "5533391964684250",
      "CardDiscretionaryBlockData": "28071016120135396610",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "262291",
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

<details open><summary>Test data - expected, step 1: TD-TC-026229.step1.purchase.json (changed lines end with //)</summary>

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
      "AccountNumber": "5533391964684250",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "28071016120135396610",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "262291",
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

<details><summary>Test data - actual, step 2: TD-TC-026229.step2.reversal.json (click to expand)</summary>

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
      "AccountNumber": "5533391964684250",
      "CardDiscretionaryBlockData": "2807",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "262291",
      "ApprovalNumber": "RE6WPS",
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

<details open><summary>Test data - expected, step 2: TD-TC-026229.step2.reversal.json (changed lines end with //)</summary>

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
      "AccountNumber": "5533391964684250",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "2807",  // INFO: the wire message sends AccountNumber '=' this value: 5533391964684250=2807; I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "262291",
      "ApprovalNumber": "RE6WPS",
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

<a id="tc-026509"></a>

### TC-026509 (BR34_TS15_TC2) - Single rule broken: Mail/Phone Authorization Only -> Mail/Phone Purchase with Sequence Number not matching the original -> declined

**Test name:** BUYPASS ATL105 ECA/TeleCheck Debit Proprietary MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only, then Mail/Phone Purchase with Sequence Number different from the original → declined (to confirm). **What the test does:** step 1 sends `B050` (Mail/Phone Authorization Only), expected Response Code `2`; step 2 sends `6050` (Mail/Phone Purchase), expected Response Code `1`.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 261](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L261) · **Every field against ATL105:** [Result_MD_Folder/TC-026509.md](Result_MD_Folder/TC-026509.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Prompt Code is not valid | Test data defect | `B050` | [TD-TC-026509.step1.moto-auth-only.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026509.step1.moto-auth-only.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type 'B' = Mail/Phone Authorization Only; Card Type '050' = see Appendix E. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-026509.step1.moto-auth-only.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026509.step1.moto-auth-only.json#L9), [TD-TC-026509.step2.completion.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026509.step2.completion.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5569599591064343` | [TD-TC-026509.step1.moto-auth-only.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026509.step1.moto-auth-only.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `0528` | [TD-TC-026509.step1.moto-auth-only.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026509.step1.moto-auth-only.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5569599591064343` | [TD-TC-026509.step2.completion.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026509.step2.completion.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `0528` | [TD-TC-026509.step2.completion.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026509.step2.completion.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| S-05 | Completion of a Mail/Phone Authorization Only: Transaction Type to confirm | To confirm with BUYPASS / SME | `6050` | [TD-TC-026509.step2.completion.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026509.step2.completion.json#L10) → `Standard Message Data Segment → PromptCode` | Confirm with BUYPASS whether a Mail/Phone Authorization Only is completed with Transaction Type 6 or 0. |
| N-01 | Step 2: same sequence number as the original - check failed | Intended violation of a negative test (correct) | `000002` | [TD-TC-026509.step2.completion.json line 22](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026509.step2.completion.json#L22) → `Standard Message Data Segment → SequenceNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `265091`). |
| V-01 | Card Discretionary Block Data is not valid | AI validator rule not applicable - value checked and correct | `0528` | [TD-TC-026509.step2.completion.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026509.step2.completion.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | This step completes the Authorization Only of step 1 (preauthorized Purchase/Capture). Credit completions send Account Number = YYMM (Section 10.1.8.2), which is what the file has; the AI rule treated the step as a new purchase. |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5569599591064343 / 0528` | [TD-TC-026509.step2.completion.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026509.step2.completion.json#L14), [TD-TC-026509.step2.completion.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026509.step2.completion.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5569599591064343=0528. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-026509.step1.moto-auth-only.json (click to expand)</summary>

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
      "AccountNumber": "5569599591064343",
      "CardDiscretionaryBlockData": "0528",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "265091",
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

<details open><summary>Test data - expected, step 1: TD-TC-026509.step1.moto-auth-only.json (changed lines end with //)</summary>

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
      "AccountNumber": "5569599591064343",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "0528",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "265091",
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

<details><summary>Test data - actual, step 2: TD-TC-026509.step2.completion.json (click to expand)</summary>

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
      "AccountNumber": "5569599591064343",
      "CardDiscretionaryBlockData": "0528",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",
      "ApprovalNumber": "936YC1",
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

<details open><summary>Test data - expected, step 2: TD-TC-026509.step2.completion.json (changed lines end with //)</summary>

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
      "AccountNumber": "5569599591064343",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "0528",  // INFO: the wire message sends AccountNumber '=' this value: 5569599591064343=0528; I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",  // N-01: different from step 1 ('265091') on purpose - the rule this negative test breaks; keep
      "ApprovalNumber": "936YC1",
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

<a id="tc-026536"></a>

### TC-026536 (BR34_TS17_TC8) - Running total / state: Merchandise Return approved -> Totals Request

**Test name:** BUYPASS ATL105 ECA/TeleCheck Debit Proprietary MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved. **What the test does:** step 1 sends `7050` (Merchandise return), expected Response Code 0/2; step 2 sends `` (?), expected Response Code 5/6/B/D/N/W.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 285](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L285) · **Every field against ATL105:** [Result_MD_Folder/TC-026536.md](Result_MD_Folder/TC-026536.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Prompt Code is not valid | Test data defect | `7050` | [TD-TC-026536.step1.return.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026536.step1.return.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '7' = Merchandise return; Card Type '050' = see Appendix E. |
| D-11 | Card Label (Totals) is not valid | Test data defect | `PR  ` | [TD-TC-026536.step2.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026536.step2.totals.json#L20) → `Totals Data Segment → CardLabel` | A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket. |
| C-04 | The test case does not state the expected Response Code | Test case issue to correct | `step 1 expected_response` = `null` | test case record [test_cases.jsonl line 285](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L285) → `step 1 expected_response` | State the expected Response Code for this transaction type (from BUYPASS or a reference run). |
| I-05 | The device version fields of the Totals Request are generated values | Awaiting client input / run-time value | `AEX316ZQ, VFQ1FBEY, 4Y8TNHS7` | [TD-TC-026536.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026536.step2.totals.json#L5) → `Totals Data Segment` | Use the versions of the certified device that runs the test. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-026536.step1.return.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026536.step1.return.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5568162629812000` | [TD-TC-026536.step1.return.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026536.step1.return.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `30071015387571188510` | [TD-TC-026536.step1.return.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026536.step1.return.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| S-06 | The totals do not match the transactions of the flow | To confirm with BUYPASS / SME | `count 00001, amount 00000000, grand total 00000000` | [TD-TC-026536.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026536.step2.totals.json#L5) → `Totals Data Segment` | Confirm with BUYPASS how a negative net amount is reported in the Totals Request. |

<details><summary>Test data - actual, step 1: TD-TC-026536.step1.return.json (click to expand)</summary>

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
      "AccountNumber": "5568162629812000",
      "CardDiscretionaryBlockData": "30071015387571188510",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "265361",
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

<details open><summary>Test data - expected, step 1: TD-TC-026536.step1.return.json (changed lines end with //)</summary>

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
      "AccountNumber": "5568162629812000",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "30071015387571188510",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "265361",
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

<details><summary>Test data - actual, step 2: TD-TC-026536.step2.totals.json (click to expand)</summary>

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
      "HardwareVersion": "AEX316ZQ",
      "SoftwareVersion": "VFQ1FBEY",
      "FirmwareVersion": "4Y8TNHS7",
      "SequenceNumber": "265362",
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

<details open><summary>Test data - expected, step 2: TD-TC-026536.step2.totals.json (changed lines end with //)</summary>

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
      "HardwareVersion": "AEX316ZQ",
      "SoftwareVersion": "VFQ1FBEY",
      "FirmwareVersion": "4Y8TNHS7",
      "SequenceNumber": "265362",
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

1. **Follow-on steps send the keyed card's expiry as MMYY instead of YYMM** - open [TC-026290](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L67) and read the test name and objective, then open [TD-TC-026290.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026290.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData`: actual `1027`; expected: `CardDiscretionaryBlockData` = `2710` - the expiry as YYMM (the original's MMYY `1027` with month and year swapped), as every follow-on transaction sends it.
2. **Other negative tests that break a second rule besides the one under test** - open [TC-026290](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L67) and read the test name and objective, then open [TD-TC-026290.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026290.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode`: actual `0050`; expected: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '050' = see Appendix E.
3. **Totals Request does not match the transactions of the flow** - open [TC-026439](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L202) and read the test name and objective, then open [TD-TC-026439.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026439.step3.totals.json#L5) → `Totals Data Segment`: actual `count 00001, amount 00000000, grand total 00000000`; expected: Count 00001, amount 00001500, grand total 00001500
4. **The Terminal Identifier is a generated placeholder, yet the test cases are marked ready** - open [TC-026290](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L67) and read the test name and objective, then open [TD-TC-026290.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026290.step1.purchase.json#L9), [TD-TC-026290.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026290.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier`: actual `JX41894821001`; expected: Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier.
5. **Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)** - open [TC-026439](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L202) and read the test name and objective, then open [TD-TC-026439.step1.auth-only.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026439.step1.auth-only.json#L10) → `Standard Message Data Segment → PromptCode`: actual `3050`; expected: A value that meets: Transaction Type '3' = POS Authorization Only; Card Type '050' = see Appendix E.
6. **'Different terminal' negative tests use a terminal BUYPASS does not know** - open [TC-026229](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L12) and read the test name and objective, then open [TD-TC-026229.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026229.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier`: actual `JX41894821002`; expected: Use a second real terminal of the same merchant.
7. **Mail/Phone Authorization Only completed with Transaction Type 6 - the code is to be confirmed** - open [TC-026509](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L261) and read the test name and objective, then open [TD-TC-026509.step2.completion.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026509.step2.completion.json#L10) → `Standard Message Data Segment → PromptCode`: actual `6050`; expected: Confirm with BUYPASS whether a Mail/Phone Authorization Only is completed with Transaction Type 6 or 0.
8. **Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value)** - open [TC-026290](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L67) and read the test name and objective, then open [TD-TC-026290.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026290.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber`: actual `5560839525250686`; expected: Client to supply the value; recalculate the segment length when it is filled in.
9. **Expiry format for stored credentials (entry mode 10) not stated** - open [TC-026350](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L121) and read the test name and objective, then open Card Discretionary Block Data (entry mode 10 steps): actual `0129`; expected: Confirm the expiry format for entry mode 10 with BUYPASS.
10. **Totals Request device versions are generated placeholders** - open [TC-026439](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L202) and read the test name and objective, then open [TD-TC-026439.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026439.step3.totals.json#L5) → `Totals Data Segment`: actual `F7UHCUCU, LT3D6CA7, 2FVBPBSS`; expected: Use the versions of the certified device that runs the test.
11. **Totals: Authorization Only (AO) bucket after the flow** - open [TC-026439](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L202) and read the test name and objective, then open [TD-TC-026439.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026439.step3.totals.json#L5) → `Totals Data Segment`: actual `PR  `; expected: Confirm with BUYPASS whether the AO bucket is sent after the authorization is completed.
12. **Expected Response Code not stated for a step, or several codes accepted** - open [TC-026217](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L1) and read the test name and objective, then open test case record [test_cases.jsonl line 1](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L1) → `expected_response.response_code (step 2)`: actual `expected_response.response_code (step 2)` = `null`; expected: State the one expected Response Code for this transaction type (from BUYPASS or a reference run).
13. **Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts** - open [TC-026536](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L285) and read the test name and objective, then open [TD-TC-026536.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026536.step2.totals.json#L5) → `Totals Data Segment`: actual `count 00001, amount 00000000, grand total 00000000`; expected: Confirm with BUYPASS how a negative net amount is reported in the Totals Request.
14. **ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context** - open [TC-026641](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L358) and read the test name and objective, then open test case record [test_cases.jsonl line 358](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L358) → `spec_basis[6]`: actual `spec_basis[6]` = `p.409: "Sequence Number: N max 6"`; expected: Quote the text exactly as it appears: "Each transaction has a unique Sequence Number.".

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

4 rule(s) of these segments / tables are new or updated in v2026-5 - the AI review checks each one against the test data ([ATL105_AI_Review_Worklist.md](ATL105_AI_Review_Worklist.md), part A):

- **VARINFO-RULE-196** (compendium p.263; spec pI-88) [new in v2026-5]: "Table 082 → TTN unique per Original (Estimated) Auth; identical value on all subsequent txns tied to that original until the IA series completes (new v2026-5) pI-88" - about info table I-082
- **VARINFO-RULE-167** (compendium p.262; spec pI-27) [new in v2026-5]: "Table 032 sub-table 11 → Reserved; not interpreted as Online Refund/Refund Authorization Indicator (new v2026-5) pI-27" - about info table I-032
- **ADDINFO-RULE-058** (compendium p.265; spec pK-30–pK-31) [new in v2026-5]: "Table 039 returned only when request had I-049/26; Table Length 001; value ∈ {1,2,3} (new v2026-5) pK-30–pK-31" - about info table I-049
- **ADDINFO-RULE-061** (compendium p.265; spec pK-33) [new in v2026-5]: "Table 045 Applied Special Service (length 001, numeric) returned only if I-049/27 = Y (new v2026-5) pK-33" - about info table I-049

Also new or updated, but about other card brands or networks only (not checked for a ECA/TeleCheck Debit Proprietary run): CODE-RULE-063, ELEM-B-RULE-140, VARINFO-RULE-195, VARINFO-RULE-197, ADDINFO-RULE-046, ADDINFO-RULE-051, ADDINFO-RULE-060, ADDINFO-RULE-062, ADDINFO-RULE-063.

Retired in v2026-5 and never used as a basis: VARINFO-RULE-063, VARINFO-RULE-160 (Online Refund - Table 032 sub-table 11 and Appendix X are Reserved).

## AI review (Copilot) - recorded in the ATL105 knowledge base

<!-- ATL105-KB:AI-REVIEW:BEGIN -->
Run key `eca_telecheck_debit_proprietary:main:20261130-174118-d7fe6b` - 22 result(s) recorded by the AI / SME review between 2026-11-30T18:10 and 2026-11-30T18:24: NEEDS_SME 11 · REJECTED 6 · CONFIRMED 4 · COMPLIANT 1. Every rule id and quote was checked against the ATL105 v2026-5 compendium when it was recorded (`add-finding` refuses anything else); corrected results are replaced by their correction.

| # | Result id | Verdict | Test case | Defect id | Field | Observed | Expected | Compendium basis | Confidence | Rationale | By |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | `265669ef` | **NEEDS_SME** | TC-026235 | NONE | Segment 111 -> Table 082 | `3688; awaiting_client_value` | Unique TTN per open original IA; retained across its series | VARINFO-RULE-196 | medium | Worklist main A1: Opened TD-TC-026235.json and its sidecar, which explicitly awaits a unique client/simulator transaction ID for Table 082. A single original request with a provisional value cannot establish terminal-wide uniqueness or retention across subsequent transactions of the series. | copilot |
| 2 | `fbc1166e` | **COMPLIANT** | TC-026340 | NONE | Segment 111 -> Table 032 | `08001C` | Do not send or interpret sub-table 11 as a refund authorization indicator | VARINFO-RULE-167 | high | Worklist main A2: Opened TD-TC-026340.json and its sidecar; Table 032 carries sub-table(s) 08, not the reserved sub-table 11. | copilot |
| 3 | `9f35cb3b` | **NEEDS_SME** | TC-026340 | NONE | Request I-049/26; response K-039 | `I-049=021C; gating sub-table 26 absent; no captured response` | Check a returned Table 039 against its request gate | ADDINFO-RULE-058 | medium | Worklist main A3: Opened TD-TC-026340.json and its sidecar. The request lacks Table 049 sub-table 26, but no actual Segment 112 response is supplied; the response table's presence, value and length cannot be certified from a request. | copilot |
| 4 | `9445a48c` | **NEEDS_SME** | TC-026340 | NONE | Request I-049/27; response K-045 | `I-049=021C; gating sub-table 27 absent; no captured response` | Check a returned Table 045 against its request gate | ADDINFO-RULE-061 | medium | Worklist main A4: Opened TD-TC-026340.json and its sidecar. The request lacks Table 049 sub-table 27, but no actual Segment 112 response is supplied; the response table's presence, value and length cannot be certified from a request. | copilot |
| 5 | `2b5d2a67` | **NEEDS_SME** | TC-026290 | D-16 (FIELD_12) | Step 2 Segment 100 -> CardDiscretionaryBlockData | `1027 (step 1 keyed MMYY 1027; Table 005=011)` | BUYPASS-confirmed follow-on card data format for ECA TeleCheck Debit Proprietary (if YYMM as for credit, debit and stored value: 2710) | - | medium | Worklist main C1: Opened TD-TC-026290.step1.purchase.json and TD-TC-026290.step2.reversal.json (line 15) with their sidecars. Step 2 is a follow-on of the keyed step 1 (expiry MMYY 1027) and repeats 1027, which read in the storage format YYMM is month 27 - not a valid month. ATL105 states the YYMM f | copilot |
| 6 | `955adb93` | **REJECTED** | TC-026228 | D-09 (FIELD_78) | Segment 100 -> PromptCode -> CardType | `0050 (card type 050)` | An Appendix E-2b financial card type of the proprietary card family (050 is listed as '050 Valero Energy Corporation Proprietary'); not 020 Credit | - | high | Worklist main C2: Opened TD-TC-026228.step1.purchase.json. The validator expects card type 020 (Credit) on every request, but this is a ECA TeleCheck Debit Proprietary test and Appendix E-2b lists 050 as a financial Prompt Code card type of the proprietary card family; the 'not 020' finding is a fra | copilot |
| 7 | `dd9da7e5` | **CONFIRMED** | TC-026439 | D-01 (TOTALS_FLOW_MISMATCH) | Step 3 Segment 105 -> totals | `PR count 00001, amount 00000000, grand total 00000000` | count 00001, amount 00001500, grand total 00001500 for this flow | CODE-RULE-052 | high | Worklist main C3: Opened all 3 requests and sidecars and recomputed the Section 9.2 effect of the financial legs (step1 type 3 authorization only (AO bucket, outside the grand total) 1500; step2 type 0 purchase 1500): the expected card bucket is count 00001, amount 00001500, grand total 00001500, bu | copilot |
| 8 | `60c7e7d0` | **REJECTED** | TC-026217 | D-11 (FIELD_78) | Segment 100 -> PromptCode -> CardType | `0050 (card type 050)` | An Appendix E-2b financial card type of the proprietary card family (050 is listed as '050 Valero Energy Corporation Proprietary'); not 020 Credit | - | high | Worklist main C4: Opened TD-TC-026217.step1.purchase.json. The validator expects card type 020 (Credit) on every request, but this is a ECA TeleCheck Debit Proprietary test and Appendix E-2b lists 050 as a financial Prompt Code card type of the proprietary card family; the 'not 020' finding is a fra | copilot |
| 9 | `da068be5` | **REJECTED** | TC-026229 | C-07 (X_NEG_RANDOM_TERMINAL) | Step 2 Segment 100 -> TerminalIdentifier | `JX41894821002 (step 1 JX41894821001)` | A second terminal assigned and set up by BUYPASS for execution | - | high | Worklist main C5: Opened TD-TC-026229.step1.purchase.json, TD-TC-026229.step2.reversal.json and their sidecars. The different-terminal step deliberately uses a second generated Terminal Identifier (JX41894821002); the recorded BA/dev decision for C-07 classes this generated terminal as an environmen | copilot |
| 10 | `494a2f32` | **NEEDS_SME** | TC-026509 | S-05 (X_MOTO_COMPLETION_CODE) | Step 2 Segment 100 -> PromptCode | `6050` | BUYPASS-confirmed Mail/Phone completion Transaction Type | - | medium | Worklist main C6: Opened both Mail/Phone requests and sidecars. The completion step sends Transaction Type 6; the worklist names the completion-code choice as unresolved and no compendium rule read here decides it, so no other code is substituted. Files opened: TD-TC-026509.step1.moto-auth-only.json | copilot |
| 11 | `6c33f6c6` | **NEEDS_SME** | TC-026217 | C-04 (EXPECTED_RESPONSE_OPEN) | Expected Response Code | `any of 0, 2` | An operation-specific Response Code oracle | - | medium | Worklist main C7: Opened the test case definition, its request(s) and sidecar(s); the definition accepts several Response Codes (any of 0, 2) instead of one. Keep the unresolved oracle for the SME rather than assert a code not supplied by verified evidence. Files opened: TD-TC-026217.step1.purchase. | copilot |
| 12 | `08256954` | **NEEDS_SME** | TC-026340 | S-01 (COF_EXPIRY_FORMAT) | Segment 100 -> CardDiscretionaryBlockData | `0132` | Clarify the expiry format for stored credentials | ELEM-A-RULE-036 | medium | Worklist main C8: Opened TD-TC-026340.json. The opened request uses stored-credential entry mode 10, not manual entry. The cited MMYY rule is conditional on manually keyed cards and cannot decide the stored-credential layout. | copilot |
| 13 | `88a060ca` | **NEEDS_SME** | TC-026439 | S-02 (TOTALS_AO_BUCKET) | Segment 105 -> AO bucket | `PR  ` | Clarify the AO bucket treatment after the flow | CODE-RULE-053 | medium | Worklist main C9: Opened the flow and its sidecars. The grand-total exclusion of AO is stated, but the rules read do not settle a separate AO bucket after this flow; the arithmetic finding of the same flow is reviewed separately and is not extended to this point. Files opened: TD-TC-026439.step1.aut | copilot |
| 14 | `cd6e679a` | **NEEDS_SME** | TC-026536 | S-06 (TOTALS_NEGATIVE_NET) | Segment 105 -> totals | `count 00001, amount 00000000, grand total 00000000` | BUYPASS-confirmed encoding of a negative amount after the return | CODE-RULE-052 | medium | Worklist main C10: Opened both requests and sidecars. The return reduces the dollar total, but no signed representation of a negative amount is established and the sidecar awaits the device totals. Files opened: TD-TC-026536.step1.return.json, TD-TC-026536.step2.totals.json. | copilot |
| 15 | `c54f661a` | **CONFIRMED** | TC-026217 | I-12 (KB_DECLARED_STAND_IN) | Standard Message Data Segment -> AccountNumber | `5560854192790674` | Replace with the client value declared by the matching sidecar | - | high | Worklist main E1: Opened TD-TC-026217.step1.purchase.json (line 14) and its test_data_meta sidecar; valueSubstitutions declares this exact wireKey and sentValue as awaiting_client_value. The comparison-only finding is awaiting input, not a test-data defect; unrelated format/content findings are not  | copilot |
| 16 | `e4fdc524` | **CONFIRMED** | TC-026228 | I-12 (KB_DECLARED_STAND_IN) | Standard Message Data Segment -> AccountNumber | `5564659267442309` | Replace with the client value declared by the matching sidecar | - | high | Worklist main E2: Opened TD-TC-026228.step1.purchase.json (line 14) and its test_data_meta sidecar; valueSubstitutions declares this exact wireKey and sentValue as awaiting_client_value. The comparison-only finding is awaiting input, not a test-data defect; unrelated format/content findings are not  | copilot |
| 17 | `2d19fb8d` | **NEEDS_SME** | TC-026290 | D-16 (FIELD_12) | Step 2 Segment 100 -> CardDiscretionaryBlockData | `1027 (step 1 keyed MMYY 1027; Table 005=011)` | BUYPASS-confirmed follow-on card data format for ECA TeleCheck Debit Proprietary (if YYMM as for credit, debit and stored value: 2710) | - | medium | Worklist main E3: Opened TD-TC-026290.step1.purchase.json and TD-TC-026290.step2.reversal.json (line 15) with their sidecars. Step 2 is a follow-on of the keyed step 1 (expiry MMYY 1027) and repeats 1027, which read in the storage format YYMM is month 27 - not a valid month. ATL105 states the YYMM f | copilot |
| 18 | `6e3fe254` | **NEEDS_SME** | TC-026228 | C-05 | Segment 100 -> PromptCode -> CardType | `0050 (050 Valero Energy Corporation Proprietary); card type 050 in 611 of 611 test data files with a financial Prompt Co` | The Appendix E-2b card type BUYPASS uses for ECA TeleCheck Debit Proprietary | - | medium | Additional review (not in the worklist): opened TD-TC-026228.step1.purchase.json and counted the card types of the network's test data. This is the ECA TeleCheck Debit Proprietary business requirement (Appendix C authorizer 36 ECA/TeleCheck® Debit Proprietary), but its requests use the card type tha | copilot |
| 19 | `d6bff481` | **REJECTED** | TC-026350 | D-09 (COF_INDICATORS_MISSING) | Step 1 Segment 111 -> Table 056 sub-table 09 | `Table 005=101, 032=08001C, 049=021C; Table 056 not sent` | No Table 056 sub-table 09 for a ECA TeleCheck Debit Proprietary card; the COF indicators 032/08 and 049/02 are sent | - | high | Additional review of easy-read card P3 (COF_INDICATORS_MISSING, not in the worklist): opened TD-TC-026350.step1.purchase.json and its sidecar. The subsequent credential-on-file request already sends Table 032/08=C and Table 049/02=C. The only item the validator misses is Table 056 sub-table 09, the  | copilot |
| 20 | `c20a8ccf` | **CONFIRMED** | TC-026641 | D-09 (TABLE_030_MISSING) | Step 1 Segment 111 -> Table 030 | `tables sent: 005, 031` | Table 030 (10 characters) for the certified terminal | VARINFO-RULE-044 | high | Additional review of easy-read card P4 (TABLE_030_MISSING, not in the worklist): opened TD-TC-026641.json and its sidecar. The step is a credential-on-file transaction (entry mode 10) and sends no Table 030; the negative objective ('Required field Sequence Number sent empty') targets another rule, s | copilot |
| 21 | `f2158c7c` | **REJECTED** | TC-026340 | D-11 (COF_INDICATORS_MISSING) | Step 1 Segment 111 -> Table 056 sub-table 09 | `Table 005=101, 032=08001C, 049=021C; Table 056 not sent` | No Table 056 sub-table 09 for a ECA TeleCheck Debit Proprietary card; the COF indicators 032/08 and 049/02 are sent | - | high | Additional review of easy-read card P8 (COF_INDICATORS_MISSING, not in the worklist): opened TD-TC-026340.json and its sidecar. The subsequent credential-on-file request already sends Table 032/08=C and Table 049/02=C. The only item the validator misses is Table 056 sub-table 09, the MasterCard MIT/ | copilot |
| 22 | `0e27fd98` | **REJECTED** | TC-026244 | D-11 (FIELD_105_13) | Step 2 Segment 105 -> CardLabel | `'PR'` | 'PR' (Section 9.2 category of this flow), as sent | - | high | Additional review of easy-read card P9 (FIELD_105_13, not in the worklist): opened TD-TC-026244.step1.purchase.json, TD-TC-026244.step2.totals.json. The totals request (line 20) uses the 'PR' category and proprietary card transactions, which Section 9.2 groups under 'PR'. The validator expects the C | copilot |

Quoted compendium text (word for word, with the source it was verified in):

- **VARINFO-RULE-196** (compendium p.263; spec pI-88) [result 1]: "TTN unique per Original (Estimated) Auth; identical value on all subsequent txns tied to that original until the IA series completes"
- **VARINFO-RULE-167** (compendium p.262; spec pI-27) [result 2]: "Table 032 sub-table 11 → Reserved"
- **ADDINFO-RULE-058** (compendium p.265; spec pK-30–pK-31) [result 3]: "Table 039 returned only when request had I-049/26"
- **ADDINFO-RULE-061** (compendium p.265; spec pK-33) [result 4]: "Table 045 Applied Special Service (length 001, numeric) returned only if I-049/27 = Y"
- **ATL105 2026-3, PDF p.92** [result 5]: "followed by the 4 digit Expiration Date (Storage format – YYMM)"
- **compendium p.274** [result 6]: "050 Valero Energy Corporation Proprietary"
- **CODE-RULE-052** (compendium p.292; spec p9-8) [result 7]: "Local totals: Purchase +count/+amount; Reversal −count/−amount; Merchandise Return +count/−amount"
- **compendium p.274** [result 8]: "050 Valero Energy Corporation Proprietary"
- **ELEM-A-RULE-036** (compendium p.80; spec p13-32) [result 12]: "Manually keyed card → expiration date MMYY in No. 12"
- **CODE-RULE-053** (compendium p.292; spec p9-8) [result 13]: "Grand total excludes AO, SV1, SV3, SV4, HD"
- **CODE-RULE-052** (compendium p.292; spec p9-8) [result 14]: "Merchandise Return +count/−amount"
- **ATL105 2026-3, PDF p.92** [result 17]: "followed by the 4 digit Expiration Date (Storage format – YYMM)"
- **compendium p.274** [result 18]: "050 Valero Energy Corporation Proprietary"
- **ATL105 2026-3, PDF p.142** [result 19]: "used to indicate category and subcategory data for Cardholder initiated transaction (CIT) and Merchant initiated transactions (MIT) for MasterCard card type"
- **VARINFO-RULE-044** (compendium p.258; spec pI-19) [result 20]: "EMV, internet (mCommerce, eCommerce, In-App) or COF txn → Table 030 present, 10 chars"
- **ATL105 2026-3, PDF p.142** [result 21]: "used to indicate category and subcategory data for Cardholder initiated transaction (CIT) and Merchant initiated transactions (MIT) for MasterCard card type"
- **ATL105 2026-3, PDF p.69** [result 22]: "PR Proprietary"
<!-- ATL105-KB:AI-REVIEW:END -->

<a id="appendix"></a>

## Appendix - run files checked, documents and how this sheet was produced

The run's `MANIFEST.json` lists 1,398 files with their SHA-256; 1,398 of them are in the folder. Files these test cases use:

| File | SHA-256 | Same as MANIFEST.json |
|---|---|---|
| [test_cases/test_cases.jsonl](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl) | `9d98404b25900914…` | yes |
| [test_data/TD-TC-026290.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026290.step1.purchase.json) | `11ee5ace9643107b…` | yes |
| [test_data/TD-TC-026290.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026290.step2.reversal.json) | `52cf3ca0e74cade7…` | yes |
| [test_data/TD-TC-026320.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026320.step1.purchase.json) | `cfc2cff734c3b941…` | yes |
| [test_data/TD-TC-026320.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026320.step2.reversal.json) | `8f6e5e4c7cb1e50e…` | yes |
| [test_data/TD-TC-026228.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026228.step1.purchase.json) | `13c4e7d4a86a0662…` | yes |
| [test_data/TD-TC-026228.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026228.step2.reversal.json) | `bb9bf2e8b3e3f961…` | yes |
| [test_data/TD-TC-026350.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026350.step1.purchase.json) | `347a8a269897e459…` | yes |
| [test_data/TD-TC-026350.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026350.step2.reversal.json) | `0af51fd914a99769…` | yes |
| [test_data/TD-TC-026641.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026641.json) | `6778d2aedc0b5a90…` | yes |
| [test_data/TD-TC-026643.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026643.json) | `563be16d73e9c363…` | yes |
| [test_data/TD-TC-026439.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026439.step1.auth-only.json) | `668715d3b0b7af27…` | yes |
| [test_data/TD-TC-026439.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026439.step2.completion.json) | `077fa7ebbc494d5f…` | yes |
| [test_data/TD-TC-026439.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026439.step3.totals.json) | `4f39047fdc610fc6…` | yes |
| [test_data/TD-TC-026452.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026452.step1.auth-only.json) | `31b95874a8082c81…` | yes |
| [test_data/TD-TC-026452.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026452.step2.completion.json) | `a8257ada30a1ec70…` | yes |
| [test_data/TD-TC-026452.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026452.step3.totals.json) | `f8984799da94d380…` | yes |
| [test_data/TD-TC-026217.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026217.step1.purchase.json) | `be4eafea24f469f8…` | yes |
| [test_data/TD-TC-026217.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026217.step2.reversal.json) | `a17578e29477172a…` | yes |
| [test_data/TD-TC-026244.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026244.step1.purchase.json) | `82dbe3000163c910…` | yes |
| [test_data/TD-TC-026244.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026244.step2.totals.json) | `ed4d468fccfe9042…` | yes |
| [test_data/TD-TC-026248.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026248.json) | `47875fdc38587f81…` | yes |
| [test_data/TD-TC-026340.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026340.json) | `01f38e6c6dbbfa2f…` | yes |
| [test_data/TD-TC-026229.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026229.step1.purchase.json) | `a8de1f0c728afc15…` | yes |
| [test_data/TD-TC-026229.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026229.step2.reversal.json) | `8d8d9666d30b80ac…` | yes |
| [test_data/TD-TC-026509.step1.moto-auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026509.step1.moto-auth-only.json) | `389e624611acb30a…` | yes |
| [test_data/TD-TC-026509.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026509.step2.completion.json) | `be05144c56988a7e…` | yes |
| [test_data/TD-TC-026536.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026536.step1.return.json) | `9a80d26d1264cc38…` | yes |
| [test_data/TD-TC-026536.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026536.step2.totals.json) | `407b1b30028dcd5e…` | yes |

The other 635 test data files of the run were read as well, for the checks across test cases (Sequence Number per terminal, identical requests).

| Document | What it is |
|---|---|
| [Result_MD_Folder/ATL105-TD-Validation-Summary.md](Result_MD_Folder/ATL105-TD-Validation-Summary.md) | Summary: every finding with the ATL105 section, PDF page, printed page and exact text, how to check it by hand and the fix |
| [Result_MD_Folder/TC-026290.md](Result_MD_Folder/TC-026290.md) | BR34_TS3_TC10: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-026320.md](Result_MD_Folder/TC-026320.md) | BR34_TS4_TC10: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-026228.md](Result_MD_Folder/TC-026228.md) | BR34_TS1_TC11: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-026350.md](Result_MD_Folder/TC-026350.md) | BR34_TS5_TC10: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-026641.md](Result_MD_Folder/TC-026641.md) | BR34_TS21_TC1: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-026643.md](Result_MD_Folder/TC-026643.md) | BR34_TS89_TC1: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-026439.md](Result_MD_Folder/TC-026439.md) | BR34_TS9_TC10: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-026452.md](Result_MD_Folder/TC-026452.md) | BR34_TS10_TC9: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-026217.md](Result_MD_Folder/TC-026217.md) | BR34_TS1_TC1: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-026244.md](Result_MD_Folder/TC-026244.md) | BR34_TS1_TC26: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-026248.md](Result_MD_Folder/TC-026248.md) | BR34_TS1_TC29: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-026340.md](Result_MD_Folder/TC-026340.md) | BR34_TS5_TC1: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-026229.md](Result_MD_Folder/TC-026229.md) | BR34_TS1_TC12: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-026509.md](Result_MD_Folder/TC-026509.md) | BR34_TS15_TC2: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-026536.md](Result_MD_Folder/TC-026536.md) | BR34_TS17_TC8: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Manual Validation/TC-026290-Manual-Validation.md](Manual%20Validation/TC-026290-Manual-Validation.md) | BR34_TS3_TC10: step-by-step manual validation guide with the ATL105 extracts |
| [Manual Validation/TC-026320-Manual-Validation.md](Manual%20Validation/TC-026320-Manual-Validation.md) | BR34_TS4_TC10: step-by-step manual validation guide with the ATL105 extracts |
| [Manual Validation/TC-026228-Manual-Validation.md](Manual%20Validation/TC-026228-Manual-Validation.md) | BR34_TS1_TC11: step-by-step manual validation guide with the ATL105 extracts |
| [Manual Validation/TC-026350-Manual-Validation.md](Manual%20Validation/TC-026350-Manual-Validation.md) | BR34_TS5_TC10: step-by-step manual validation guide with the ATL105 extracts |
| [Manual Validation/TC-026641-Manual-Validation.md](Manual%20Validation/TC-026641-Manual-Validation.md) | BR34_TS21_TC1: step-by-step manual validation guide with the ATL105 extracts |

Produced with (from `core-auth-ai-validation-framework/regression-artifact-validator`): `python knowledge_base/atl105_kb.py validate-run --run C:\Users\F5QGZOJ\Downloads\65_BR_dump_27_11\eca_telecheck_debit_proprietary --out "C:\Users\F5QGZOJ\OneDrive - Fiserv Corp\Desktop\TestAISol\core-auth-ai-validation-framework\regression-artifact-validator\65_BR_dump_27_11_output\eca_telecheck_debit_proprietary" --label 65BR-27-11 --compare-to mastercard_Credit_27_11_24:main:20261127-171107-62a3bc --sheet ECA_TeleCheck_Debit_Proprietary_Defect_Demo_Sheet.md`. The validator ran on all 373 test cases of the run; this sheet covers the test cases above.

