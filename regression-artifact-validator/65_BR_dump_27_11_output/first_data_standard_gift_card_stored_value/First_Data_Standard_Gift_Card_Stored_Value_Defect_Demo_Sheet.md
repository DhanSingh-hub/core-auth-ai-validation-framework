# First Data Standard Gift Card Stored Value run 65BR-27-11: defect demo sheet for the BA review

> <!-- ATL105-KB:EASY-READ --> **Easier to read:** [First_Data_Standard_Gift_Card_Stored_Value_Defect_Sheet_Easy_Read.md](First_Data_Standard_Gift_Card_Stored_Value_Defect_Sheet_Easy_Read.md) lists only the defects, each with one example test case - test data, where the issue is, actual and expected value, what is wrong, and the ATL105 2026-3 PDF page to check it by hand. This sheet keeps the full technical detail.

## Purpose and scope

This sheet validates the AI-generated run `.tmp_first_data_standard_gift_card_stored_value` (main run, 542 test cases) with the ATL105 validator and the ATL105 v2026-5 knowledge base. It shows what changed since the previous recorded run, every defect the validator finds with all affected test cases, and the actual and expected test data of representative test cases. Every finding was produced by the ATL105 validator from the test case definitions and their test data files, every ATL105 text quoted here was found word for word on its PDF page, and every compendium rule cited was checked against the knowledge base.

| Item | Value |
|---|---|
| Run | [.tmp_first_data_standard_gift_card_stored_value](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/) - MasterCard Credit run of 27 Nov 2026, build `atl105-full-generated-e3f92035b0` (only this run was used; its files were checked against the run's own MANIFEST.json - see the appendix) |
| Specification | BUYPASS Platform ATL105 Message Format Specifications, release 2026-4 (October 09, 2026) - the attached `BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-4 (1).pdf` |
| Test cases | [TC-036710](#tc-036710), [TC-036726](#tc-036726), [TC-036643](#tc-036643), [TC-036742](#tc-036742), [TC-037267](#tc-037267), [TC-037276](#tc-037276), [TC-036655](#tc-036655), [TC-036672](#tc-036672), [TC-036888](#tc-036888), [TC-036642](#tc-036642), [TC-036741](#tc-036741), [TC-036802](#tc-036802), [TC-037277](#tc-037277), [TC-036787](#tc-036787), [TC-036801](#tc-036801), [TC-037056](#tc-037056) |
| AI result | FAIL 16 |
| Readiness | 16 `pending_sme` |

- **TC** = test case: what the test says it will exercise (`test_cases.jsonl`, one test case per line).
- **TD** = test data: the request prepared for transmission to the host (`test_data/TD-TC-....json`).
- **DS** = data segment (Segment 100, 111, ...); **on the wire** = actually included in the transmitted request.
- **Element** = ATL105 data element (Chapter 13); **Table** = Variable Information table in Segment 111 (Appendix I).
- **FAIL** = must be fixed; **BLOCKED** = cannot run until a client or run-time value is supplied; **REVIEW** = to correct or to confirm with BUYPASS.

These are composition defects in the delivered test cases and test data, found by reading them against ATL105 - not observed production failures. No host transactions were executed for this review.

## What changed since the 27-11 run

The same validator (same ATL105 rules) was run on the 27-11 run (`mastercard_Credit_27_11_24`, 839 test cases, 1,440 test data files: FAIL 34 · BLOCKED 804 · REVIEW 1) and on this run (542 test cases, 905 test data files: FAIL 541 · REVIEW 1), so the counts below can be compared. Both runs are recorded in the ATL105 knowledge base (run keys `mastercard_Credit_27_11_24:main:20261127-171107-62a3bc` and `.tmp_first_data_standard_gift_card_stored_value:main:20261130-165657-ffad41`). A regenerated run changes test case ids, names and scenario numbers, so the defects are compared by kind.

### Defects the BA logged in earlier runs

| Logged defect | Defect id | What this run does | Status |
|---|---|---|---|
| BA review 19-11-2026 (GST) - Tax Type 1 = GST claimed but not sent (logged on the 16-11 run; still open in the 20-11 run, now on Purchase/Capture) | C-10 | no C-10 for 'Tax Type 1 = GST' in this run | **Not found in this run** - confirm it is fixed |
| BA review 16/19-11-2026 (Table 048 not sent, AI-team register N17-01) - Table 048 MasterCard Authentication Data claimed but not sent; fixed in the 20-11 run (now sent) | C-10 | no C-10 for 'Table 048' in this run | **Not found in this run** - confirm it is fixed |
| BA review 16/19-11-2026 (Table 048) - now sent, scope to confirm - Table 048 is now sent, but on POS purchases; ATL105 applies it to e-commerce 3-D Secure - confirm with BUYPASS | C-12 | no C-12 in this run | **Not found in this run** - confirm it is fixed |
| BA review 19-11-2026 (AVS Table 003 missing) - AVS information expected but no Table 003 sent; fixed in the 20-11 run (Table 003 waits for the client's AVS card data) | C-11 | no C-11 in this run | **Not found in this run** - confirm it is fixed |
| AI-team register N17-03 (Approval Number on an original Authorization Only) - Approval Number sent on an original Authorization Only; fixed in the 20-11 run | D-02 | no D-02 in this run | **Not found in this run** - confirm it is fixed |
| BA review 19-11-2026 (Segment 108) - Negative test premise not in ATL105 (Segment 108 left out although not required, TC-038607); that test is gone in 20-11, the defect type remains | C-02 | 1 test case(s) still have C-02 | **Still open** |
| BA review 19-11-2026 (AVS Table 003 missing) - fixed: Table 003 now waits for client data - AVS tests now carry Table 003 in Segment 111 with the client's AVS data still to supply; the tests are correctly not ready | I-03 | no I-03 for 'Table 003' in this run | **Not found in this run** - confirm it is fixed |

### Every defect kind - 27-11 run against this run (test cases with the finding)

| Id | Defect | Kind | 27-11 (839 TCs) | this run (542 TCs) | Change |
|---|---|---|---:|---:|---|
| D-01 | Totals Request: card bucket count/amount does not match the transactions of the flow | Test data defect | 28 | 32 | more |
| D-09 | A negative test breaks more than the one rule it is meant to break | Test data defect | 3 | 125 | more |
| D-11 | Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator) | Test data defect | 11 | 416 | more |
| D-13 | Card read from the chip / stripe, but Card Discretionary Block Data holds only an MMYY expiry instead of the Track 2 data after the '=' | Test data defect | 4 | 0 | **fixed** |
| D-15 | Positive boundary test: the value is not at the documented limit or is not a valid value | Test data defect | 0 | 1 | **new** |
| D-16 | Follow-on step sends the keyed card's MMYY expiry instead of YYMM | Test data defect | 0 | 59 | **new** |
| C-02 | Negative test premise contradicts ATL105 (the rule it claims to break does not exist) | Test case defect | 0 | 1 | **new** |
| C-04 | Expected Response Code not stated for a step, or several codes accepted | Test case issue to correct | 299 | 209 | fewer |
| Q-02 | Quote is on a different page than cited | Citation issue | 1 | 0 | **fixed** |
| Q-03 | Quote is not word-for-word | Citation issue | 44 | 36 | fewer |
| Q-04 | Citation or device checkpoint from an unrelated section or document | Citation issue | 51 | 1 | fewer |
| I-01 | Terminal Identifier is a generated placeholder | Awaiting client input / run-time value | 838 | 539 | fewer |
| I-04 | EMV chip data is generated, not from a card / simulator | Awaiting client input / run-time value | 243 | 143 | fewer |
| I-05 | Totals Request device versions are generated placeholders | Awaiting client input / run-time value | 74 | 86 | more |
| I-12 | Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value) | Awaiting client input / run-time value | 102 | 540 | more |
| C-07 | 'Different terminal' negative uses a generated terminal that is not set up at BUYPASS | To confirm with BUYPASS / SME | 49 | 35 | fewer |
| S-01 | Expiry format for stored credentials (entry mode 10) not stated | To confirm with BUYPASS / SME | 95 | 58 | fewer |
| S-02 | Totals: Authorization Only (AO) bucket after the flow | To confirm with BUYPASS / SME | 10 | 8 | fewer |
| S-05 | Other points to confirm | To confirm with BUYPASS / SME | 86 | 22 | fewer |
| S-06 | Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts | To confirm with BUYPASS / SME | 8 | 8 | same |

New in this run: **D-16**, **C-02**, **D-15**. Gone: D-13, Q-02.

### Declared stand-in values

This run declares its run-time links and client values in `test_data_meta/<file>.meta.json` (`valueSubstitutions`), as its DELIVERY_CONTRACT.md describes: the test data carries a format-valid stand-in and the sidecar names what replaces it. 1,641 findings of checks that only compare the declared stand-in with the test case's placeholder (or with the original step) are reported as I-11 (run-time link) or I-12 (client value) - awaiting values, not defects (decision recorded in the knowledge base); each keeps the validator's own text. 74 findings on declared fields are kept as they are, because their check (format, presence, structure or test design) does not depend on the substituted value. The AI review checks one example of each kind ([ATL105_AI_Review_Worklist.md](ATL105_AI_Review_Worklist.md), part E).

| Validator finding | Rule | Declared as | Reported as | Findings |
|---|---|---|---|---:|
| D-06 | `X_TD_DIFFERS_FROM_TC` | awaiting_client_value | I-12 | 1,141 |
| D-09 | `X_TD_DIFFERS_FROM_TC` | awaiting_client_value | I-12 | 500 |
| D-16 | `FIELD_12` | awaiting_client_value | D-16 (kept) | 73 |
| D-15 | `X_BOUNDARY_NOT_AT_LIMIT` | awaiting_client_value | D-15 (kept) | 1 |

## Defects in this sheet

**In the run** = test cases of the whole run (542) with the defect; **shown** = test cases of this sheet. Each defect section lists every affected test case of the run.

| Defect | In the run | Shown | Kind | Defect id | Priority |
|---|---:|---:|---|---|---|
| [1. Follow-on steps send the keyed card's expiry as MMYY instead of YYMM](#d1) | 59 | 3 | Test data defect | D-16 (new in this run (0 test cases in 27-11)) | High |
| [2. Other negative tests that break a second rule besides the one under test](#d2) | 125 | 8 | Test data defect | D-09 (also in 27-11 (3 test cases)) | High |
| [3. Totals Request does not match the transactions of the flow](#d3) | 32 | 4 | Test data defect | D-01 (also in 27-11 (28 test cases)) | High |
| [4. Negative tests whose premise is not in ATL105 - the expected decline is not justified](#d4) | 1 | 1 | Test case defect | C-02 (BA review 19-11-2026 (Segment 108); new in this run (0 test cases in 27-11)) | High |
| [5. The Terminal Identifier is a generated placeholder, yet the test cases are marked ready](#d5) | 539 | 15 | Awaiting client input / run-time value | I-01 (also in 27-11 (838 test cases)) | High |
| [6. Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)](#d6) | 416 | 8 | Test data defect | D-11 (also in 27-11 (11 test cases)) | High |
| [7. Positive boundary test: the value is not at the documented limit or is not a valid value](#d7) | 1 | 1 | Test data defect | D-15 (new in this run (0 test cases in 27-11)) | High |
| [8. 'Different terminal' negative tests use a terminal BUYPASS does not know](#d8) | 35 | 1 | To confirm with BUYPASS / SME | C-07 (also in 27-11 (49 test cases)) | Medium |
| [9. EMV chip data is generated, not captured from a card or simulator](#d9) | 143 | 10 | Awaiting client input / run-time value | I-04 (also in 27-11 (243 test cases)) | Medium |
| [10. Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value)](#d10) | 540 | 15 | Awaiting client input / run-time value | I-12 (also in 27-11 (102 test cases)) | Medium |
| [11. Expiry format for stored credentials (entry mode 10) not stated](#d11) | 58 | 3 | To confirm with BUYPASS / SME | S-01 (also in 27-11 (95 test cases)) | Medium |
| [12. Expected Response Code not stated for a step, or several codes accepted](#d12) | 209 | 3 | Test case issue to correct | C-04 (also in 27-11 (299 test cases)) | Medium |
| [13. Totals Request device versions are generated placeholders](#d13) | 86 | 5 | Awaiting client input / run-time value | I-05 (also in 27-11 (74 test cases)) | Medium |
| [14. Other points to confirm](#d14) | 22 | 2 | To confirm with BUYPASS / SME | S-05 (also in 27-11 (76 test cases)) | Medium |
| [15. Totals: Authorization Only (AO) bucket after the flow](#d15) | 8 | 1 | To confirm with BUYPASS / SME | S-02 (also in 27-11 (10 test cases)) | Medium |
| [16. Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts](#d16) | 8 | 1 | To confirm with BUYPASS / SME | S-06 (also in 27-11 (8 test cases)) | Medium |
| [17. ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context](#d17) | 37 | 3 | Citation issue | Q-03 (also in 27-11 (95 test cases)) | Low |

<a id="d1"></a>

## Defect 1: Follow-on steps send the keyed card's expiry as MMYY instead of YYMM

**Priority:** High · **Kind:** Test data defect · **Test cases:** 3 shown (59 in the run) · **Defect id:** D-16 (new in this run (0 test cases in 27-11))

<details><summary>All 59 test cases of the run with this defect (click to expand)</summary>

[TC-036710](#tc-036710), [TC-036711](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L66), [TC-036712](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L67), [TC-036713](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L68), [TC-036715](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L70), [TC-036716](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L71), [TC-036717](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L72), [TC-036718](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L73), [TC-036719](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L74), [TC-036720](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L75), [TC-036721](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L76), [TC-036722](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L77), [TC-036726](#tc-036726), [TC-036727](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L81), [TC-036728](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L82), [TC-036729](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L83), [TC-036731](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L85), [TC-036732](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L86), [TC-036733](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L87), [TC-036734](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L88), [TC-036735](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L89), [TC-036736](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L90), [TC-036737](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L91), [TC-036738](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L92), [TC-036742](#tc-036742), [TC-036743](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L96), [TC-036744](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L97), [TC-036745](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L98), [TC-036747](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L100), [TC-036748](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L101), [TC-036749](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L102), [TC-036750](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L103), [TC-036751](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L104), [TC-036752](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L105), [TC-036753](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L106), [TC-036754](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L107), [TC-036934](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L271), [TC-036935](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L272), [TC-036940](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L276), [TC-036942](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L278), [TC-036943](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L279), [TC-036946](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L282), [TC-036947](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L283), [TC-036967](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L299), [TC-036968](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L300), [TC-036973](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L304), [TC-036975](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L306), [TC-036976](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L307), [TC-036979](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L310), [TC-036980](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L311), [TC-037000](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L327), [TC-037001](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L328), [TC-037005](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L332), [TC-037007](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L334), [TC-037008](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L335), [TC-037011](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L338), [TC-037012](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L339), [TC-037230](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L503), [TC-037232](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L505)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-036710](#tc-036710) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L65)) | `pending_sme` | BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-036710.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036710.step1.purchase.json), [TD-TC-036710.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036710.step2.reversal.json) |
| [TC-036726](#tc-036726) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L80)) | `pending_sme` | BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-036726.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036726.step1.purchase.json), [TD-TC-036726.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036726.step2.reversal.json) |
| [TC-036742](#tc-036742) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L95)) | `pending_sme` | BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-036742.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036742.step1.purchase.json), [TD-TC-036742.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036742.step2.reversal.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-036710 | 2 | [TD-TC-036710.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036710.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `0632` | Card Discretionary Block Data is not valid |
| TC-036726 | 2 | [TD-TC-036726.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036726.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `0129` | Card Discretionary Block Data is not valid |
| TC-036742 | 2 | [TD-TC-036742.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036742.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `0827` | Card Discretionary Block Data is not valid |

### Expected behavior

- `CardDiscretionaryBlockData` = `3206` - the expiry as YYMM (the original's MMYY `0632` with month and year swapped), as every follow-on transaction sends it.

### Why this is a defect

- Note: test_data_meta/TD-TC-036710.step2.reversal.meta.json declares CardDiscretionaryBlockData as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '0632' (June 2032). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '3206'; the file repeats '0632', which read as YYMM is month '32' - not a valid month.
- Note: test_data_meta/TD-TC-036726.step2.reversal.meta.json declares CardDiscretionaryBlockData as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '0129' (January 2029). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '2901'; the file repeats '0129', which read as YYMM is month '29' - not a valid month.
- Note: test_data_meta/TD-TC-036742.step2.reversal.meta.json declares CardDiscretionaryBlockData as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '0827' (August 2027). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '2708'; the file repeats '0827', which read as YYMM is month '27' - not a valid month.

**BA explanation:** "A reversal, time-out reversal, cancellation or void is built from the card data stored with the original transaction, and ATL105 sends that card data as Account Number = YYMM. These follow-on steps copy the keyed MMYY expiry of the original (for example 0131 = January 2031), which read as YYMM is month 31. The follow-on can be rejected or not matched for a reason the test does not intend."

### Acceptance criteria

- Every follow-on step of a keyed original (Table 005 entry mode 01) sends the expiry as YYMM: month and year of the original's MMYY swapped (0131 -> 3101).
- The Segment 100 length does not change (4 characters either way).
- A regression check compares the follow-on expiry with the original's MMYY.

**Specification reference (ATL105, word for word):**

- Section 10.1.8.2 Track Support Requirements, PDF p.94 (printed 10-15): "The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date (Storage format – YYMM)." ([ATL105 text line 4564](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L4564))
- Section 10.1.1.2 Track Support, PDF p.81 (printed 10-2): "All follow-up transactions should use truncated Track 2 or truncated Track 2 facsimile." ([ATL105 text line 4062](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L4062))

**Test data excerpt - [TC-036710](#tc-036710), step 2, `TD-TC-036710.step2.reversal.json` (selected fields, actual then expected):**

```jsonc
// actual - line 15
"CardDiscretionaryBlockData": "0632",
// expected
"CardDiscretionaryBlockData": "3206",  // INFO: the wire message sends AccountNumber '=' this value: 5560962461667307=0632; D-16: expiry as YYMM - the original's MMYY 0632 with month and year swapped (follow-on transaction, Section 10.1.8.2); I-12: Client to supply the value; recalculate the segment length when it is filled in.
```

<a id="d2"></a>

## Defect 2: Other negative tests that break a second rule besides the one under test

**Priority:** High · **Kind:** Test data defect · **Test cases:** 8 shown (125 in the run) · **Defect id:** D-09 (also in 27-11 (3 test cases))

<details><summary>All 125 test cases of the run with this defect (click to expand)</summary>

[TC-036643](#tc-036643), [TC-036644](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L3), [TC-036645](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L4), [TC-036646](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L5), [TC-036650](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L9), [TC-036651](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L10), [TC-036660](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L18), [TC-036661](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L19), [TC-036662](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L20), [TC-036663](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L21), [TC-036667](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L25), [TC-036668](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L26), [TC-036678](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L35), [TC-036679](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L36), [TC-036680](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L37), [TC-036681](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L38), [TC-036685](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L42), [TC-036686](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L43), [TC-036694](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L50), [TC-036695](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L51), [TC-036696](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L52), [TC-036697](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L53), [TC-036701](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L57), [TC-036702](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L58), [TC-036710](#tc-036710), [TC-036711](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L66), [TC-036712](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L67), [TC-036713](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L68), [TC-036717](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L72), [TC-036718](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L73), [TC-036726](#tc-036726), [TC-036727](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L81), [TC-036728](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L82), [TC-036729](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L83), [TC-036733](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L87), [TC-036734](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L88), [TC-036742](#tc-036742), [TC-036743](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L96), [TC-036744](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L97), [TC-036745](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L98), [TC-036749](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L102), [TC-036750](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L103), [TC-036758](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L110), [TC-036759](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L111), [TC-036760](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L112), [TC-036761](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L113), [TC-036765](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L117), [TC-036766](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L118), [TC-036785](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L136), [TC-036786](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L137), [TC-036787](#tc-036787), [TC-036788](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L139), [TC-036799](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L150), [TC-036807](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L158), [TC-036824](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L174), [TC-036825](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L175), [TC-036826](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L176), [TC-036827](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L177), [TC-036839](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L189), [TC-036845](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L195), [TC-036863](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L210), [TC-036864](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L211), [TC-036865](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L212), [TC-036866](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L213), [TC-036875](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L221), [TC-036880](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L226), [TC-036887](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L231), [TC-036888](#tc-036888), [TC-036901](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L243), [TC-036902](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L244), [TC-036903](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L245), [TC-036904](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L246), [TC-036913](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L254), [TC-036918](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L259), [TC-036934](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L271), [TC-036935](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L272), [TC-036936](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L273), [TC-036937](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L274), [TC-036946](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L282), [TC-036951](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L287), [TC-036967](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L299), [TC-036968](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L300), [TC-036969](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L301), [TC-036970](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L302), [TC-036979](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L310), [TC-036984](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L315), [TC-037000](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L327), [TC-037001](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L328), [TC-037002](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L329), [TC-037003](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L330), [TC-037011](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L338), [TC-037015](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L342), [TC-037033](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L355), [TC-037034](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L356), [TC-037035](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L357), [TC-037036](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L358), [TC-037045](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L366), [TC-037050](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L371), [TC-037110](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L412), [TC-037111](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L413), [TC-037130](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L426), [TC-037131](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L427), [TC-037150](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L440), [TC-037151](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L441), [TC-037170](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L454), [TC-037171](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L455), [TC-037190](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L468), [TC-037191](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L469), [TC-037222](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L495), [TC-037224](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L497), [TC-037226](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L499), [TC-037228](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L501), [TC-037230](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L503), [TC-037232](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L505), [TC-037234](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L507), [TC-037265](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L531), [TC-037266](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L532), [TC-037267](#tc-037267), [TC-037268](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L534), [TC-037269](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L535), [TC-037270](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L536), [TC-037272](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L537), [TC-037273](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L538), [TC-037275](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L540), [TC-037276](#tc-037276)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-036710](#tc-036710) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L65)) | `pending_sme` | BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-036710.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036710.step1.purchase.json), [TD-TC-036710.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036710.step2.reversal.json) |
| [TC-036726](#tc-036726) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L80)) | `pending_sme` | BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-036726.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036726.step1.purchase.json), [TD-TC-036726.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036726.step2.reversal.json) |
| [TC-036643](#tc-036643) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L2)) | `pending_sme` | BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-036643.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036643.step1.purchase.json), [TD-TC-036643.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036643.step2.reversal.json) |
| [TC-036742](#tc-036742) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L95)) | `pending_sme` | BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-036742.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036742.step1.purchase.json), [TD-TC-036742.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036742.step2.reversal.json) |
| [TC-037267](#tc-037267) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L533)) | `pending_sme` | BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Credential on File Recharge Card Required field Terminal Identifier omitted → declined | Required field Terminal Identifier omitted | [TD-TC-037267.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-037267.json) |
| [TC-037276](#tc-037276) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L541)) | `pending_sme` | BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS EMV Contactless Chip Balance Inquiry Account Number one byte over its documented maximum length (24) → declined | Account Number one byte over its documented maximum length (24) | [TD-TC-037276.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-037276.json) |
| [TC-036888](#tc-036888) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L232)) | `pending_sme` | BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm) | Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 First Data Standard Gift Card Stored Value card (transaction not supported) -> declined | [TD-TC-036888.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036888.json) |
| [TC-036787](#tc-036787) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L138)) | `pending_sme` | BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) | Single rule broken: Authorization Only -> Purchase/Capture with Sequence Number not matching the original -> declined | [TD-TC-036787.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036787.step1.auth-only.json), [TD-TC-036787.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036787.step2.completion.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-036710 | 1 | [TD-TC-036710.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036710.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | `0078` | Prompt Code is not valid |
| TC-036710 | 2 | [TD-TC-036710.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036710.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | `8078` | Prompt Code is not valid |
| TC-036726 | 1 | [TD-TC-036726.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036726.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | `0078` | Prompt Code is not valid |
| TC-036726 | 2 | [TD-TC-036726.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036726.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | `8078` | Prompt Code is not valid |
| TC-036643 | 1 | [TD-TC-036643.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036643.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | `0078` | Prompt Code is not valid |
| TC-036643 | 2 | [TD-TC-036643.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036643.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | `8078` | Prompt Code is not valid |
| TC-036742 | 1 | [TD-TC-036742.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036742.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | `0078` | Prompt Code is not valid |
| TC-036742 | 1 | [TD-TC-036742.step1.purchase.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036742.step1.purchase.json#L27) → `Variable Information Data Segment` | `tables sent: 005, 031, 030, 032, 049` | The Credential on File indicators are missing |
| TC-036742 | 2 | [TD-TC-036742.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036742.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | `8078` | Prompt Code is not valid |
| TC-036742 | 2 | [TD-TC-036742.step2.reversal.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036742.step2.reversal.json#L27) → `Variable Information Data Segment` | `tables sent: 005, 031, 030, 032, 049` | The Credential on File indicators are missing |
| TC-037267 | 1 | [TD-TC-037267.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-037267.json#L10) → `Standard Message Data Segment → PromptCode` | `Q078` | Prompt Code is not valid |
| TC-037267 | 1 | [TD-TC-037267.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-037267.json#L27) → `Variable Information Data Segment` | `tables sent: 005, 031` | Table 030 (POS Condition Code) is missing |
| TC-037267 | 1 | [TD-TC-037267.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-037267.json#L27) → `Variable Information Data Segment` | `tables sent: 005, 031` | The Credential on File indicators are missing |
| TC-037276 | 1 | [TD-TC-037276.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-037276.json#L10) → `Standard Message Data Segment → PromptCode` | `E078` | Prompt Code is not valid |
| TC-037276 | 1 | [TD-TC-037276.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-037276.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `(empty)` | The card data is empty (Card Discretionary Block Data) |
| TC-036888 | 1 | [TD-TC-036888.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036888.json#L10) → `Standard Message Data Segment → PromptCode` | `C078` | Prompt Code is not valid |
| TC-036787 | 1 | [TD-TC-036787.step1.auth-only.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036787.step1.auth-only.json#L10) → `Standard Message Data Segment → PromptCode` | `3078` | Prompt Code is not valid |
| TC-036787 | 2 | [TD-TC-036787.step2.completion.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036787.step2.completion.json#L10) → `Standard Message Data Segment → PromptCode` | `0078` | Prompt Code is not valid |

### Expected behavior

- A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E.
- A value that meets: Transaction Type '8' = Purchase reversal; Card Type '078' = see Appendix E.
- Add Table 056 sub-table 09 (MasterCard MIT/CIT category).
- A value that meets: Transaction Type 'Q' = Recharge Card; Card Type '078' = see Appendix E.
- Add Table 030 (10 digits, values from Appendix Q) for the certified terminal.
- Add Table 032 sub-table 08 = 'C' (Credential on File); Table 049 sub-table 02 (Transaction Initiation Indicator 'C' or 'M'); Table 056 sub-table 09 (MasterCard MIT/CIT category).
- A value that meets: Transaction Type 'E' = Balance Inquiry; Card Type '078' = see Appendix E.
- Fill in the data read from the card (entry mode 07 = contactless chip read) from the client's MasterCard Credit test card. Until the card profile is supplied, keep the test case blocked and write an explicit placeholder instead of an empty field.
- A value that meets: Transaction Type 'C' = Mail/Phone Reversal; Card Type '078' = see Appendix E.
- A value that meets: Transaction Type '3' = POS Authorization Only; Card Type '078' = see Appendix E.

### Why this is a defect

- '0078' has Card Type '078', not 020 (Credit).
- Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category).
- 'Q078' has Transaction Type 'Q', which does not fit a purchase step (expected 0 or 4); has Card Type '078', not 020 (Credit).
- This step is a Credential on File transaction. Table 030 identifies the device class, presentation data, security condition and terminal type, and ATL105 requires it for all EMV and all Credential on File transactions.
- Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 032 sub-table 08 = 'C' (Credential on File); Table 049 sub-table 02 (Transaction Initiation Indicator 'C' or 'M'); Table 056 sub-table 09 (MasterCard MIT/CIT category).
- This balance inquiry must carry the data read from the card (entry mode 07 = contactless chip read), but Card Discretionary Block Data is empty, so BUYPASS cannot identify the card. The Card Discretionary Block Data is marked as an omitted conditional field, although it is needed here.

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
- Appendix I. Variable Information Data Layouts - POS Condition Code (Table 030), PDF p.568 (printed Appendix I-19): "Required for all EMV transactions, all internet based transactions (Ex: Mobile Commerce, ecommerce and In App), and all Credential on File transactions." ([ATL105 text line 30379](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L30379))
- Appendix G. Valid Transaction Type Codes, PDF p.546 (printed Appendix G-2): "E Balance Inquiry Balance Inquiry—Credit, EBT cash benefits and stored value card" ([ATL105 text line 29440](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L29440))
- Element 2 Account Number (Chapter 13), PDF p.364 (printed 13-24): "a variable length (up to 24 alphanumeric bytes) Account Number" ([ATL105 text line 21375](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L21375))
- Element 12 Card Discretionary Block Data (Chapter 13), PDF p.371 (printed 13-31): "If the Account Number is obtained from a Track 2 card reader, instead of being manually keyed, the Account Number and Card Discretionary Block Data should consist of all data read from the card between, but not including, the Start Sentinel and End Sentinel." ([ATL105 text line 21708](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L21708))
- Element 12 Card Discretionary Block Data (Chapter 13), PDF p.371 (printed 13-31): "Account Number is considered the data before the = character, and Card Discretionary Block Data is considered the data after the = character." ([ATL105 text line 21712](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L21712))
- Appendix G. Valid Transaction Type Codes, PDF p.546 (printed Appendix G-2): "C Mail/Phone Reversal Mail/Telephone reversal/void" ([ATL105 text line 29437](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L29437))
- Appendix G. Valid Transaction Type Codes, PDF p.545 (printed Appendix G-1): "3 POS Authorization Only Point-of-sale authorization only (no draft capture)" ([ATL105 text line 29411](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L29411))

**Test data excerpt - [TC-036710](#tc-036710), step 1, `TD-TC-036710.step1.purchase.json` (selected fields, actual then expected):**

```jsonc
// actual - line 10
"PromptCode": {
// expected
"PromptCode": {  // D-09: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E.
```

<a id="d3"></a>

## Defect 3: Totals Request does not match the transactions of the flow

**Priority:** High · **Kind:** Test data defect · **Test cases:** 4 shown (32 in the run) · **Defect id:** D-01 (also in 27-11 (28 test cases))

<details><summary>All 32 test cases of the run with this defect (click to expand)</summary>

[TC-036655](#tc-036655), [TC-036656](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L15), [TC-036672](#tc-036672), [TC-036673](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L31), [TC-036690](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L47), [TC-036691](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L48), [TC-036706](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L62), [TC-036707](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L63), [TC-036722](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L77), [TC-036723](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L78), [TC-036738](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L92), [TC-036739](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L93), [TC-036754](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L107), [TC-036755](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L108), [TC-036770](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L122), [TC-036771](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L123), [TC-036801](#tc-036801), [TC-036802](#tc-036802), [TC-036841](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L191), [TC-036842](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L192), [TC-036877](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L223), [TC-036878](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L224), [TC-036915](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L256), [TC-036916](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L257), [TC-036948](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L284), [TC-036949](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L285), [TC-036981](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L312), [TC-036982](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L313), [TC-037013](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L340), [TC-037014](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L341), [TC-037047](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L368), [TC-037048](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L369)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-036655](#tc-036655) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L14)) | `pending_sme` | BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture -> Purchase Reversal -> Totals Request | [TD-TC-036655.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036655.step1.purchase.json), [TD-TC-036655.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036655.step2.reversal.json), [TD-TC-036655.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036655.step3.totals.json) |
| [TC-036672](#tc-036672) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L30)) | `pending_sme` | BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture -> Purchase Reversal -> Totals Request | [TD-TC-036672.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036672.step1.purchase.json), [TD-TC-036672.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036672.step2.reversal.json), [TD-TC-036672.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036672.step3.totals.json) |
| [TC-036802](#tc-036802) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L153)) | `pending_sme` | BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only, then Totals Request (totals include it) → approved | Running total / state: Authorization Only approved -> Totals Request | [TD-TC-036802.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036802.step1.auth-only.json), [TD-TC-036802.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036802.step2.totals.json) |
| [TC-036801](#tc-036801) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L152)) | `pending_sme` | BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-036801.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036801.step1.auth-only.json), [TD-TC-036801.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036801.step2.completion.json), [TD-TC-036801.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036801.step3.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-036655 | 3 | [TD-TC-036655.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036655.step3.totals.json#L5) → `Totals Data Segment` | `count 00001, amount 00000000, grand total 00000000` | The totals do not match the transactions of the flow |
| TC-036672 | 3 | [TD-TC-036672.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036672.step3.totals.json#L5) → `Totals Data Segment` | `count 00001, amount 00000000, grand total 00000000` | The totals do not match the transactions of the flow |
| TC-036802 | 2 | [TD-TC-036802.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036802.step2.totals.json#L5) → `Totals Data Segment` | `count 00001, amount 00001500, grand total 00000000` | The totals do not match the transactions of the flow |
| TC-036801 | 3 | [TD-TC-036801.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036801.step3.totals.json#L5) → `Totals Data Segment` | `count 00001, amount 00000000, grand total 00000000` | The totals do not match the transactions of the flow |

### Expected behavior

- Leave out the CC bucket and send Grand Total 00000000
- Leave out the AO bucket and send Grand Total 00000000
- Count 00001, amount 00001500, grand total 00001500

### Why this is a defect

- Section 9.2 counts each approved transaction into its card bucket: step 1 purchase $15.00: count +1, amount +$15.00; step 2 reversal $15.00: count -1, amount -$15.00. The CC bucket nets to count 0 and amount 0 (so it is not sent at all), but the file has count 00001 and amount 00000000.
- Section 9.2 counts each approved transaction into its card bucket: step 1 auth only $15.00: Authorization Only - AO bucket, not in the grand total. The AO bucket nets to count 0 and amount 0 (so it is not sent at all), but the file has count 00001 and amount 00001500.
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

**Test data excerpt - [TC-036655](#tc-036655), step 3, `TD-TC-036655.step3.totals.json` (selected fields, actual then expected):**

```jsonc
// actual - line 5
"Totals Data Segment": {
// expected
"Totals Data Segment": {  // I-05: Use the versions of the certified device that runs the test.; D-01: Leave out the CC bucket and send Grand Total 00000000
```

<a id="d4"></a>

## Defect 4: Negative tests whose premise is not in ATL105 - the expected decline is not justified

**Priority:** High · **Kind:** Test case defect · **Test cases:** 1 shown (1 in the run) · **Defect id:** C-02 (BA review 19-11-2026 (Segment 108); new in this run (0 test cases in 27-11))

<details><summary>All 1 test cases of the run with this defect (click to expand)</summary>

[TC-036888](#tc-036888)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-036888](#tc-036888) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L232)) | `pending_sme` | BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm) | Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 First Data Standard Gift Card Stored Value card (transaction not supported) -> declined | [TD-TC-036888.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036888.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-036888 | - | test case record [test_cases.jsonl line 232](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L232) → `test_objective` | `test_objective` = `Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 First Data Standard Gift Card Stored Value card (transaction not supported) -> declined`; expected Response Code `1` | The rule this negative test claims to break is not in ATL105 |

### Expected behavior

- Remove or rewrite the test around a rule ATL105 states.

### Why this is a defect

- ATL105 Section 10.1.2 lists Mail/Phone Reversal among the point-of-sale transactions supported for credit card processing.

**BA explanation:** "A negative test must break a rule ATL105 states. These tests send a field ATL105 makes Required whenever its segment is sent (Payment Tender Type in Segment 108, Service Level in Segment 102), call a supported transaction 'not supported' (Mail/Phone Reversal), or leave out a conditional segment that the cited page does not require - and the pages they cite are about something else."

### Acceptance criteria

- Cite the ATL105 rule the test breaks, word for word on the cited page - or remove the test.
- A 'field sent where the spec forbids it' test names the rule that forbids the field; a 'segment omitted' test uses a scenario where ATL105 requires the segment.
- A regression check fails negative tests whose premise is contradicted by Section 11.1 / 12.x.

**Specification reference (ATL105, word for word):**

- Section 10.1.2 Supported Transaction Types, PDF p.83 (printed 10-4): "The following point-of-sale transactions are supported for credit card processing: Purchase/Capture Purchase Reversal Authorization Only Merchandise Return Time-out Reversal Mail/Phone Purchase Mail/Phone Authorization Only Mail/Phone Reversal" ([ATL105 text line 4095](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L4095))

**Test data excerpt - [TC-036888](#tc-036888), step 1, `TD-TC-036888.json` (selected fields, actual then expected):**

```jsonc
// actual - line 2
"Financial Transaction Request": {
// expected
"Financial Transaction Request": {  // C-02: no change to the request - what must change is the test (its premise and the expected decline); see the finding
```

<a id="d5"></a>

## Defect 5: The Terminal Identifier is a generated placeholder, yet the test cases are marked ready

**Priority:** High · **Kind:** Awaiting client input / run-time value · **Test cases:** 15 shown (539 in the run) · **Defect id:** I-01 (also in 27-11 (838 test cases))

<details><summary>All 539 test cases of the run with this defect (click to expand)</summary>

[TC-036642](#tc-036642), [TC-036643](#tc-036643), [TC-036644](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L3), [TC-036645](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L4), [TC-036646](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L5), [TC-036647](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L6), [TC-036648](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L7), [TC-036649](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L8), [TC-036650](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L9), [TC-036651](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L10), [TC-036652](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L11), [TC-036653](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L12), [TC-036654](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L13), [TC-036655](#tc-036655), [TC-036656](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L15), [TC-036657](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L16), [TC-036659](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L17), [TC-036660](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L18), [TC-036661](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L19), [TC-036662](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L20), [TC-036663](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L21), [TC-036664](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L22), [TC-036665](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L23), [TC-036666](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L24), [TC-036667](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L25), [TC-036668](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L26), [TC-036669](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L27), [TC-036670](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L28), [TC-036671](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L29), [TC-036672](#tc-036672), [TC-036673](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L31), [TC-036674](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L32), [TC-036676](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L33), [TC-036677](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L34), [TC-036678](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L35), [TC-036679](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L36), [TC-036680](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L37), [TC-036681](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L38), [TC-036682](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L39), [TC-036683](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L40), [TC-036684](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L41), [TC-036685](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L42), [TC-036686](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L43), [TC-036687](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L44), [TC-036688](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L45), [TC-036689](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L46), [TC-036690](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L47), [TC-036691](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L48), [TC-036693](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L49), [TC-036694](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L50), [TC-036695](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L51), [TC-036696](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L52), [TC-036697](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L53), [TC-036698](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L54), [TC-036699](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L55), [TC-036700](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L56), [TC-036701](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L57), [TC-036702](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L58), [TC-036703](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L59), [TC-036704](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L60), [TC-036705](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L61), [TC-036706](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L62), [TC-036707](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L63), [TC-036709](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L64), [TC-036710](#tc-036710), [TC-036711](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L66), [TC-036712](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L67), [TC-036713](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L68), [TC-036714](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L69), [TC-036715](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L70), [TC-036716](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L71), [TC-036717](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L72), [TC-036718](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L73), [TC-036719](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L74), [TC-036720](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L75), [TC-036721](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L76), [TC-036722](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L77), [TC-036723](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L78), [TC-036725](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L79), [TC-036726](#tc-036726), [TC-036727](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L81), [TC-036728](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L82), [TC-036729](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L83), [TC-036730](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L84), [TC-036731](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L85), [TC-036732](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L86), [TC-036733](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L87), [TC-036734](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L88), [TC-036735](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L89), [TC-036736](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L90), [TC-036737](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L91), [TC-036738](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L92), [TC-036739](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L93), [TC-036741](#tc-036741), [TC-036742](#tc-036742), [TC-036743](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L96), [TC-036744](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L97), [TC-036745](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L98), [TC-036746](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L99), [TC-036747](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L100), [TC-036748](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L101), [TC-036749](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L102), [TC-036750](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L103), [TC-036751](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L104), [TC-036752](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L105), [TC-036753](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L106), [TC-036754](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L107), [TC-036755](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L108), [TC-036757](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L109), [TC-036758](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L110), [TC-036759](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L111), [TC-036760](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L112), [TC-036761](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L113), [TC-036762](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L114), [TC-036763](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L115), [TC-036764](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L116), [TC-036765](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L117), [TC-036766](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L118), [TC-036767](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L119), [TC-036768](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L120), [TC-036769](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L121), [TC-036770](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L122), [TC-036771](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L123), [TC-036773](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L124), [TC-036774](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L125), [TC-036775](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L126), [TC-036776](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L127), [TC-036777](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L128), [TC-036778](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L129), [TC-036779](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L130), [TC-036780](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L131), [TC-036781](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L132), [TC-036782](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L133), [TC-036783](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L134), [TC-036784](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L135), [TC-036785](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L136), [TC-036786](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L137), [TC-036787](#tc-036787), [TC-036788](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L139), [TC-036789](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L140), [TC-036790](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L141), [TC-036791](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L142), [TC-036792](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L143), [TC-036793](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L144), [TC-036794](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L145), [TC-036795](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L146), [TC-036796](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L147), [TC-036797](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L148), [TC-036798](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L149), [TC-036799](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L150), [TC-036800](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L151), [TC-036801](#tc-036801), [TC-036802](#tc-036802), [TC-036803](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L154), [TC-036804](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L155), [TC-036805](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L156), [TC-036806](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L157), [TC-036807](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L158), [TC-036808](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L159), [TC-036809](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L160), [TC-036811](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L161), [TC-036812](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L162), [TC-036813](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L163), [TC-036814](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L164), [TC-036815](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L165), [TC-036816](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L166), [TC-036817](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L167), [TC-036818](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L168), [TC-036819](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L169), [TC-036820](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L170), [TC-036821](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L171), [TC-036822](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L172), [TC-036823](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L173), [TC-036824](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L174), [TC-036825](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L175), [TC-036826](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L176), [TC-036827](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L177), [TC-036828](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L178), [TC-036829](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L179), [TC-036830](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L180), [TC-036831](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L181), [TC-036832](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L182), [TC-036833](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L183), [TC-036834](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L184), [TC-036835](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L185), [TC-036836](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L186), [TC-036837](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L187), [TC-036838](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L188), [TC-036839](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L189), [TC-036840](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L190), [TC-036841](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L191), [TC-036842](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L192), [TC-036843](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L193), [TC-036844](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L194), [TC-036845](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L195), [TC-036846](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L196), [TC-036847](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L197), [TC-036849](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L198), [TC-036850](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L199), [TC-036851](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L200), [TC-036852](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L201), [TC-036854](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L202), [TC-036855](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L203), [TC-036856](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L204), [TC-036857](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L205), [TC-036859](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L206), [TC-036860](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L207), [TC-036861](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L208), [TC-036862](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L209), [TC-036863](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L210), [TC-036864](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L211), [TC-036865](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L212), [TC-036866](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L213), [TC-036867](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L214), [TC-036869](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L215), [TC-036870](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L216), [TC-036871](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L217), [TC-036872](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L218), [TC-036873](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L219), [TC-036874](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L220), [TC-036875](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L221), [TC-036876](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L222), [TC-036877](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L223), [TC-036878](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L224), [TC-036879](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L225), [TC-036880](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L226), [TC-036881](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L227), [TC-036882](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L228), [TC-036885](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L229), [TC-036886](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L230), [TC-036887](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L231), [TC-036888](#tc-036888), [TC-036889](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L233), [TC-036890](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L234), [TC-036892](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L235), [TC-036893](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L236), [TC-036894](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L237), [TC-036895](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L238), [TC-036897](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L239), [TC-036898](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L240), [TC-036899](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L241), [TC-036900](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L242), [TC-036901](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L243), [TC-036902](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L244), [TC-036903](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L245), [TC-036904](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L246), [TC-036905](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L247), [TC-036907](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L248), [TC-036908](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L249), [TC-036909](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L250) and 289 more - every one is in [Defects_in_the_run.csv](Defects_in_the_run.csv)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-036710](#tc-036710) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L65)) | `pending_sme` | BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-036710.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036710.step1.purchase.json), [TD-TC-036710.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036710.step2.reversal.json) |
| [TC-036726](#tc-036726) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L80)) | `pending_sme` | BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-036726.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036726.step1.purchase.json), [TD-TC-036726.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036726.step2.reversal.json) |
| [TC-036643](#tc-036643) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L2)) | `pending_sme` | BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-036643.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036643.step1.purchase.json), [TD-TC-036643.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036643.step2.reversal.json) |
| [TC-036742](#tc-036742) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L95)) | `pending_sme` | BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-036742.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036742.step1.purchase.json), [TD-TC-036742.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036742.step2.reversal.json) |
| [TC-037276](#tc-037276) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L541)) | `pending_sme` | BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS EMV Contactless Chip Balance Inquiry Account Number one byte over its documented maximum length (24) → declined | Account Number one byte over its documented maximum length (24) | [TD-TC-037276.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-037276.json) |
| [TC-036655](#tc-036655) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L14)) | `pending_sme` | BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture -> Purchase Reversal -> Totals Request | [TD-TC-036655.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036655.step1.purchase.json), [TD-TC-036655.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036655.step2.reversal.json), [TD-TC-036655.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036655.step3.totals.json) |
| [TC-036672](#tc-036672) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L30)) | `pending_sme` | BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture -> Purchase Reversal -> Totals Request | [TD-TC-036672.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036672.step1.purchase.json), [TD-TC-036672.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036672.step2.reversal.json), [TD-TC-036672.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036672.step3.totals.json) |
| [TC-036888](#tc-036888) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L232)) | `pending_sme` | BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm) | Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 First Data Standard Gift Card Stored Value card (transaction not supported) -> declined | [TD-TC-036888.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036888.json) |
| [TC-036642](#tc-036642) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L1)) | `pending_sme` | BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved | Happy path: Purchase/Capture approved | [TD-TC-036642.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036642.json) |
| [TC-036741](#tc-036741) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L94)) | `pending_sme` | BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Credential on File Purchase/Capture → approved | Happy path: Purchase/Capture approved | [TD-TC-036741.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036741.json) |
| [TC-036802](#tc-036802) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L153)) | `pending_sme` | BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only, then Totals Request (totals include it) → approved | Running total / state: Authorization Only approved -> Totals Request | [TD-TC-036802.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036802.step1.auth-only.json), [TD-TC-036802.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036802.step2.totals.json) |
| [TC-037277](#tc-037277) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L542)) | `pending_sme` | BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS EMV Contactless Chip Purchase/Capture Account Number exactly at its documented maximum length (24 bytes) is accepted → approved | Account Number exactly at its documented maximum length (24 bytes) is accepted | [TD-TC-037277.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-037277.json) |
| + 3 more: [TC-036787](#tc-036787), [TC-036801](#tc-036801), [TC-037056](#tc-037056) | | | | |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-036710 | - | [TD-TC-036710.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036710.step1.purchase.json#L9), [TD-TC-036710.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036710.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-036726 | - | [TD-TC-036726.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036726.step1.purchase.json#L9), [TD-TC-036726.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036726.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-036643 | - | [TD-TC-036643.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036643.step1.purchase.json#L9), [TD-TC-036643.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036643.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-036742 | - | [TD-TC-036742.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036742.step1.purchase.json#L9), [TD-TC-036742.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036742.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-037276 | - | [TD-TC-037276.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-037276.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-036655 | - | [TD-TC-036655.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036655.step1.purchase.json#L9), [TD-TC-036655.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036655.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-036672 | - | [TD-TC-036672.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036672.step1.purchase.json#L9), [TD-TC-036672.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036672.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-036888 | - | [TD-TC-036888.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036888.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-036642 | - | [TD-TC-036642.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036642.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-036741 | - | [TD-TC-036741.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036741.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-036802 | - | [TD-TC-036802.step1.auth-only.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036802.step1.auth-only.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-037277 | - | [TD-TC-037277.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-037277.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-036787 | - | [TD-TC-036787.step1.auth-only.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036787.step1.auth-only.json#L9), [TD-TC-036787.step2.completion.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036787.step2.completion.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-036801 | - | [TD-TC-036801.step1.auth-only.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036801.step1.auth-only.json#L9), [TD-TC-036801.step2.completion.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036801.step2.completion.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-037056 | - | [TD-TC-037056.step1.return.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-037056.step1.return.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |

### Expected behavior

- Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier.

### Why it matters

- The test case flags the merchant as a placeholder (MERCHANT_PLACEHOLDER), so 'JX41894821001' was generated, not assigned by BUYPASS. Its State Code (positions 3-4) '41' = Oregon (OR), United States.

**BA explanation:** "Every request uses a made-up terminal. BUYPASS only accepts terminals it has set up, so these tests cannot run until the real Terminal ID is supplied - and they should not be 'ready' until then."

### Acceptance criteria

- Client / BUYPASS supply the real Terminal Identifier of the merchant's terminal; every step uses it and the Segment 100 length is recalculated.
- A test case with a placeholder terminal has a status other than 'ready'.
- A regression check flags 'ready' test cases whose merchant is a placeholder.

**Specification reference (ATL105, word for word):**

- Element 102 Terminal Identifier (Chapter 13), PDF p.417 (printed 13-77): "The Terminal Identifier must be assigned by and set up at BUYPASS." ([ATL105 text line 23795](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L23795))
- Element 102 Terminal Identifier (Chapter 13), PDF p.417 (printed 13-77): "State Code (Pos. Nos. 3–4) Any valid 2-character State Code (ANSI® Code)." ([ATL105 text line 23816](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L23816))
- Appendix D. Valid State Codes, PDF p.515 (printed Appendix D-2): "Oregon OR 41" ([ATL105 text line 28244](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L28244))

**Test data excerpt - [TC-036710](#tc-036710), step 1, `TD-TC-036710.step1.purchase.json` (selected fields, actual then expected):**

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

<a id="d6"></a>

## Defect 6: Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)

**Priority:** High · **Kind:** Test data defect · **Test cases:** 8 shown (416 in the run) · **Defect id:** D-11 (also in 27-11 (11 test cases))

<details><summary>All 416 test cases of the run with this defect (click to expand)</summary>

[TC-036642](#tc-036642), [TC-036647](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L6), [TC-036648](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L7), [TC-036649](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L8), [TC-036652](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L11), [TC-036653](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L12), [TC-036654](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L13), [TC-036655](#tc-036655), [TC-036656](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L15), [TC-036657](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L16), [TC-036659](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L17), [TC-036664](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L22), [TC-036665](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L23), [TC-036666](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L24), [TC-036669](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L27), [TC-036670](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L28), [TC-036671](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L29), [TC-036672](#tc-036672), [TC-036673](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L31), [TC-036674](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L32), [TC-036676](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L33), [TC-036677](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L34), [TC-036682](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L39), [TC-036683](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L40), [TC-036684](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L41), [TC-036687](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L44), [TC-036688](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L45), [TC-036689](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L46), [TC-036690](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L47), [TC-036691](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L48), [TC-036693](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L49), [TC-036698](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L54), [TC-036699](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L55), [TC-036700](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L56), [TC-036703](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L59), [TC-036704](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L60), [TC-036705](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L61), [TC-036706](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L62), [TC-036707](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L63), [TC-036709](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L64), [TC-036714](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L69), [TC-036715](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L70), [TC-036716](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L71), [TC-036719](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L74), [TC-036720](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L75), [TC-036721](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L76), [TC-036722](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L77), [TC-036723](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L78), [TC-036725](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L79), [TC-036730](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L84), [TC-036731](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L85), [TC-036732](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L86), [TC-036735](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L89), [TC-036736](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L90), [TC-036737](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L91), [TC-036738](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L92), [TC-036739](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L93), [TC-036741](#tc-036741), [TC-036746](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L99), [TC-036747](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L100), [TC-036748](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L101), [TC-036751](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L104), [TC-036752](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L105), [TC-036753](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L106), [TC-036754](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L107), [TC-036755](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L108), [TC-036757](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L109), [TC-036762](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L114), [TC-036763](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L115), [TC-036764](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L116), [TC-036767](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L119), [TC-036768](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L120), [TC-036769](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L121), [TC-036770](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L122), [TC-036771](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L123), [TC-036773](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L124), [TC-036774](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L125), [TC-036775](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L126), [TC-036776](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L127), [TC-036777](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L128), [TC-036778](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L129), [TC-036779](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L130), [TC-036780](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L131), [TC-036781](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L132), [TC-036782](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L133), [TC-036783](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L134), [TC-036784](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L135), [TC-036789](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L140), [TC-036790](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L141), [TC-036791](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L142), [TC-036792](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L143), [TC-036793](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L144), [TC-036794](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L145), [TC-036795](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L146), [TC-036796](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L147), [TC-036797](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L148), [TC-036798](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L149), [TC-036800](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L151), [TC-036801](#tc-036801), [TC-036802](#tc-036802), [TC-036803](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L154), [TC-036804](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L155), [TC-036805](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L156), [TC-036806](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L157), [TC-036808](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L159), [TC-036809](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L160), [TC-036811](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L161), [TC-036812](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L162), [TC-036813](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L163), [TC-036814](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L164), [TC-036815](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L165), [TC-036816](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L166), [TC-036817](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L167), [TC-036818](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L168), [TC-036819](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L169), [TC-036820](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L170), [TC-036821](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L171), [TC-036822](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L172), [TC-036823](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L173), [TC-036828](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L178), [TC-036829](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L179), [TC-036830](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L180), [TC-036831](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L181), [TC-036832](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L182), [TC-036833](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L183), [TC-036834](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L184), [TC-036835](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L185), [TC-036836](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L186), [TC-036837](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L187), [TC-036838](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L188), [TC-036840](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L190), [TC-036841](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L191), [TC-036842](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L192), [TC-036843](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L193), [TC-036844](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L194), [TC-036846](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L196), [TC-036847](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L197), [TC-036849](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L198), [TC-036850](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L199), [TC-036851](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L200), [TC-036852](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L201), [TC-036854](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L202), [TC-036855](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L203), [TC-036856](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L204), [TC-036857](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L205), [TC-036859](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L206), [TC-036860](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L207), [TC-036861](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L208), [TC-036862](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L209), [TC-036867](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L214), [TC-036869](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L215), [TC-036870](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L216), [TC-036871](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L217), [TC-036872](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L218), [TC-036873](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L219), [TC-036874](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L220), [TC-036876](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L222), [TC-036877](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L223), [TC-036878](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L224), [TC-036879](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L225), [TC-036881](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L227), [TC-036882](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L228), [TC-036885](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L229), [TC-036886](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L230), [TC-036889](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L233), [TC-036890](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L234), [TC-036892](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L235), [TC-036893](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L236), [TC-036894](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L237), [TC-036895](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L238), [TC-036897](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L239), [TC-036898](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L240), [TC-036899](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L241), [TC-036900](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L242), [TC-036905](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L247), [TC-036907](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L248), [TC-036908](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L249), [TC-036909](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L250), [TC-036910](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L251), [TC-036911](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L252), [TC-036912](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L253), [TC-036914](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L255), [TC-036915](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L256), [TC-036916](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L257), [TC-036917](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L258), [TC-036919](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L260), [TC-036920](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L261), [TC-036923](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L262), [TC-036925](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L263), [TC-036926](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L264), [TC-036927](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L265), [TC-036928](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L266), [TC-036930](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L267), [TC-036931](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L268), [TC-036932](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L269), [TC-036933](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L270), [TC-036938](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L275), [TC-036940](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L276), [TC-036941](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L277), [TC-036942](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L278), [TC-036943](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L279), [TC-036944](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L280), [TC-036945](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L281), [TC-036947](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L283), [TC-036948](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L284), [TC-036949](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L285), [TC-036950](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L286), [TC-036952](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L288), [TC-036953](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L289), [TC-036956](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L290), [TC-036958](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L291), [TC-036959](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L292), [TC-036960](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L293), [TC-036961](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L294), [TC-036963](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L295), [TC-036964](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L296), [TC-036965](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L297), [TC-036966](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L298), [TC-036971](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L303), [TC-036973](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L304), [TC-036974](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L305), [TC-036975](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L306), [TC-036976](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L307), [TC-036977](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L308), [TC-036978](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L309), [TC-036980](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L311), [TC-036981](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L312), [TC-036982](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L313), [TC-036983](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L314), [TC-036985](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L316), [TC-036986](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L317), [TC-036989](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L318), [TC-036991](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L319), [TC-036992](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L320), [TC-036993](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L321), [TC-036994](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L322), [TC-036996](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L323), [TC-036997](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L324), [TC-036998](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L325), [TC-036999](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L326), [TC-037004](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L331), [TC-037005](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L332), [TC-037006](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L333), [TC-037007](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L334), [TC-037008](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L335), [TC-037009](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L336), [TC-037010](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L337), [TC-037012](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L339), [TC-037013](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L340), [TC-037014](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L341) and 166 more - every one is in [Defects_in_the_run.csv](Defects_in_the_run.csv)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-036655](#tc-036655) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L14)) | `pending_sme` | BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture -> Purchase Reversal -> Totals Request | [TD-TC-036655.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036655.step1.purchase.json), [TD-TC-036655.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036655.step2.reversal.json), [TD-TC-036655.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036655.step3.totals.json) |
| [TC-036672](#tc-036672) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L30)) | `pending_sme` | BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture -> Purchase Reversal -> Totals Request | [TD-TC-036672.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036672.step1.purchase.json), [TD-TC-036672.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036672.step2.reversal.json), [TD-TC-036672.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036672.step3.totals.json) |
| [TC-036642](#tc-036642) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L1)) | `pending_sme` | BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved | Happy path: Purchase/Capture approved | [TD-TC-036642.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036642.json) |
| [TC-036741](#tc-036741) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L94)) | `pending_sme` | BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Credential on File Purchase/Capture → approved | Happy path: Purchase/Capture approved | [TD-TC-036741.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036741.json) |
| [TC-036802](#tc-036802) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L153)) | `pending_sme` | BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only, then Totals Request (totals include it) → approved | Running total / state: Authorization Only approved -> Totals Request | [TD-TC-036802.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036802.step1.auth-only.json), [TD-TC-036802.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036802.step2.totals.json) |
| [TC-037277](#tc-037277) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L542)) | `pending_sme` | BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS EMV Contactless Chip Purchase/Capture Account Number exactly at its documented maximum length (24 bytes) is accepted → approved | Account Number exactly at its documented maximum length (24 bytes) is accepted | [TD-TC-037277.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-037277.json) |
| [TC-036801](#tc-036801) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L152)) | `pending_sme` | BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-036801.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036801.step1.auth-only.json), [TD-TC-036801.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036801.step2.completion.json), [TD-TC-036801.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036801.step3.totals.json) |
| [TC-037056](#tc-037056) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L375)) | `pending_sme` | BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return approved -> Totals Request | [TD-TC-037056.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-037056.step1.return.json), [TD-TC-037056.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-037056.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-036655 | 1 | [TD-TC-036655.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036655.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | `0078` | Prompt Code is not valid |
| TC-036655 | 2 | [TD-TC-036655.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036655.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | `8078` | Prompt Code is not valid |
| TC-036672 | 1 | [TD-TC-036672.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036672.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | `0078` | Prompt Code is not valid |
| TC-036672 | 2 | [TD-TC-036672.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036672.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | `8078` | Prompt Code is not valid |
| TC-036642 | 1 | [TD-TC-036642.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036642.json#L10) → `Standard Message Data Segment → PromptCode` | `0078` | Prompt Code is not valid |
| TC-036741 | 1 | [TD-TC-036741.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036741.json#L10) → `Standard Message Data Segment → PromptCode` | `0078` | Prompt Code is not valid |
| TC-036741 | 1 | [TD-TC-036741.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036741.json#L27) → `Variable Information Data Segment` | `tables sent: 005, 031, 030, 032, 049` | The Credential on File indicators are missing |
| TC-036802 | 1 | [TD-TC-036802.step1.auth-only.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036802.step1.auth-only.json#L10) → `Standard Message Data Segment → PromptCode` | `3078` | Prompt Code is not valid |
| TC-036802 | 2 | [TD-TC-036802.step2.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036802.step2.totals.json#L20) → `Totals Data Segment → CardLabel` | `AO  ` | Card Label (Totals) is not valid |
| TC-037277 | 1 | [TD-TC-037277.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-037277.json#L10) → `Standard Message Data Segment → PromptCode` | `0078` | Prompt Code is not valid |
| TC-036801 | 1 | [TD-TC-036801.step1.auth-only.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036801.step1.auth-only.json#L10) → `Standard Message Data Segment → PromptCode` | `3078` | Prompt Code is not valid |
| TC-036801 | 2 | [TD-TC-036801.step2.completion.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036801.step2.completion.json#L10) → `Standard Message Data Segment → PromptCode` | `0078` | Prompt Code is not valid |
| TC-037056 | 1 | [TD-TC-037056.step1.return.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-037056.step1.return.json#L10) → `Standard Message Data Segment → PromptCode` | `7078` | Prompt Code is not valid |

### Expected behavior

- A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E.
- A value that meets: Transaction Type '8' = Purchase reversal; Card Type '078' = see Appendix E.
- Add Table 056 sub-table 09 (MasterCard MIT/CIT category).
- A value that meets: Transaction Type '3' = POS Authorization Only; Card Type '078' = see Appendix E.
- A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.
- A value that meets: Transaction Type '7' = Merchandise return; Card Type '078' = see Appendix E.

### Why this is a defect

- '0078' has Card Type '078', not 020 (Credit).
- Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category).
- 'AO  ' is not the CC bucket of a MasterCard Credit card.

### Acceptance criteria

- Correct the value as stated in the finding.

**Specification reference (ATL105, word for word):**

- Element 78 Prompt Code (Chapter 13), PDF p.400 (printed 13-60): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." ([ATL105 text line 23036](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L23036))
- Appendix G. Valid Transaction Type Codes, PDF p.545 (printed Appendix G-1): "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" ([ATL105 text line 29405](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L29405))
- Appendix E. Valid Card Type Codes, PDF p.521 (printed Appendix E-4): "020 Credit Credit" ([ATL105 text line 28502](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L28502))
- Appendix G. Valid Transaction Type Codes, PDF p.546 (printed Appendix G-2): "8 Purchase reversal Purchase reversal/void" ([ATL105 text line 29431](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L29431))
- Appendix I. Variable Information Data Layouts - POS Additional Information (Table 032), Sub Table 08, PDF p.575 (printed Appendix I-26): "It is merchant’s responsibility to send the indicator as Initial (“I”) or Subsequent Credential on File (“C”) from the terminal for all COF transactions (Authorization, Completion, Cancellation, Reversal etc.)." ([ATL105 text line 30662](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L30662))
- Appendix I. Variable Information Data Layouts - Merchant Supplementary Data (Table 049), Sub Table 02, PDF p.589 (printed Appendix I-40): "This field is required for all subsequent Credential on File transactions." ([ATL105 text line 31460](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L31460))
- Section 10.13.2.4.2 Stored Credential Use Cases, PDF p.144 (printed 10-65): "Table ID 56 (Stored Credentials Transaction Additional Data), Sub Table ID 09 (MIT/CIT category and subcategory data) used to indicate category and subcategory data for Cardholder initiated transaction (CIT) and Merchant initiated transactions (MIT) for MasterCard card type." ([ATL105 text line 6708](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L6708))
- Appendix J. Valid Point-of-Service Entry Mode Codes, PDF p.638 (printed Appendix J-1): "10 Credential on file" ([ATL105 text line 34760](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L34760))
- Appendix G. Valid Transaction Type Codes, PDF p.545 (printed Appendix G-1): "3 POS Authorization Only Point-of-sale authorization only (no draft capture)" ([ATL105 text line 29411](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L29411))
- Element 13 Card Label (Chapter 13), PDF p.372 (printed 13-32): "Fixed length of four alphanumeric characters; left-aligned and space-filled" ([ATL105 text line 21792](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L21792))
- Section 12.6 Totals Data Segment, PDF p.237 (printed 12-20): "Field Nos. 15–17 are sent up to a maximum of 18 times—once for each of the following card types—in the order shown and only when data occurs for a card type." ([ATL105 text line 13692](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L13692))
- Appendix G. Valid Transaction Type Codes, PDF p.546 (printed Appendix G-2): "7 Merchandise return Merchandise return/refund" ([ATL105 text line 29430](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L29430))

**Test data excerpt - [TC-036655](#tc-036655), step 1, `TD-TC-036655.step1.purchase.json` (selected fields, actual then expected):**

```jsonc
// actual - line 10
"PromptCode": {
// expected
"PromptCode": {  // D-11: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E.
```

<a id="d7"></a>

## Defect 7: Positive boundary test: the value is not at the documented limit or is not a valid value

**Priority:** High · **Kind:** Test data defect · **Test cases:** 1 shown (1 in the run) · **Defect id:** D-15 (new in this run (0 test cases in 27-11))

<details><summary>All 1 test cases of the run with this defect (click to expand)</summary>

[TC-037277](#tc-037277)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-037277](#tc-037277) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L542)) | `pending_sme` | BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS EMV Contactless Chip Purchase/Capture Account Number exactly at its documented maximum length (24 bytes) is accepted → approved | Account Number exactly at its documented maximum length (24 bytes) is accepted | [TD-TC-037277.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-037277.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-037277 | 1 | [TD-TC-037277.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-037277.json#L14) → `Standard Message Data Segment → AccountNumber` | `5533529812438615` | Account Number is not at its documented maximum length |

### Expected behavior

- A valid Account Number of exactly 24 characters, or drop the test if no such value can be approved.

### Why this is a defect

- Note: test_data_meta/TD-TC-037277.meta.json declares AccountNumber as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). The test is meant to send Account Number at exactly 24 characters, but '5533529812438615' has 16, so the boundary is not tested.

### Acceptance criteria

- Send a valid value of exactly the documented maximum length; if no such value can be approved (a MasterCard card number is 16 digits, not 24), drop the positive boundary test.

**Specification reference (ATL105, word for word):**

- Element 2 Account Number (Chapter 13), PDF p.364 (printed 13-24): "a variable length (up to 24 alphanumeric bytes) Account Number" ([ATL105 text line 21375](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L21375))

**Test data excerpt - [TC-037277](#tc-037277), step 1, `TD-TC-037277.json` (selected fields, actual then expected):**

```jsonc
// actual - line 14
"AccountNumber": "5533529812438615",
// expected
"AccountNumber": "5533529812438615",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.; D-15: A valid Account Number of exactly 24 characters, or drop the test if no such value can be approved.
```

<a id="d8"></a>

## Defect 8: 'Different terminal' negative tests use a terminal BUYPASS does not know

**Priority:** Medium · **Kind:** To confirm with BUYPASS / SME · **Test cases:** 1 shown (35 in the run) · **Defect id:** C-07 (also in 27-11 (49 test cases))

<details><summary>All 35 test cases of the run with this defect (click to expand)</summary>

[TC-036644](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L3), [TC-036646](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L5), [TC-036661](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L19), [TC-036663](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L21), [TC-036679](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L36), [TC-036681](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L38), [TC-036695](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L51), [TC-036697](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L53), [TC-036711](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L66), [TC-036713](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L68), [TC-036727](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L81), [TC-036729](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L83), [TC-036743](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L96), [TC-036745](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L98), [TC-036759](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L111), [TC-036761](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L113), [TC-036786](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L137), [TC-036788](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L139), [TC-036825](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L175), [TC-036827](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L177), [TC-036864](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L211), [TC-036866](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L213), [TC-036902](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L244), [TC-036904](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L246), [TC-036935](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L272), [TC-036937](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L274), [TC-036968](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L300), [TC-036970](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L302), [TC-037001](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L328), [TC-037003](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L330), [TC-037034](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L356), [TC-037036](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L358), [TC-037267](#tc-037267), [TC-037268](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L534), [TC-037274](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L539)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-037267](#tc-037267) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L533)) | `pending_sme` | BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Credential on File Recharge Card Required field Terminal Identifier omitted → declined | Required field Terminal Identifier omitted | [TD-TC-037267.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-037267.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-037267 | 1 | [TD-TC-037267.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-037267.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `None` | The 'different terminal' is a generated value not set up at BUYPASS |

### Expected behavior

- Use a second real terminal of the same merchant.

### Why it matters

- Step 1 uses the generated Terminal Identifier 'None' (method deliberate_violation_missing_mandatory). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule.

**BA explanation:** "To prove that a follow-on from another device is declined, the other device must be a real terminal of the same merchant. With a made-up terminal the decline only proves that unknown terminals are rejected."

### Acceptance criteria

- The follow-on step uses a second real Terminal Identifier of the same merchant, assigned by BUYPASS.

**Specification reference (ATL105, word for word):**

- Element 102 Terminal Identifier (Chapter 13), PDF p.417 (printed 13-77): "The Terminal Identifier must be assigned by and set up at BUYPASS." ([ATL105 text line 23795](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L23795))
- Section 2.3.1 Time-out by Customer's Host/Controller/POS System, PDF p.40 (printed 2-5): "A TOR must be sent from the same device as the original financial transaction request that resulted in the TOR." ([ATL105 text line 2181](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L2181))

**Test data excerpt - [TC-037267](#tc-037267), step 1, `TD-TC-037267.json` (selected fields, actual then expected):**

```jsonc
// actual - line 7
"SegmentLength": "055",
// expected
"SegmentLength": "055",  // C-07: recalculate: 055 + length of the real Terminal Identifier
// actual - line 9
"TerminalIdentifier": "",
// expected
"TerminalIdentifier": "<second Terminal Identifier of the same merchant, assigned by BUYPASS>",  // N-01: different from step None ('Populate Terminal Identifier.') on purpose - the rule this negative test breaks; keep; C-07: a second real terminal of the same merchant (still different from step None)
```

<a id="d9"></a>

## Defect 9: EMV chip data is generated, not captured from a card or simulator

**Priority:** Medium · **Kind:** Awaiting client input / run-time value · **Test cases:** 10 shown (143 in the run) · **Defect id:** I-04 (also in 27-11 (243 test cases))

<details><summary>All 143 test cases of the run with this defect (click to expand)</summary>

[TC-036642](#tc-036642), [TC-036643](#tc-036643), [TC-036644](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L3), [TC-036645](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L4), [TC-036646](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L5), [TC-036647](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L6), [TC-036648](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L7), [TC-036649](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L8), [TC-036650](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L9), [TC-036651](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L10), [TC-036652](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L11), [TC-036653](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L12), [TC-036654](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L13), [TC-036655](#tc-036655), [TC-036656](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L15), [TC-036657](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L16), [TC-036659](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L17), [TC-036660](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L18), [TC-036661](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L19), [TC-036662](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L20), [TC-036663](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L21), [TC-036664](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L22), [TC-036665](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L23), [TC-036666](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L24), [TC-036667](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L25), [TC-036668](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L26), [TC-036669](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L27), [TC-036670](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L28), [TC-036671](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L29), [TC-036672](#tc-036672), [TC-036673](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L31), [TC-036674](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L32), [TC-036773](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L124), [TC-036774](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L125), [TC-036775](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L126), [TC-036776](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L127), [TC-036777](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L128), [TC-036778](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L129), [TC-036779](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L130), [TC-036780](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L131), [TC-036781](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L132), [TC-036782](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L133), [TC-036783](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L134), [TC-036784](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L135), [TC-036785](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L136), [TC-036786](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L137), [TC-036787](#tc-036787), [TC-036788](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L139), [TC-036789](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L140), [TC-036790](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L141), [TC-036791](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L142), [TC-036792](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L143), [TC-036793](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L144), [TC-036794](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L145), [TC-036795](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L146), [TC-036796](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L147), [TC-036797](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L148), [TC-036798](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L149), [TC-036799](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L150), [TC-036800](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L151), [TC-036801](#tc-036801), [TC-036802](#tc-036802), [TC-036803](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L154), [TC-036804](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L155), [TC-036805](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L156), [TC-036806](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L157), [TC-036807](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L158), [TC-036808](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L159), [TC-036809](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L160), [TC-036811](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L161), [TC-036812](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L162), [TC-036813](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L163), [TC-036814](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L164), [TC-036815](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L165), [TC-036816](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L166), [TC-036817](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L167), [TC-036818](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L168), [TC-036819](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L169), [TC-036820](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L170), [TC-036821](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L171), [TC-036822](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L172), [TC-036823](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L173), [TC-036824](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L174), [TC-036825](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L175), [TC-036826](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L176), [TC-036827](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L177), [TC-036828](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L178), [TC-036829](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L179), [TC-036830](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L180), [TC-036831](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L181), [TC-036832](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L182), [TC-036833](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L183), [TC-036834](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L184), [TC-036835](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L185), [TC-036836](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L186), [TC-036837](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L187), [TC-036838](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L188), [TC-036839](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L189), [TC-036840](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L190), [TC-036841](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L191), [TC-036842](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L192), [TC-036843](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L193), [TC-036844](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L194), [TC-036845](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L195), [TC-036846](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L196), [TC-036847](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L197), [TC-036849](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L198), [TC-037055](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L374), [TC-037056](#tc-037056), [TC-037057](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L376), [TC-037059](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L377), [TC-037060](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L378), [TC-037061](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L379), [TC-037081](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L392), [TC-037082](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L393), [TC-037083](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L394), [TC-037085](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L395), [TC-037086](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L396), [TC-037087](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L397), [TC-037207](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L480), [TC-037208](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L481), [TC-037214](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L487), [TC-037215](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L488), [TC-037221](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L494), [TC-037222](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L495), [TC-037223](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L496), [TC-037224](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L497), [TC-037235](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L508), [TC-037236](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L509), [TC-037238](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L510), [TC-037239](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L511), [TC-037251](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L517), [TC-037252](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L518), [TC-037258](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L524), [TC-037259](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L525), [TC-037266](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L532), [TC-037268](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L534), [TC-037269](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L535), [TC-037270](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L536), [TC-037272](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L537), [TC-037273](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L538), [TC-037276](#tc-037276), [TC-037277](#tc-037277)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-036643](#tc-036643) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L2)) | `pending_sme` | BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-036643.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036643.step1.purchase.json), [TD-TC-036643.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036643.step2.reversal.json) |
| [TC-037276](#tc-037276) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L541)) | `pending_sme` | BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS EMV Contactless Chip Balance Inquiry Account Number one byte over its documented maximum length (24) → declined | Account Number one byte over its documented maximum length (24) | [TD-TC-037276.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-037276.json) |
| [TC-036655](#tc-036655) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L14)) | `pending_sme` | BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture -> Purchase Reversal -> Totals Request | [TD-TC-036655.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036655.step1.purchase.json), [TD-TC-036655.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036655.step2.reversal.json), [TD-TC-036655.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036655.step3.totals.json) |
| [TC-036672](#tc-036672) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L30)) | `pending_sme` | BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture -> Purchase Reversal -> Totals Request | [TD-TC-036672.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036672.step1.purchase.json), [TD-TC-036672.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036672.step2.reversal.json), [TD-TC-036672.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036672.step3.totals.json) |
| [TC-036642](#tc-036642) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L1)) | `pending_sme` | BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved | Happy path: Purchase/Capture approved | [TD-TC-036642.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036642.json) |
| [TC-036802](#tc-036802) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L153)) | `pending_sme` | BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only, then Totals Request (totals include it) → approved | Running total / state: Authorization Only approved -> Totals Request | [TD-TC-036802.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036802.step1.auth-only.json), [TD-TC-036802.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036802.step2.totals.json) |
| [TC-037277](#tc-037277) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L542)) | `pending_sme` | BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS EMV Contactless Chip Purchase/Capture Account Number exactly at its documented maximum length (24 bytes) is accepted → approved | Account Number exactly at its documented maximum length (24 bytes) is accepted | [TD-TC-037277.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-037277.json) |
| [TC-036787](#tc-036787) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L138)) | `pending_sme` | BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) | Single rule broken: Authorization Only -> Purchase/Capture with Sequence Number not matching the original -> declined | [TD-TC-036787.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036787.step1.auth-only.json), [TD-TC-036787.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036787.step2.completion.json) |
| [TC-036801](#tc-036801) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L152)) | `pending_sme` | BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-036801.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036801.step1.auth-only.json), [TD-TC-036801.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036801.step2.completion.json), [TD-TC-036801.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036801.step3.totals.json) |
| [TC-037056](#tc-037056) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L375)) | `pending_sme` | BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return approved -> Totals Request | [TD-TC-037056.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-037056.step1.return.json), [TD-TC-037056.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-037056.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-036643 | - | [TD-TC-036643.step1.purchase.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036643.step1.purchase.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-036643 | - | [TD-TC-036643.step1.purchase.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036643.step1.purchase.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=11E0A467BE037E96, 9F36=7712, 9F37=77694FF0, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-037276 | - | [TD-TC-037276.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-037276.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-037276 | - | [TD-TC-037276.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-037276.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=39F0862301A44DA4, 9F36=811D, 9F37=57409320, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-037276 | - | [TD-TC-037276.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-037276.json#L54) → `EMV Request Data Segment → EMVChipData` | `22 tags, CVM 9F34 = 5E0302` | Contactless chip data reuses the contact tag set |
| TC-036655 | - | [TD-TC-036655.step1.purchase.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036655.step1.purchase.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-036655 | - | [TD-TC-036655.step1.purchase.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036655.step1.purchase.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=E7543D92F720A228, 9F36=0F31, 9F37=3E1CB0AC, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-036672 | - | [TD-TC-036672.step1.purchase.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036672.step1.purchase.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-036672 | - | [TD-TC-036672.step1.purchase.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036672.step1.purchase.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=C7A994E4646DDB95, 9F36=EF6A, 9F37=044421B0, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-036672 | - | [TD-TC-036672.step1.purchase.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036672.step1.purchase.json#L54) → `EMV Request Data Segment → EMVChipData` | `22 tags, CVM 9F34 = 5E0302` | Contactless chip data reuses the contact tag set |
| TC-036642 | - | [TD-TC-036642.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036642.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-036642 | - | [TD-TC-036642.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036642.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=5D4D3D73E1D4CE77, 9F36=B1AD, 9F37=E2F0F12E, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-036802 | - | [TD-TC-036802.step1.auth-only.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036802.step1.auth-only.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-036802 | - | [TD-TC-036802.step1.auth-only.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036802.step1.auth-only.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=297384A0A1F123CE, 9F36=24FE, 9F37=CD546FCC, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-037277 | - | [TD-TC-037277.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-037277.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-037277 | - | [TD-TC-037277.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-037277.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=D8805E37172DC365, 9F36=952F, 9F37=AA8F92C2, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-037277 | - | [TD-TC-037277.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-037277.json#L54) → `EMV Request Data Segment → EMVChipData` | `22 tags, CVM 9F34 = 5E0302` | Contactless chip data reuses the contact tag set |
| TC-036787 | - | [TD-TC-036787.step1.auth-only.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036787.step1.auth-only.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-036787 | - | [TD-TC-036787.step1.auth-only.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036787.step1.auth-only.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=9DAF35FF903627FF, 9F36=3445, 9F37=27B0E92A, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-036801 | - | [TD-TC-036801.step1.auth-only.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036801.step1.auth-only.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-036801 | - | [TD-TC-036801.step1.auth-only.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036801.step1.auth-only.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=E9484A8D9AF39707, 9F36=632C, 9F37=8C0FC1B9, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-037056 | - | [TD-TC-037056.step1.return.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-037056.step1.return.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-037056 | - | [TD-TC-037056.step1.return.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-037056.step1.return.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=8B2FCCFDF09C9EB4, 9F36=AC7B, 9F37=0C9B084A, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |

### Expected behavior

- Confirm the checksum of the host's current CA Public Key file before execution.
- Produce the chip data with a card simulator / HSM before execution.
- Confirm the contactless chip data with a MasterCard contactless (M/Chip) kernel trace.

### Why it matters

- The format is right (25 digits), but the value must be the checksum received in the device's last CA Public Key File Load; the test case marks it as a configured test-data value.
- ATL105 requires the exact values from the card-to-terminal interface; generated values cannot be authenticated by the issuer.
- The contactless request carries the same tags as the contact requests and no contactless-specific tag (9F6E, 9F6D, 9F7C, 9F66). ATL105 Appendix R lists an example only, so this cannot be decided from the spec.

**BA explanation:** "Cryptogram, counters and terminal results in the chip data are generated values. The issuer cannot validate them, so the test needs chip data from the client's test card or simulator."

### Acceptance criteria

- Element 190 comes from the client's test card or simulator; the CA Public Key checksum comes from the current key load.

**Specification reference (ATL105, word for word):**

- Element 187 CA Public Key File Checksum (Chapter 13), PDF p.477 (printed 13-137): "Once received, the checksum must be used for all subsequent EMV transaction requests from this device." ([ATL105 text line 26381](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L26381))
- Element 190 EMV Chip Data (Chapter 13), PDF p.478 (printed 13-138): "All data elements must contain the exact values that were present on the card to terminal interface." ([ATL105 text line 26438](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L26438))
- Appendix R. EMV Chip Data Example, PDF p.697 (printed Appendix R-1): "The below table does not contain complete list of tags." ([ATL105 text line 37728](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L37728))

<a id="d10"></a>

## Defect 10: Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value)

**Priority:** Medium · **Kind:** Awaiting client input / run-time value · **Test cases:** 15 shown (540 in the run) · **Defect id:** I-12 (also in 27-11 (102 test cases))

<details><summary>All 540 test cases of the run with this defect (click to expand)</summary>

[TC-036642](#tc-036642), [TC-036643](#tc-036643), [TC-036644](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L3), [TC-036645](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L4), [TC-036646](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L5), [TC-036647](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L6), [TC-036648](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L7), [TC-036649](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L8), [TC-036650](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L9), [TC-036651](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L10), [TC-036652](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L11), [TC-036653](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L12), [TC-036654](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L13), [TC-036655](#tc-036655), [TC-036656](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L15), [TC-036657](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L16), [TC-036659](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L17), [TC-036660](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L18), [TC-036661](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L19), [TC-036662](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L20), [TC-036663](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L21), [TC-036664](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L22), [TC-036665](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L23), [TC-036666](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L24), [TC-036667](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L25), [TC-036668](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L26), [TC-036669](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L27), [TC-036670](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L28), [TC-036671](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L29), [TC-036672](#tc-036672), [TC-036673](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L31), [TC-036674](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L32), [TC-036676](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L33), [TC-036677](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L34), [TC-036678](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L35), [TC-036679](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L36), [TC-036680](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L37), [TC-036681](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L38), [TC-036682](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L39), [TC-036683](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L40), [TC-036684](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L41), [TC-036685](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L42), [TC-036686](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L43), [TC-036687](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L44), [TC-036688](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L45), [TC-036689](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L46), [TC-036690](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L47), [TC-036691](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L48), [TC-036693](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L49), [TC-036694](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L50), [TC-036695](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L51), [TC-036696](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L52), [TC-036697](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L53), [TC-036698](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L54), [TC-036699](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L55), [TC-036700](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L56), [TC-036701](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L57), [TC-036702](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L58), [TC-036703](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L59), [TC-036704](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L60), [TC-036705](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L61), [TC-036706](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L62), [TC-036707](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L63), [TC-036709](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L64), [TC-036710](#tc-036710), [TC-036711](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L66), [TC-036712](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L67), [TC-036713](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L68), [TC-036714](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L69), [TC-036715](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L70), [TC-036716](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L71), [TC-036717](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L72), [TC-036718](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L73), [TC-036719](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L74), [TC-036720](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L75), [TC-036721](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L76), [TC-036722](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L77), [TC-036723](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L78), [TC-036725](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L79), [TC-036726](#tc-036726), [TC-036727](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L81), [TC-036728](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L82), [TC-036729](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L83), [TC-036730](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L84), [TC-036731](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L85), [TC-036732](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L86), [TC-036733](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L87), [TC-036734](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L88), [TC-036735](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L89), [TC-036736](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L90), [TC-036737](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L91), [TC-036738](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L92), [TC-036739](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L93), [TC-036741](#tc-036741), [TC-036742](#tc-036742), [TC-036743](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L96), [TC-036744](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L97), [TC-036745](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L98), [TC-036746](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L99), [TC-036747](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L100), [TC-036748](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L101), [TC-036749](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L102), [TC-036750](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L103), [TC-036751](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L104), [TC-036752](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L105), [TC-036753](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L106), [TC-036754](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L107), [TC-036755](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L108), [TC-036757](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L109), [TC-036758](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L110), [TC-036759](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L111), [TC-036760](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L112), [TC-036761](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L113), [TC-036762](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L114), [TC-036763](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L115), [TC-036764](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L116), [TC-036765](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L117), [TC-036766](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L118), [TC-036767](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L119), [TC-036768](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L120), [TC-036769](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L121), [TC-036770](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L122), [TC-036771](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L123), [TC-036773](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L124), [TC-036774](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L125), [TC-036775](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L126), [TC-036776](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L127), [TC-036777](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L128), [TC-036778](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L129), [TC-036779](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L130), [TC-036780](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L131), [TC-036781](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L132), [TC-036782](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L133), [TC-036783](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L134), [TC-036784](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L135), [TC-036785](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L136), [TC-036786](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L137), [TC-036787](#tc-036787), [TC-036788](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L139), [TC-036789](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L140), [TC-036790](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L141), [TC-036791](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L142), [TC-036792](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L143), [TC-036793](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L144), [TC-036794](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L145), [TC-036795](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L146), [TC-036796](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L147), [TC-036797](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L148), [TC-036798](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L149), [TC-036799](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L150), [TC-036800](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L151), [TC-036801](#tc-036801), [TC-036802](#tc-036802), [TC-036803](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L154), [TC-036804](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L155), [TC-036805](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L156), [TC-036806](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L157), [TC-036807](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L158), [TC-036808](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L159), [TC-036809](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L160), [TC-036811](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L161), [TC-036812](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L162), [TC-036813](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L163), [TC-036814](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L164), [TC-036815](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L165), [TC-036816](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L166), [TC-036817](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L167), [TC-036818](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L168), [TC-036819](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L169), [TC-036820](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L170), [TC-036821](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L171), [TC-036822](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L172), [TC-036823](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L173), [TC-036824](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L174), [TC-036825](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L175), [TC-036826](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L176), [TC-036827](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L177), [TC-036828](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L178), [TC-036829](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L179), [TC-036830](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L180), [TC-036831](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L181), [TC-036832](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L182), [TC-036833](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L183), [TC-036834](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L184), [TC-036835](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L185), [TC-036836](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L186), [TC-036837](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L187), [TC-036838](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L188), [TC-036839](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L189), [TC-036840](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L190), [TC-036841](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L191), [TC-036842](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L192), [TC-036843](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L193), [TC-036844](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L194), [TC-036845](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L195), [TC-036846](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L196), [TC-036847](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L197), [TC-036849](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L198), [TC-036850](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L199), [TC-036851](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L200), [TC-036852](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L201), [TC-036854](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L202), [TC-036855](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L203), [TC-036856](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L204), [TC-036857](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L205), [TC-036859](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L206), [TC-036860](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L207), [TC-036861](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L208), [TC-036862](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L209), [TC-036863](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L210), [TC-036864](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L211), [TC-036865](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L212), [TC-036866](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L213), [TC-036867](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L214), [TC-036869](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L215), [TC-036870](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L216), [TC-036871](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L217), [TC-036872](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L218), [TC-036873](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L219), [TC-036874](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L220), [TC-036875](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L221), [TC-036876](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L222), [TC-036877](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L223), [TC-036878](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L224), [TC-036879](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L225), [TC-036880](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L226), [TC-036881](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L227), [TC-036882](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L228), [TC-036885](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L229), [TC-036886](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L230), [TC-036887](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L231), [TC-036888](#tc-036888), [TC-036889](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L233), [TC-036890](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L234), [TC-036892](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L235), [TC-036893](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L236), [TC-036894](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L237), [TC-036895](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L238), [TC-036897](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L239), [TC-036898](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L240), [TC-036899](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L241), [TC-036900](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L242), [TC-036901](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L243), [TC-036902](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L244), [TC-036903](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L245), [TC-036904](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L246), [TC-036905](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L247), [TC-036907](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L248), [TC-036908](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L249), [TC-036909](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L250) and 290 more - every one is in [Defects_in_the_run.csv](Defects_in_the_run.csv)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-036710](#tc-036710) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L65)) | `pending_sme` | BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-036710.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036710.step1.purchase.json), [TD-TC-036710.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036710.step2.reversal.json) |
| [TC-036726](#tc-036726) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L80)) | `pending_sme` | BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-036726.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036726.step1.purchase.json), [TD-TC-036726.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036726.step2.reversal.json) |
| [TC-036643](#tc-036643) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L2)) | `pending_sme` | BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-036643.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036643.step1.purchase.json), [TD-TC-036643.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036643.step2.reversal.json) |
| [TC-036742](#tc-036742) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L95)) | `pending_sme` | BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-036742.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036742.step1.purchase.json), [TD-TC-036742.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036742.step2.reversal.json) |
| [TC-037267](#tc-037267) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L533)) | `pending_sme` | BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Credential on File Recharge Card Required field Terminal Identifier omitted → declined | Required field Terminal Identifier omitted | [TD-TC-037267.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-037267.json) |
| [TC-036655](#tc-036655) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L14)) | `pending_sme` | BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture -> Purchase Reversal -> Totals Request | [TD-TC-036655.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036655.step1.purchase.json), [TD-TC-036655.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036655.step2.reversal.json), [TD-TC-036655.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036655.step3.totals.json) |
| [TC-036672](#tc-036672) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L30)) | `pending_sme` | BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture -> Purchase Reversal -> Totals Request | [TD-TC-036672.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036672.step1.purchase.json), [TD-TC-036672.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036672.step2.reversal.json), [TD-TC-036672.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036672.step3.totals.json) |
| [TC-036888](#tc-036888) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L232)) | `pending_sme` | BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm) | Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 First Data Standard Gift Card Stored Value card (transaction not supported) -> declined | [TD-TC-036888.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036888.json) |
| [TC-036642](#tc-036642) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L1)) | `pending_sme` | BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved | Happy path: Purchase/Capture approved | [TD-TC-036642.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036642.json) |
| [TC-036741](#tc-036741) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L94)) | `pending_sme` | BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Credential on File Purchase/Capture → approved | Happy path: Purchase/Capture approved | [TD-TC-036741.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036741.json) |
| [TC-036802](#tc-036802) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L153)) | `pending_sme` | BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only, then Totals Request (totals include it) → approved | Running total / state: Authorization Only approved -> Totals Request | [TD-TC-036802.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036802.step1.auth-only.json), [TD-TC-036802.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036802.step2.totals.json) |
| [TC-037277](#tc-037277) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L542)) | `pending_sme` | BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS EMV Contactless Chip Purchase/Capture Account Number exactly at its documented maximum length (24 bytes) is accepted → approved | Account Number exactly at its documented maximum length (24 bytes) is accepted | [TD-TC-037277.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-037277.json) |
| + 3 more: [TC-036787](#tc-036787), [TC-036801](#tc-036801), [TC-037056](#tc-037056) | | | | |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-036710 | 1 | [TD-TC-036710.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036710.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | `5560962461667307` | Declared stand-in (awaiting_client_value): Account Number |
| TC-036710 | 1 | [TD-TC-036710.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036710.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `0632` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-036710 | 2 | [TD-TC-036710.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036710.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | `5560962461667307` | Declared stand-in (awaiting_client_value): Account Number |
| TC-036710 | 2 | [TD-TC-036710.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036710.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `0632` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-036726 | 1 | [TD-TC-036726.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036726.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | `5533042951046348` | Declared stand-in (awaiting_client_value): Account Number |
| TC-036726 | 1 | [TD-TC-036726.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036726.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `0129` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-036726 | 2 | [TD-TC-036726.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036726.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | `5533042951046348` | Declared stand-in (awaiting_client_value): Account Number |
| TC-036726 | 2 | [TD-TC-036726.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036726.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `0129` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-036643 | 1 | [TD-TC-036643.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036643.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | `5562713501364415` | Declared stand-in (awaiting_client_value): Account Number |
| TC-036643 | 1 | [TD-TC-036643.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036643.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `27032011089253675610` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-036643 | 2 | [TD-TC-036643.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036643.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | `5562713501364415` | Declared stand-in (awaiting_client_value): Account Number |
| TC-036643 | 2 | [TD-TC-036643.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036643.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `2703` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-036742 | 1 | [TD-TC-036742.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036742.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | `5533371589373299` | Declared stand-in (awaiting_client_value): Account Number |
| TC-036742 | 1 | [TD-TC-036742.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036742.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `0827` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-036742 | 2 | [TD-TC-036742.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036742.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | `5533371589373299` | Declared stand-in (awaiting_client_value): Account Number |
| TC-036742 | 2 | [TD-TC-036742.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036742.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `0827` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-037267 | 1 | [TD-TC-037267.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-037267.json#L14) → `Standard Message Data Segment → AccountNumber` | `5563071405622282` | Declared stand-in (awaiting_client_value): Account Number |
| TC-037267 | 1 | [TD-TC-037267.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-037267.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `0431` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-036655 | 1 | [TD-TC-036655.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036655.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | `5563561456405371` | Declared stand-in (awaiting_client_value): Account Number |
| TC-036655 | 1 | [TD-TC-036655.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036655.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `29102017064244108710` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-036655 | 2 | [TD-TC-036655.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036655.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | `5563561456405371` | Declared stand-in (awaiting_client_value): Account Number |
| TC-036655 | 2 | [TD-TC-036655.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036655.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `2910` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-036672 | 1 | [TD-TC-036672.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036672.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | `5562699615262944` | Declared stand-in (awaiting_client_value): Account Number |
| TC-036672 | 1 | [TD-TC-036672.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036672.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `29042011897228076810` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| + 9 more with the same kind of finding: [TC-036672](#tc-036672), [TC-036888](#tc-036888), [TC-036642](#tc-036642), [TC-036741](#tc-036741), [TC-036802](#tc-036802), [TC-037277](#tc-037277), [TC-036787](#tc-036787), [TC-036801](#tc-036801), [TC-037056](#tc-037056) | | | | |

### Expected behavior

- Client to supply the value; recalculate the segment length when it is filled in.

### Why it matters

- Declared stand-in: test_data_meta/TD-TC-036710.step1.purchase.meta.json lists AccountNumber = '5560962461667307' as awaiting_client_value. The validator reported D-09 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5560962461667307'.
- Declared stand-in: test_data_meta/TD-TC-036710.step1.purchase.meta.json lists CardDiscretionaryBlockData = '0632' as awaiting_client_value (replaced by data read from the card (p.371) of the client's test card, together with its Account Number). The validator reported D-09 X_TD_DIFFERS_FROM_TC: Card Discretionary Block Data is sent although the test case omits it - The test case leaves Card Discretionary Block Data out (method awaiting_client_value), but the file sends '0632'.
- Declared stand-in: test_data_meta/TD-TC-036710.step2.reversal.meta.json lists AccountNumber = '5560962461667307' as awaiting_client_value. The validator reported D-09 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5560962461667307'.
- Declared stand-in: test_data_meta/TD-TC-036710.step2.reversal.meta.json lists CardDiscretionaryBlockData = '0632' as awaiting_client_value (replaced by expiration date YYMM (follow-on, p.105) of the client's test card, together with its Account Number). The validator reported D-09 X_TD_DIFFERS_FROM_TC: Card Discretionary Block Data is sent although the test case omits it - The test case leaves Card Discretionary Block Data out (method awaiting_client_value), but the file sends '0632'.
- Declared stand-in: test_data_meta/TD-TC-037267.meta.json lists AccountNumber = '5563071405622282' as awaiting_client_value. The validator reported D-09 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5563071405622282'.
- Declared stand-in: test_data_meta/TD-TC-037267.meta.json lists CardDiscretionaryBlockData = '0431' as awaiting_client_value (replaced by data read from the card (p.371) of the client's test card, together with its Account Number). The validator reported D-09 X_TD_DIFFERS_FROM_TC: Card Discretionary Block Data is sent although the test case omits it - The test case leaves Card Discretionary Block Data out (method awaiting_client_value), but the file sends '0431'.
- Declared stand-in: test_data_meta/TD-TC-036888.meta.json lists CardDiscretionaryBlockData = '3206' as awaiting_client_value (replaced by expiration date YYMM (follow-on, p.105) of the client's test card, together with its Account Number). The validator reported D-09 X_TD_DIFFERS_FROM_TC: Card Discretionary Block Data is sent although the test case omits it - The test case leaves Card Discretionary Block Data out (method awaiting_client_value), but the file sends '3206'.
- Declared stand-in: test_data_meta/TD-TC-036802.step1.auth-only.meta.json lists AccountNumber = '5564519033883741' as awaiting_client_value. The validator reported D-06 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5564519033883741'.
- Declared stand-in: test_data_meta/TD-TC-036802.step1.auth-only.meta.json lists CardDiscretionaryBlockData = '29082012922334054910' as awaiting_client_value (replaced by data read from the card (p.371) of the client's test card, together with its Account Number). The validator reported D-06 X_TD_DIFFERS_FROM_TC: Card Discretionary Block Data is sent although the test case omits it - The test case leaves Card Discretionary Block Data out (method awaiting_client_value), but the file sends '29082012922334054910'.
- Declared stand-in: test_data_meta/TD-TC-036787.step2.completion.meta.json lists AccountNumber = '5533296800732900' as awaiting_client_value. The validator reported D-09 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5533296800732900'.
- Declared stand-in: test_data_meta/TD-TC-036787.step2.completion.meta.json lists CardDiscretionaryBlockData = '3109' as awaiting_client_value (replaced by expiration date YYMM (follow-on, p.105) of the client's test card, together with its Account Number). The validator reported D-09 X_TD_DIFFERS_FROM_TC: Card Discretionary Block Data is sent although the test case omits it - The test case leaves Card Discretionary Block Data out (method awaiting_client_value), but the file sends '3109'.
- Declared stand-in: test_data_meta/TD-TC-037056.step1.return.meta.json lists AccountNumber = '5563039341280879' as awaiting_client_value. The validator reported D-06 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5563039341280879'.
- Declared stand-in: test_data_meta/TD-TC-037056.step1.return.meta.json lists CardDiscretionaryBlockData = '29092017693328947510' as awaiting_client_value (replaced by data read from the card (p.371) of the client's test card, together with its Account Number). The validator reported D-06 X_TD_DIFFERS_FROM_TC: Card Discretionary Block Data is sent although the test case omits it - The test case leaves Card Discretionary Block Data out (method awaiting_client_value), but the file sends '29092017693328947510'.

### Acceptance criteria

- Client to supply the value; recalculate the segment length when it is filled in.

**Test data excerpt - [TC-036710](#tc-036710), step 1, `TD-TC-036710.step1.purchase.json` (selected fields, actual then expected):**

```jsonc
// actual - line 14
"AccountNumber": "5560962461667307",
// expected
"AccountNumber": "5560962461667307",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
// actual - line 15
"CardDiscretionaryBlockData": "0632",
// expected
"CardDiscretionaryBlockData": "0632",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
```

<a id="d11"></a>

## Defect 11: Expiry format for stored credentials (entry mode 10) not stated

**Priority:** Medium · **Kind:** To confirm with BUYPASS / SME · **Test cases:** 3 shown (58 in the run) · **Defect id:** S-01 (also in 27-11 (95 test cases))

<details><summary>All 58 test cases of the run with this defect (click to expand)</summary>

[TC-036741](#tc-036741), [TC-036742](#tc-036742), [TC-036743](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L96), [TC-036744](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L97), [TC-036745](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L98), [TC-036746](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L99), [TC-036747](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L100), [TC-036748](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L101), [TC-036749](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L102), [TC-036750](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L103), [TC-036751](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L104), [TC-036752](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L105), [TC-036753](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L106), [TC-036754](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L107), [TC-036755](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L108), [TC-036989](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L318), [TC-036991](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L319), [TC-036992](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L320), [TC-036993](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L321), [TC-036994](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L322), [TC-036996](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L323), [TC-036997](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L324), [TC-036998](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L325), [TC-036999](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L326), [TC-037000](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L327), [TC-037001](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L328), [TC-037002](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L329), [TC-037003](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L330), [TC-037004](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L331), [TC-037005](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L332), [TC-037006](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L333), [TC-037007](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L334), [TC-037008](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L335), [TC-037009](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L336), [TC-037010](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L337), [TC-037011](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L338), [TC-037012](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L339), [TC-037013](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L340), [TC-037014](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L341), [TC-037015](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L342), [TC-037016](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L343), [TC-037017](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L344), [TC-037021](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L345), [TC-037075](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L388), [TC-037076](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L389), [TC-037101](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L406), [TC-037102](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L407), [TC-037121](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L420), [TC-037122](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L421), [TC-037141](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L434), [TC-037142](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L435), [TC-037161](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L448), [TC-037162](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L449), [TC-037181](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L462), [TC-037182](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L463), [TC-037201](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L476), [TC-037202](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L477), [TC-037267](#tc-037267)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-036742](#tc-036742) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L95)) | `pending_sme` | BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-036742.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036742.step1.purchase.json), [TD-TC-036742.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036742.step2.reversal.json) |
| [TC-037267](#tc-037267) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L533)) | `pending_sme` | BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Credential on File Recharge Card Required field Terminal Identifier omitted → declined | Required field Terminal Identifier omitted | [TD-TC-037267.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-037267.json) |
| [TC-036741](#tc-036741) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L94)) | `pending_sme` | BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Credential on File Purchase/Capture → approved | Happy path: Purchase/Capture approved | [TD-TC-036741.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036741.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-036742 | - | Card Discretionary Block Data (entry mode 10 steps) | `0827` | Expiry format for stored credentials is not stated |
| TC-037267 | - | Card Discretionary Block Data (entry mode 10 steps) | `0431` | Expiry format for stored credentials is not stated |
| TC-036741 | - | Card Discretionary Block Data (entry mode 10 steps) | `0227` | Expiry format for stored credentials is not stated |

### Expected behavior

- Confirm the expiry format for entry mode 10 with BUYPASS.

### Why it matters

- The stored-credential steps send the expiry as MMYY, the format for manually entered cards. ATL105 also says that card data the merchant stored is sent as Account Number = YYMM. Entry mode 10 uses stored credentials, and the spec does not say which of the two applies.

### Acceptance criteria

- Confirm with BUYPASS.

**Specification reference (ATL105, word for word):**

- Element 12 Card Discretionary Block Data (Chapter 13), PDF p.372 (printed 13-32): "For a card whose number has been manually entered, the expiration date is in MMYY format" ([ATL105 text line 21761](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L21761))
- Section 10.1.8.2 Track Support Requirements, PDF p.94 (printed 10-15): "The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date (Storage format – YYMM)." ([ATL105 text line 4564](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L4564))

<a id="d12"></a>

## Defect 12: Expected Response Code not stated for a step, or several codes accepted

**Priority:** Medium · **Kind:** Test case issue to correct · **Test cases:** 3 shown (209 in the run) · **Defect id:** C-04 (also in 27-11 (299 test cases))

<details><summary>All 209 test cases of the run with this defect (click to expand)</summary>

[TC-036648](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L7), [TC-036649](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L8), [TC-036650](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L9), [TC-036652](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L11), [TC-036653](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L12), [TC-036654](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L13), [TC-036655](#tc-036655), [TC-036665](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L23), [TC-036666](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L24), [TC-036667](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L25), [TC-036669](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L27), [TC-036670](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L28), [TC-036671](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L29), [TC-036672](#tc-036672), [TC-036676](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L33), [TC-036683](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L40), [TC-036684](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L41), [TC-036685](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L42), [TC-036687](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L44), [TC-036688](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L45), [TC-036689](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L46), [TC-036690](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L47), [TC-036699](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L55), [TC-036700](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L56), [TC-036701](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L57), [TC-036703](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L59), [TC-036704](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L60), [TC-036705](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L61), [TC-036706](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L62), [TC-036715](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L70), [TC-036716](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L71), [TC-036717](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L72), [TC-036719](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L74), [TC-036720](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L75), [TC-036721](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L76), [TC-036722](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L77), [TC-036731](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L85), [TC-036732](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L86), [TC-036733](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L87), [TC-036735](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L89), [TC-036736](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L90), [TC-036737](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L91), [TC-036738](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L92), [TC-036747](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L100), [TC-036748](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L101), [TC-036749](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L102), [TC-036751](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L104), [TC-036752](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L105), [TC-036753](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L106), [TC-036754](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L107), [TC-036763](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L115), [TC-036764](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L116), [TC-036765](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L117), [TC-036767](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L119), [TC-036768](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L120), [TC-036769](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L121), [TC-036770](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L122), [TC-036791](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L142), [TC-036793](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L144), [TC-036794](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L145), [TC-036799](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L150), [TC-036800](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L151), [TC-036831](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L181), [TC-036833](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L183), [TC-036834](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L184), [TC-036839](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L189), [TC-036840](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L190), [TC-036850](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L199), [TC-036869](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L215), [TC-036871](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L217), [TC-036872](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L218), [TC-036875](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L221), [TC-036876](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L222), [TC-036889](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L233), [TC-036907](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L248), [TC-036909](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L250), [TC-036910](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L251), [TC-036913](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L254), [TC-036914](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L255), [TC-036940](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L276), [TC-036942](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L278), [TC-036943](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L279), [TC-036946](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L282), [TC-036947](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L283), [TC-036973](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L304), [TC-036975](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L306), [TC-036976](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L307), [TC-036979](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L310), [TC-036980](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L311), [TC-037005](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L332), [TC-037007](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L334), [TC-037008](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L335), [TC-037011](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L338), [TC-037012](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L339), [TC-037039](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L360), [TC-037041](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L362), [TC-037042](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L363), [TC-037045](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L366), [TC-037046](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L367), [TC-037055](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L374), [TC-037056](#tc-037056), [TC-037057](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L376), [TC-037059](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L377), [TC-037060](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L378), [TC-037061](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L379), [TC-037063](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L380), [TC-037064](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L381), [TC-037066](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L382), [TC-037067](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L383), [TC-037069](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L384), [TC-037070](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L385), [TC-037072](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L386), [TC-037073](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L387), [TC-037075](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L388), [TC-037076](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L389), [TC-037078](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L390), [TC-037079](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L391), [TC-037081](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L392), [TC-037082](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L393), [TC-037083](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L394), [TC-037085](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L395), [TC-037086](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L396), [TC-037087](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L397), [TC-037089](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L398), [TC-037090](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L399), [TC-037092](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L400), [TC-037093](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L401), [TC-037095](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L402), [TC-037096](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L403), [TC-037098](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L404), [TC-037099](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L405), [TC-037101](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L406), [TC-037102](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L407), [TC-037104](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L408), [TC-037105](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L409), [TC-037107](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L410), [TC-037108](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L411), [TC-037112](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L414), [TC-037113](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L415), [TC-037115](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L416), [TC-037116](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L417), [TC-037118](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L418), [TC-037119](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L419), [TC-037121](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L420), [TC-037122](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L421), [TC-037124](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L422), [TC-037125](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L423), [TC-037127](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L424), [TC-037128](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L425), [TC-037132](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L428), [TC-037133](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L429), [TC-037135](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L430), [TC-037136](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L431), [TC-037138](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L432), [TC-037139](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L433), [TC-037141](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L434), [TC-037142](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L435), [TC-037144](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L436), [TC-037145](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L437), [TC-037147](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L438), [TC-037148](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L439), [TC-037152](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L442), [TC-037153](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L443), [TC-037155](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L444), [TC-037156](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L445), [TC-037158](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L446), [TC-037159](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L447), [TC-037161](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L448), [TC-037162](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L449), [TC-037164](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L450), [TC-037165](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L451), [TC-037167](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L452), [TC-037168](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L453), [TC-037172](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L456), [TC-037173](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L457), [TC-037175](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L458), [TC-037176](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L459), [TC-037178](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L460), [TC-037179](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L461), [TC-037181](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L462), [TC-037182](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L463), [TC-037184](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L464), [TC-037185](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L465), [TC-037187](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L466), [TC-037188](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L467), [TC-037192](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L470), [TC-037193](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L471), [TC-037195](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L472), [TC-037196](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L473), [TC-037198](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L474), [TC-037199](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L475), [TC-037201](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L476), [TC-037202](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L477), [TC-037204](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L478), [TC-037205](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L479), [TC-037222](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L495), [TC-037224](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L497), [TC-037226](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L499), [TC-037228](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L501), [TC-037230](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L503), [TC-037232](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L505), [TC-037234](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L507), [TC-037251](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L517), [TC-037252](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L518), [TC-037253](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L519), [TC-037254](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L520), [TC-037255](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L521), [TC-037256](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L522), [TC-037257](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L523)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-036655](#tc-036655) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L14)) | `pending_sme` | BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture -> Purchase Reversal -> Totals Request | [TD-TC-036655.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036655.step1.purchase.json), [TD-TC-036655.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036655.step2.reversal.json), [TD-TC-036655.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036655.step3.totals.json) |
| [TC-036672](#tc-036672) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L30)) | `pending_sme` | BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture -> Purchase Reversal -> Totals Request | [TD-TC-036672.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036672.step1.purchase.json), [TD-TC-036672.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036672.step2.reversal.json), [TD-TC-036672.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036672.step3.totals.json) |
| [TC-037056](#tc-037056) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L375)) | `pending_sme` | BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return approved -> Totals Request | [TD-TC-037056.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-037056.step1.return.json), [TD-TC-037056.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-037056.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-036655 | - | test case record [test_cases.jsonl line 14](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L14) → `step 2 expected_response` | `step 2 expected_response` = `null` | The test case does not state the expected Response Code |
| TC-036672 | - | test case record [test_cases.jsonl line 30](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L30) → `step 2 expected_response` | `step 2 expected_response` = `null` | The test case does not state the expected Response Code |
| TC-037056 | - | test case record [test_cases.jsonl line 375](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L375) → `step 1 expected_response` | `step 1 expected_response` = `null` | The test case does not state the expected Response Code |

### Expected behavior

- State the expected Response Code for this transaction type (from BUYPASS or a reference run).

### Why it matters

- The expected response is left open ('?'), so a run cannot pass or fail on the Response Code. Element 83 has a separate approval code for each kind of transaction.

### Acceptance criteria

- State the expected Response Code (from BUYPASS or a reference run).

**Specification reference (ATL105, word for word):**

- Element 83 Response Code (Chapter 13), PDF p.404 (printed 13-64): "0 Approved—Purchase/Capture" ([ATL105 text line 23207](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L23207))
- Element 83 Response Code (Chapter 13), PDF p.404 (printed 13-64): "2 Approved—Authorization only" ([ATL105 text line 23210](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L23210))

<a id="d13"></a>

## Defect 13: Totals Request device versions are generated placeholders

**Priority:** Medium · **Kind:** Awaiting client input / run-time value · **Test cases:** 5 shown (86 in the run) · **Defect id:** I-05 (also in 27-11 (74 test cases))

<details><summary>All 86 test cases of the run with this defect (click to expand)</summary>

[TC-036655](#tc-036655), [TC-036656](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L15), [TC-036672](#tc-036672), [TC-036673](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L31), [TC-036690](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L47), [TC-036691](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L48), [TC-036706](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L62), [TC-036707](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L63), [TC-036722](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L77), [TC-036723](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L78), [TC-036738](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L92), [TC-036739](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L93), [TC-036754](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L107), [TC-036755](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L108), [TC-036770](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L122), [TC-036771](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L123), [TC-036800](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L151), [TC-036801](#tc-036801), [TC-036802](#tc-036802), [TC-036840](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L190), [TC-036841](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L191), [TC-036842](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L192), [TC-036876](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L222), [TC-036877](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L223), [TC-036878](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L224), [TC-036914](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L255), [TC-036915](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L256), [TC-036916](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L257), [TC-036947](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L283), [TC-036948](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L284), [TC-036949](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L285), [TC-036980](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L311), [TC-036981](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L312), [TC-036982](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L313), [TC-037012](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L339), [TC-037013](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L340), [TC-037014](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L341), [TC-037046](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L367), [TC-037047](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L368), [TC-037048](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L369), [TC-037056](#tc-037056), [TC-037060](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L378), [TC-037064](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L381), [TC-037067](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L383), [TC-037070](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L385), [TC-037073](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L387), [TC-037076](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L389), [TC-037079](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L391), [TC-037082](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L393), [TC-037086](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L396), [TC-037090](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L399), [TC-037093](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L401), [TC-037096](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L403), [TC-037099](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L405), [TC-037102](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L407), [TC-037105](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L409), [TC-037108](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L411), [TC-037113](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L415), [TC-037116](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L417), [TC-037119](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L419), [TC-037122](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L421), [TC-037125](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L423), [TC-037128](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L425), [TC-037133](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L429), [TC-037136](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L431), [TC-037139](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L433), [TC-037142](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L435), [TC-037145](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L437), [TC-037148](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L439), [TC-037153](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L443), [TC-037156](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L445), [TC-037159](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L447), [TC-037162](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L449), [TC-037165](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L451), [TC-037168](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L453), [TC-037173](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L457), [TC-037176](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L459), [TC-037179](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L461), [TC-037182](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L463), [TC-037185](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L465), [TC-037188](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L467), [TC-037193](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L471), [TC-037196](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L473), [TC-037199](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L475), [TC-037202](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L477), [TC-037205](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L479)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-036655](#tc-036655) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L14)) | `pending_sme` | BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture -> Purchase Reversal -> Totals Request | [TD-TC-036655.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036655.step1.purchase.json), [TD-TC-036655.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036655.step2.reversal.json), [TD-TC-036655.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036655.step3.totals.json) |
| [TC-036672](#tc-036672) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L30)) | `pending_sme` | BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture -> Purchase Reversal -> Totals Request | [TD-TC-036672.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036672.step1.purchase.json), [TD-TC-036672.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036672.step2.reversal.json), [TD-TC-036672.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036672.step3.totals.json) |
| [TC-036802](#tc-036802) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L153)) | `pending_sme` | BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only, then Totals Request (totals include it) → approved | Running total / state: Authorization Only approved -> Totals Request | [TD-TC-036802.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036802.step1.auth-only.json), [TD-TC-036802.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036802.step2.totals.json) |
| [TC-036801](#tc-036801) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L152)) | `pending_sme` | BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-036801.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036801.step1.auth-only.json), [TD-TC-036801.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036801.step2.completion.json), [TD-TC-036801.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036801.step3.totals.json) |
| [TC-037056](#tc-037056) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L375)) | `pending_sme` | BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return approved -> Totals Request | [TD-TC-037056.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-037056.step1.return.json), [TD-TC-037056.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-037056.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-036655 | 3 | [TD-TC-036655.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036655.step3.totals.json#L5) → `Totals Data Segment` | `57IGUO8K, 2BKE2I93, L7Y1AMQS` | The device version fields of the Totals Request are generated values |
| TC-036672 | 3 | [TD-TC-036672.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036672.step3.totals.json#L5) → `Totals Data Segment` | `6541L3W1, 5LBXHTPG, S9GVYCLZ` | The device version fields of the Totals Request are generated values |
| TC-036802 | 2 | [TD-TC-036802.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036802.step2.totals.json#L5) → `Totals Data Segment` | `SA1072LK, CCV3RIU2, 44SFGT0Y` | The device version fields of the Totals Request are generated values |
| TC-036801 | 3 | [TD-TC-036801.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036801.step3.totals.json#L5) → `Totals Data Segment` | `CXSFQEKY, ADSLQLVO, HIVSP2ZF` | The device version fields of the Totals Request are generated values |
| TC-037056 | 2 | [TD-TC-037056.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-037056.step2.totals.json#L5) → `Totals Data Segment` | `YDVOYBHL, 8PH28981, 7C65BCW2` | The device version fields of the Totals Request are generated values |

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

**Test data excerpt - [TC-036655](#tc-036655), step 3, `TD-TC-036655.step3.totals.json` (selected fields, actual then expected):**

```jsonc
// actual - line 5
"Totals Data Segment": {
// expected
"Totals Data Segment": {  // I-05: Use the versions of the certified device that runs the test.; D-01: Leave out the CC bucket and send Grand Total 00000000
```

<a id="d14"></a>

## Defect 14: Other points to confirm

**Priority:** Medium · **Kind:** To confirm with BUYPASS / SME · **Test cases:** 2 shown (22 in the run) · **Defect id:** S-05 (also in 27-11 (76 test cases))

<details><summary>All 22 test cases of the run with this defect (click to expand)</summary>

[TC-036787](#tc-036787), [TC-036788](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L139), [TC-036792](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L143), [TC-036793](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L144), [TC-036794](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L145), [TC-036795](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L146), [TC-036796](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L147), [TC-036797](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L148), [TC-036798](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L149), [TC-036801](#tc-036801), [TC-036807](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L158), [TC-036826](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L176), [TC-036827](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L177), [TC-036832](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L182), [TC-036833](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L183), [TC-036834](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L184), [TC-036835](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L185), [TC-036836](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L186), [TC-036837](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L187), [TC-036838](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L188), [TC-036841](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L191), [TC-036845](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L195)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-036787](#tc-036787) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L138)) | `pending_sme` | BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) | Single rule broken: Authorization Only -> Purchase/Capture with Sequence Number not matching the original -> declined | [TD-TC-036787.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036787.step1.auth-only.json), [TD-TC-036787.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036787.step2.completion.json) |
| [TC-036801](#tc-036801) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L152)) | `pending_sme` | BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-036801.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036801.step1.auth-only.json), [TD-TC-036801.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036801.step2.completion.json), [TD-TC-036801.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036801.step3.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-036787 | 2 | TD-TC-036787.step2.completion.json | `(absent)` | The completion of an EMV authorization carries no chip data |
| TC-036801 | 2 | TD-TC-036801.step2.completion.json | `(absent)` | The completion of an EMV authorization carries no chip data |

### Expected behavior

- Confirm with BUYPASS whether a completion of an EMV authorization is sent without Segment 130.

### Why it matters

- ATL105 says EMV data is not required on reversal transactions, but it says nothing about completions. The completion is a preauthorized Purchase/Capture (it carries the authorization's Approval Number).

### Acceptance criteria

- Confirm with BUYPASS / SME.

**Specification reference (ATL105, word for word):**

- Section 10.14.2.4 Supported Transaction Types (EMV), PDF p.161 (printed 10-82): "EMV data is not required on Reversal transactions." ([ATL105 text line 7663](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L7663))
- Element 5 Approval Number (Chapter 13), PDF p.368 (printed 13-28): "If it is included in a Purchase Request, then the Purchase Request is considered preauthorized, and BUYPASS does not go out for authorization." ([ATL105 text line 21570](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L21570))

<a id="d15"></a>

## Defect 15: Totals: Authorization Only (AO) bucket after the flow

**Priority:** Medium · **Kind:** To confirm with BUYPASS / SME · **Test cases:** 1 shown (8 in the run) · **Defect id:** S-02 (also in 27-11 (10 test cases))

<details><summary>All 8 test cases of the run with this defect (click to expand)</summary>

[TC-036801](#tc-036801), [TC-036841](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L191), [TC-036877](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L223), [TC-036915](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L256), [TC-036948](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L284), [TC-036981](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L312), [TC-037013](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L340), [TC-037047](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L368)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-036801](#tc-036801) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L152)) | `pending_sme` | BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-036801.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036801.step1.auth-only.json), [TD-TC-036801.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036801.step2.completion.json), [TD-TC-036801.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036801.step3.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-036801 | 3 | [TD-TC-036801.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036801.step3.totals.json#L5) → `Totals Data Segment` | `CC  ` | The Authorization Only step has no AO bucket in the totals |

### Expected behavior

- Confirm with BUYPASS whether the AO bucket is sent after the authorization is completed.

### Why it matters

- Section 12.6 lists Preauthorization (AO) as bucket 4, and the grand total leaves the AO bucket out. This flow has an approved Authorization Only, but only the CC bucket is sent. ATL105 says cancellations subtract from the AO bucket; it does not say whether a completed authorization stays in it.

### Acceptance criteria

- Confirm with BUYPASS.

**Specification reference (ATL105, word for word):**

- Section 12.6 Totals Data Segment, PDF p.237 (printed 12-20): "Field Nos. 15–17 are sent up to a maximum of 18 times—once for each of the following card types—in the order shown and only when data occurs for a card type." ([ATL105 text line 13692](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L13692))
- Section 9.2 Local Totals, PDF p.72 (printed 9-8): "The grand total includes all transactions except the non-financial transactions grouped in the following categories: • AO—Authorization only" ([ATL105 text line 3719](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L3719))

**Test data excerpt - [TC-036801](#tc-036801), step 3, `TD-TC-036801.step3.totals.json` (selected fields, actual then expected):**

```jsonc
// actual - line 5
"Totals Data Segment": {
// expected
"Totals Data Segment": {  // I-05: Use the versions of the certified device that runs the test.; D-01: Count 00001, amount 00001500, grand total 00001500; S-02: Confirm with BUYPASS whether the AO bucket is sent after the authorization is completed.
```

<a id="d16"></a>

## Defect 16: Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts

**Priority:** Medium · **Kind:** To confirm with BUYPASS / SME · **Test cases:** 1 shown (8 in the run) · **Defect id:** S-06 (also in 27-11 (8 test cases))

<details><summary>All 8 test cases of the run with this defect (click to expand)</summary>

[TC-037056](#tc-037056), [TC-037060](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L378), [TC-037064](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L381), [TC-037067](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L383), [TC-037070](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L385), [TC-037073](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L387), [TC-037076](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L389), [TC-037079](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L391)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-037056](#tc-037056) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L375)) | `pending_sme` | BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return approved -> Totals Request | [TD-TC-037056.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-037056.step1.return.json), [TD-TC-037056.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-037056.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-037056 | 2 | [TD-TC-037056.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-037056.step2.totals.json#L5) → `Totals Data Segment` | `count 00001, amount 00000000, grand total 00000000` | The totals do not match the transactions of the flow |

### Expected behavior

- Confirm with BUYPASS how a negative net amount is reported in the Totals Request.

### Why it matters

- Section 9.2: a Merchandise Return increases the count and decreases the dollar amount, so the card bucket nets to count 00001 and amount -$15.00. Card Type Total Amount (Element 15) is a fixed-length unsigned 8-digit amount and ATL105 does not say how a negative net amount is sent; the file sends 00000000.

### Acceptance criteria

- Confirm with BUYPASS how a negative net amount is reported in the Totals Request.

**Specification reference (ATL105, word for word):**

- Section 9.2 Local Totals, PDF p.72 (printed 9-8): "A Merchandise Return increases the count and decreases the dollar amount for the corresponding category as well as the grand total." ([ATL105 text line 3733](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L3733))
- Element 15 Card Type Total Amount (Chapter 13), PDF p.374 (printed 13-34): "Fixed length of eight digits with two assumed decimal places" ([ATL105 text line 21868](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L21868))

**Test data excerpt - [TC-037056](#tc-037056), step 2, `TD-TC-037056.step2.totals.json` (selected fields, actual then expected):**

```jsonc
// actual - line 5
"Totals Data Segment": {
// expected
"Totals Data Segment": {  // I-05: Use the versions of the certified device that runs the test.; S-06: Confirm with BUYPASS how a negative net amount is reported in the Totals Request.
```

<a id="d17"></a>

## Defect 17: ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context

**Priority:** Low · **Kind:** Citation issue · **Test cases:** 3 shown (37 in the run) · **Defect id:** Q-03 (also in 27-11 (95 test cases))

<details><summary>All 37 test cases of the run with this defect (click to expand)</summary>

[TC-036774](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L125), [TC-036780](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L131), [TC-036781](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L132), [TC-036789](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L140), [TC-036813](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L163), [TC-036819](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L169), [TC-036820](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L170), [TC-036828](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L178), [TC-036852](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L201), [TC-036859](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L206), [TC-036867](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L214), [TC-036890](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L234), [TC-036897](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L239), [TC-036905](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L247), [TC-036923](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L262), [TC-036930](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L267), [TC-036938](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L275), [TC-036956](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L290), [TC-036963](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L295), [TC-036971](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L303), [TC-036989](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L318), [TC-036996](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L323), [TC-037004](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L331), [TC-037022](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L346), [TC-037029](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L351), [TC-037037](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L359), [TC-037265](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L531), [TC-037266](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L532), [TC-037267](#tc-037267), [TC-037268](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L534), [TC-037269](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L535), [TC-037270](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L536), [TC-037272](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L537), [TC-037273](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L538), [TC-037275](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L540), [TC-037276](#tc-037276), [TC-037277](#tc-037277)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-037267](#tc-037267) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L533)) | `pending_sme` | BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Credential on File Recharge Card Required field Terminal Identifier omitted → declined | Required field Terminal Identifier omitted | [TD-TC-037267.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-037267.json) |
| [TC-037276](#tc-037276) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L541)) | `pending_sme` | BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS EMV Contactless Chip Balance Inquiry Account Number one byte over its documented maximum length (24) → declined | Account Number one byte over its documented maximum length (24) | [TD-TC-037276.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-037276.json) |
| [TC-037277](#tc-037277) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L542)) | `pending_sme` | BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS EMV Contactless Chip Purchase/Capture Account Number exactly at its documented maximum length (24 bytes) is accepted → approved | Account Number exactly at its documented maximum length (24 bytes) is accepted | [TD-TC-037277.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-037277.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-037267 | - | test case record [test_cases.jsonl line 533](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L533) → `spec_basis[0]` | `spec_basis[0]` = p.637: "Transaction The Terminal Transaction Number should be unique for each Number Original Auth (aka Estimated Auth). This field should be sent with the same value for all subsequent transactions tied to this original" | The quote cited for p.637 is not word-for-word in ATL105 |
| TC-037267 | - | test case record [test_cases.jsonl line 533](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L533) → `spec_basis[1]` | `spec_basis[1]` = `p.417: "Terminal Identifier: AN max 22"` | The quote cited for p.417 is not word-for-word in ATL105 |
| TC-037276 | - | test case record [test_cases.jsonl line 541](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L541) → `spec_basis[1]` | `spec_basis[1]` = `p.363: "Account Number: ANS max 24"` | The quote cited for p.363 is not word-for-word in ATL105 |
| TC-037277 | - | test case record [test_cases.jsonl line 542](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L542) → `spec_basis[1]` | `spec_basis[1]` = `p.363: "Account Number: ANS max 24"` | The quote cited for p.363 is not word-for-word in ATL105 |

### Expected behavior

- Quote the text exactly as it appears on the page.
- Quote the text exactly as it appears: "The Terminal Identifier must be assigned by and set up at BUYPASS.".

### Why it matters

- The test case quotes "Transaction The Terminal Transaction Number should be unique for each Number Original Auth (aka Estimated Auth). This field should be sent with the same value for all subsequent transactions tied to this original" for p.637. Not word-for-word: all its words are on the cited page, but not in this form.

**BA explanation:** "Some quotes the generator wrote into the test cases cite the wrong page, give no page, or are not ATL105 text. They do not change the request, but a reviewer following the citation will not find the rule."

### Acceptance criteria

- Every spec_basis quote is ATL105 text, word for word, on the cited page and about this transaction.

**Specification reference (ATL105, word for word):**

- Element 102 Terminal Identifier (Chapter 13), PDF p.417 (printed 13-77): "The Terminal Identifier must be assigned by and set up at BUYPASS." ([ATL105 text line 23795](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L23795))

<a id="not-defects"></a>

## Not defects (shown so they are not raised again)

One row per kind of finding with its first example; each test case section below lists its own.

| Kind | Finding (first example) | Test cases | Actual | Where | Why it is correct |
|---|---|---|---|---|---|
| Information | Join Account Number and expiry with '=' in the wire message | [TC-036710](#tc-036710), [TC-036726](#tc-036726), [TC-036643](#tc-036643), [TC-036742](#tc-036742), [TC-036655](#tc-036655), [TC-036672](#tc-036672), [TC-036888](#tc-036888), [TC-036787](#tc-036787), [TC-036801](#tc-036801) | `5560962461667307 / 0632` | [TD-TC-036710.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036710.step2.reversal.json#L14), [TD-TC-036710.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036710.step2.reversal.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5560962461667307=0632. No change in the test data. |
| Intended violation of a negative test (correct) | Step 2: same sequence number as the original - check failed | [TC-036710](#tc-036710), [TC-036726](#tc-036726), [TC-036643](#tc-036643), [TC-036742](#tc-036742), [TC-036787](#tc-036787) | `000002` | [TD-TC-036710.step2.reversal.json line 22](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036710.step2.reversal.json#L22) → `Standard Message Data Segment → SequenceNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `367101`). |
| Intended violation of a negative test (correct) | Terminal Identifier is empty | [TC-037267](#tc-037267), [TC-036888](#tc-036888) | `(empty)` | [TD-TC-037267.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-037267.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `Populate Terminal Identifier.`). |
| Intended violation of a negative test (correct) | Account Number is not valid | [TC-037276](#tc-037276) | `AAAAAAAAAAAAAAAAAAAAAAAAA` | [TD-TC-037276.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-037276.json#L14) → `Standard Message Data Segment → AccountNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule).`). |

<a id="test-data"></a>

## Test data - actual and expected, per test case

For each test case: its findings (actual value, where it is, what it should be), the test data as delivered (click to expand) and the expected test data - the same file with every change; each changed line ends with a `//` comment naming the defect id. Values in `<...>` must come from the client, BUYPASS or the previous response.

<a id="tc-036710"></a>

### TC-036710 (BR61_TS5_TC2) - Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined

**Test name:** BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm). **What the test does:** step 1 sends `0078` (POS Purchase/Capture), expected Response Code `0`; step 2 sends `8078` (Purchase reversal), expected Response Code `1`.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 65](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L65) · **Every field against ATL105:** [Result_MD_Folder/TC-036710.md](Result_MD_Folder/TC-036710.md) · **Step-by-step guide:** [TC-036710-Manual-Validation.md](Manual%20Validation/TC-036710-Manual-Validation.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Prompt Code is not valid | Test data defect | `0078` | [TD-TC-036710.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036710.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E. |
| D-09 | Prompt Code is not valid | Test data defect | `8078` | [TD-TC-036710.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036710.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '8' = Purchase reversal; Card Type '078' = see Appendix E. |
| D-16 | Card Discretionary Block Data is not valid | Test data defect | `0632` | [TD-TC-036710.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036710.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `CardDiscretionaryBlockData` = `3206` - the expiry as YYMM (the original's MMYY `0632` with month and year swapped), as every follow-on transaction sends it. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-036710.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036710.step1.purchase.json#L9), [TD-TC-036710.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036710.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5560962461667307` | [TD-TC-036710.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036710.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `0632` | [TD-TC-036710.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036710.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5560962461667307` | [TD-TC-036710.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036710.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `0632` | [TD-TC-036710.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036710.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| N-01 | Step 2: same sequence number as the original - check failed | Intended violation of a negative test (correct) | `000002` | [TD-TC-036710.step2.reversal.json line 22](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036710.step2.reversal.json#L22) → `Standard Message Data Segment → SequenceNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `367101`). |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5560962461667307 / 0632` | [TD-TC-036710.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036710.step2.reversal.json#L14), [TD-TC-036710.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036710.step2.reversal.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5560962461667307=0632. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-036710.step1.purchase.json (click to expand)</summary>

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
        "CardType": "078"
      },
      "AccountNumber": "5560962461667307",
      "CardDiscretionaryBlockData": "0632",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "367101",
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

<details open><summary>Test data - expected, step 1: TD-TC-036710.step1.purchase.json (changed lines end with //)</summary>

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
      "PromptCode": {  // D-09: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E.
        "TransactionType": "0",
        "CardType": "078"
      },
      "AccountNumber": "5560962461667307",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "0632",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "367101",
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

<details><summary>Test data - actual, step 2: TD-TC-036710.step2.reversal.json (click to expand)</summary>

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
        "CardType": "078"
      },
      "AccountNumber": "5560962461667307",
      "CardDiscretionaryBlockData": "0632",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",
      "ApprovalNumber": "KAQ5J3",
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

<details open><summary>Test data - expected, step 2: TD-TC-036710.step2.reversal.json (changed lines end with //)</summary>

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
      "PromptCode": {  // D-09: A value that meets: Transaction Type '8' = Purchase reversal; Card Type '078' = see Appendix E.
        "TransactionType": "8",
        "CardType": "078"
      },
      "AccountNumber": "5560962461667307",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "3206",  // INFO: the wire message sends AccountNumber '=' this value: 5560962461667307=0632; D-16: expiry as YYMM - the original's MMYY 0632 with month and year swapped (follow-on transaction, Section 10.1.8.2); I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",  // N-01: different from step 1 ('367101') on purpose - the rule this negative test breaks; keep
      "ApprovalNumber": "KAQ5J3",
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

<a id="tc-036726"></a>

### TC-036726 (BR61_TS6_TC2) - Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined

**Test name:** BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm). **What the test does:** step 1 sends `0078` (POS Purchase/Capture), expected Response Code `0`; step 2 sends `8078` (Purchase reversal), expected Response Code `1`.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 80](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L80) · **Every field against ATL105:** [Result_MD_Folder/TC-036726.md](Result_MD_Folder/TC-036726.md) · **Step-by-step guide:** [TC-036726-Manual-Validation.md](Manual%20Validation/TC-036726-Manual-Validation.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Prompt Code is not valid | Test data defect | `0078` | [TD-TC-036726.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036726.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E. |
| D-09 | Prompt Code is not valid | Test data defect | `8078` | [TD-TC-036726.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036726.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '8' = Purchase reversal; Card Type '078' = see Appendix E. |
| D-16 | Card Discretionary Block Data is not valid | Test data defect | `0129` | [TD-TC-036726.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036726.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `CardDiscretionaryBlockData` = `2901` - the expiry as YYMM (the original's MMYY `0129` with month and year swapped), as every follow-on transaction sends it. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-036726.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036726.step1.purchase.json#L9), [TD-TC-036726.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036726.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5533042951046348` | [TD-TC-036726.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036726.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `0129` | [TD-TC-036726.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036726.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5533042951046348` | [TD-TC-036726.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036726.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `0129` | [TD-TC-036726.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036726.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| N-01 | Step 2: same sequence number as the original - check failed | Intended violation of a negative test (correct) | `000002` | [TD-TC-036726.step2.reversal.json line 22](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036726.step2.reversal.json#L22) → `Standard Message Data Segment → SequenceNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `367261`). |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5533042951046348 / 0129` | [TD-TC-036726.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036726.step2.reversal.json#L14), [TD-TC-036726.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036726.step2.reversal.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5533042951046348=0129. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-036726.step1.purchase.json (click to expand)</summary>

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
        "CardType": "078"
      },
      "AccountNumber": "5533042951046348",
      "CardDiscretionaryBlockData": "0129",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "367261",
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

<details open><summary>Test data - expected, step 1: TD-TC-036726.step1.purchase.json (changed lines end with //)</summary>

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
      "PromptCode": {  // D-09: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E.
        "TransactionType": "0",
        "CardType": "078"
      },
      "AccountNumber": "5533042951046348",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "0129",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "367261",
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

<details><summary>Test data - actual, step 2: TD-TC-036726.step2.reversal.json (click to expand)</summary>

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
        "CardType": "078"
      },
      "AccountNumber": "5533042951046348",
      "CardDiscretionaryBlockData": "0129",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",
      "ApprovalNumber": "VVUCYR",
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

<details open><summary>Test data - expected, step 2: TD-TC-036726.step2.reversal.json (changed lines end with //)</summary>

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
      "PromptCode": {  // D-09: A value that meets: Transaction Type '8' = Purchase reversal; Card Type '078' = see Appendix E.
        "TransactionType": "8",
        "CardType": "078"
      },
      "AccountNumber": "5533042951046348",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "2901",  // INFO: the wire message sends AccountNumber '=' this value: 5533042951046348=0129; D-16: expiry as YYMM - the original's MMYY 0129 with month and year swapped (follow-on transaction, Section 10.1.8.2); I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",  // N-01: different from step 1 ('367261') on purpose - the rule this negative test breaks; keep
      "ApprovalNumber": "VVUCYR",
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

<a id="tc-036643"></a>

### TC-036643 (BR61_TS1_TC3) - Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined

**Test name:** BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm). **What the test does:** step 1 sends `0078` (POS Purchase/Capture), expected Response Code `0`; step 2 sends `8078` (Purchase reversal), expected Response Code `1`.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 2](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L2) · **Every field against ATL105:** [Result_MD_Folder/TC-036643.md](Result_MD_Folder/TC-036643.md) · **Step-by-step guide:** [TC-036643-Manual-Validation.md](Manual%20Validation/TC-036643-Manual-Validation.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Prompt Code is not valid | Test data defect | `0078` | [TD-TC-036643.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036643.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E. |
| D-09 | Prompt Code is not valid | Test data defect | `8078` | [TD-TC-036643.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036643.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '8' = Purchase reversal; Card Type '078' = see Appendix E. |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-036643.step1.purchase.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036643.step1.purchase.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=11E0A467BE037E96, 9F36=7712, 9F37=77694FF0, 95=8000008000` | [TD-TC-036643.step1.purchase.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036643.step1.purchase.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-036643.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036643.step1.purchase.json#L9), [TD-TC-036643.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036643.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5562713501364415` | [TD-TC-036643.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036643.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `27032011089253675610` | [TD-TC-036643.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036643.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5562713501364415` | [TD-TC-036643.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036643.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `2703` | [TD-TC-036643.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036643.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| N-01 | Step 2: same sequence number as the original - check failed | Intended violation of a negative test (correct) | `000002` | [TD-TC-036643.step2.reversal.json line 22](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036643.step2.reversal.json#L22) → `Standard Message Data Segment → SequenceNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `366431`). |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5562713501364415 / 2703` | [TD-TC-036643.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036643.step2.reversal.json#L14), [TD-TC-036643.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036643.step2.reversal.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5562713501364415=2703. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-036643.step1.purchase.json (click to expand)</summary>

```json
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "088",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "078"
      },
      "AccountNumber": "5562713501364415",
      "CardDiscretionaryBlockData": "27032011089253675610",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "366431",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "042",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "051"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        },
        {
          "VariableInformationIndicator": "030",
          "VariableInformationLength": "010",
          "VariableInformation": "0100000004"
        }
      ]
    },
    "EMV Request Data Segment": {
      "SegmentType": "130",
      "SegmentLength": "0204",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "001",
      "EMVChipDataLength": "147",
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601209C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260811E0A467BE037E969F2701809F3303E0F0C89F34035E03029F3501229F360277129F370477694FF09F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-036643.step1.purchase.json (changed lines end with //)</summary>

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "088",  // I-01: recalculate: 075 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {  // D-09: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E.
        "TransactionType": "0",
        "CardType": "078"
      },
      "AccountNumber": "5562713501364415",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "27032011089253675610",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "366431",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "042",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "051"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        },
        {
          "VariableInformationIndicator": "030",
          "VariableInformationLength": "010",
          "VariableInformation": "0100000004"
        }
      ]
    },
    "EMV Request Data Segment": {
      "SegmentType": "130",
      "SegmentLength": "0204",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "001",
      "EMVChipDataLength": "147",
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601209C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260811E0A467BE037E969F2701809F3303E0F0C89F34035E03029F3501229F360277129F370477694FF09F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-036643.step2.reversal.json (click to expand)</summary>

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
        "CardType": "078"
      },
      "AccountNumber": "5562713501364415",
      "CardDiscretionaryBlockData": "2703",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",
      "ApprovalNumber": "3TO0BM",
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
          "VariableInformation": "051"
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

<details open><summary>Test data - expected, step 2: TD-TC-036643.step2.reversal.json (changed lines end with //)</summary>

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
      "PromptCode": {  // D-09: A value that meets: Transaction Type '8' = Purchase reversal; Card Type '078' = see Appendix E.
        "TransactionType": "8",
        "CardType": "078"
      },
      "AccountNumber": "5562713501364415",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "2703",  // INFO: the wire message sends AccountNumber '=' this value: 5562713501364415=2703; I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",  // N-01: different from step 1 ('366431') on purpose - the rule this negative test breaks; keep
      "ApprovalNumber": "3TO0BM",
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
          "VariableInformation": "051"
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

<a id="tc-036742"></a>

### TC-036742 (BR61_TS7_TC2) - Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined

**Test name:** BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm). **What the test does:** step 1 sends `0078` (POS Purchase/Capture), expected Response Code `0`; step 2 sends `8078` (Purchase reversal), expected Response Code `1`.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 95](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L95) · **Every field against ATL105:** [Result_MD_Folder/TC-036742.md](Result_MD_Folder/TC-036742.md) · **Step-by-step guide:** [TC-036742-Manual-Validation.md](Manual%20Validation/TC-036742-Manual-Validation.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Prompt Code is not valid | Test data defect | `0078` | [TD-TC-036742.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036742.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E. |
| D-09 | The Credential on File indicators are missing | Test data defect | `tables sent: 005, 031, 030, 032, 049` | [TD-TC-036742.step1.purchase.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036742.step1.purchase.json#L27) → `Variable Information Data Segment` | Add Table 056 sub-table 09 (MasterCard MIT/CIT category). |
| D-09 | Prompt Code is not valid | Test data defect | `8078` | [TD-TC-036742.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036742.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '8' = Purchase reversal; Card Type '078' = see Appendix E. |
| D-16 | Card Discretionary Block Data is not valid | Test data defect | `0827` | [TD-TC-036742.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036742.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `CardDiscretionaryBlockData` = `2708` - the expiry as YYMM (the original's MMYY `0827` with month and year swapped), as every follow-on transaction sends it. |
| D-09 | The Credential on File indicators are missing | Test data defect | `tables sent: 005, 031, 030, 032, 049` | [TD-TC-036742.step2.reversal.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036742.step2.reversal.json#L27) → `Variable Information Data Segment` | Add Table 056 sub-table 09 (MasterCard MIT/CIT category). |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-036742.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036742.step1.purchase.json#L9), [TD-TC-036742.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036742.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5533371589373299` | [TD-TC-036742.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036742.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `0827` | [TD-TC-036742.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036742.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5533371589373299` | [TD-TC-036742.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036742.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `0827` | [TD-TC-036742.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036742.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| S-01 | Expiry format for stored credentials is not stated | To confirm with BUYPASS / SME | `0827` | Card Discretionary Block Data (entry mode 10 steps) | Confirm the expiry format for entry mode 10 with BUYPASS. |
| N-01 | Step 2: same sequence number as the original - check failed | Intended violation of a negative test (correct) | `000002` | [TD-TC-036742.step2.reversal.json line 22](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036742.step2.reversal.json#L22) → `Standard Message Data Segment → SequenceNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `367421`). |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5533371589373299 / 0827` | [TD-TC-036742.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036742.step2.reversal.json#L14), [TD-TC-036742.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036742.step2.reversal.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5533371589373299=0827. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-036742.step1.purchase.json (click to expand)</summary>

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
        "CardType": "078"
      },
      "AccountNumber": "5533371589373299",
      "CardDiscretionaryBlockData": "0827",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "367421",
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

<details open><summary>Test data - expected, step 1: TD-TC-036742.step1.purchase.json (changed lines end with //)</summary>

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
      "PromptCode": {  // D-09: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E.
        "TransactionType": "0",
        "CardType": "078"
      },
      "AccountNumber": "5533371589373299",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "0827",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "367421",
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

<details><summary>Test data - actual, step 2: TD-TC-036742.step2.reversal.json (click to expand)</summary>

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
        "CardType": "078"
      },
      "AccountNumber": "5533371589373299",
      "CardDiscretionaryBlockData": "0827",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",
      "ApprovalNumber": "6H2DEC",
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

<details open><summary>Test data - expected, step 2: TD-TC-036742.step2.reversal.json (changed lines end with //)</summary>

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
      "PromptCode": {  // D-09: A value that meets: Transaction Type '8' = Purchase reversal; Card Type '078' = see Appendix E.
        "TransactionType": "8",
        "CardType": "078"
      },
      "AccountNumber": "5533371589373299",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "2708",  // INFO: the wire message sends AccountNumber '=' this value: 5533371589373299=0827; D-16: expiry as YYMM - the original's MMYY 0827 with month and year swapped (follow-on transaction, Section 10.1.8.2); I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",  // N-01: different from step 1 ('367421') on purpose - the rule this negative test breaks; keep
      "ApprovalNumber": "6H2DEC",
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

<a id="tc-037267"></a>

### TC-037267 (BR61_TS61_TC1) - Required field Terminal Identifier omitted

**Test name:** BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Credential on File Recharge Card Required field Terminal Identifier omitted → declined. **What the test does:** step 1 sends `Q078` (Recharge Card), expected Response Code `1`.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 533](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L533) · **Every field against ATL105:** [Result_MD_Folder/TC-037267.md](Result_MD_Folder/TC-037267.md) · **Step-by-step guide:** [TC-037267-Manual-Validation.md](Manual%20Validation/TC-037267-Manual-Validation.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Prompt Code is not valid | Test data defect | `Q078` | [TD-TC-037267.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-037267.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type 'Q' = Recharge Card; Card Type '078' = see Appendix E. |
| D-09 | Table 030 (POS Condition Code) is missing | Test data defect | `tables sent: 005, 031` | [TD-TC-037267.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-037267.json#L27) → `Variable Information Data Segment` | Add Table 030 (10 digits, values from Appendix Q) for the certified terminal. |
| D-09 | The Credential on File indicators are missing | Test data defect | `tables sent: 005, 031` | [TD-TC-037267.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-037267.json#L27) → `Variable Information Data Segment` | Add Table 032 sub-table 08 = 'C' (Credential on File); Table 049 sub-table 02 (Transaction Initiation Indicator 'C' or 'M'); Table 056 sub-table 09 (MasterCard MIT/CIT category). |
| Q-03 | The quote cited for p.637 is not word-for-word in ATL105 | Citation issue | `spec_basis[0]` = p.637: "Transaction The Terminal Transaction Number should be unique for each Number Original Auth (aka Estimated Auth). This field should be sent with the same value for all subsequent transactions tied to this original" | test case record [test_cases.jsonl line 533](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L533) → `spec_basis[0]` | Quote the text exactly as it appears on the page. |
| Q-03 | The quote cited for p.417 is not word-for-word in ATL105 | Citation issue | `spec_basis[1]` = `p.417: "Terminal Identifier: AN max 22"` | test case record [test_cases.jsonl line 533](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L533) → `spec_basis[1]` | Quote the text exactly as it appears: "The Terminal Identifier must be assigned by and set up at BUYPASS.". |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5563071405622282` | [TD-TC-037267.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-037267.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `0431` | [TD-TC-037267.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-037267.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| S-01 | Expiry format for stored credentials is not stated | To confirm with BUYPASS / SME | `0431` | Card Discretionary Block Data (entry mode 10 steps) | Confirm the expiry format for entry mode 10 with BUYPASS. |
| C-07 | The 'different terminal' is a generated value not set up at BUYPASS | To confirm with BUYPASS / SME | `None` | [TD-TC-037267.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-037267.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Use a second real terminal of the same merchant. |
| N-01 | Terminal Identifier is empty | Intended violation of a negative test (correct) | `(empty)` | [TD-TC-037267.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-037267.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `Populate Terminal Identifier.`). |

<details><summary>Test data - actual, step 1: TD-TC-037267.json (click to expand)</summary>

```json
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "055",
      "InformationByte": "0",
      "TerminalIdentifier": "",
      "PromptCode": {
        "TransactionType": "Q",
        "CardType": "078"
      },
      "AccountNumber": "5563071405622282",
      "CardDiscretionaryBlockData": "0431",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "372671",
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

<details open><summary>Test data - expected, step 1: TD-TC-037267.json (changed lines end with //)</summary>

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "055",  // C-07: recalculate: 055 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<second Terminal Identifier of the same merchant, assigned by BUYPASS>",  // N-01: different from step None ('Populate Terminal Identifier.') on purpose - the rule this negative test breaks; keep; C-07: a second real terminal of the same merchant (still different from step None)
      "PromptCode": {  // D-09: A value that meets: Transaction Type 'Q' = Recharge Card; Card Type '078' = see Appendix E.
        "TransactionType": "Q",
        "CardType": "078"
      },
      "AccountNumber": "5563071405622282",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "0431",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "372671",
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

<a id="tc-037276"></a>

### TC-037276 (BR61_TS26_TC1) - Account Number one byte over its documented maximum length (24)

**Test name:** BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS EMV Contactless Chip Balance Inquiry Account Number one byte over its documented maximum length (24) → declined. **What the test does:** step 1 sends `E078` (Balance Inquiry), expected Response Code `1`.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 541](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L541) · **Every field against ATL105:** [Result_MD_Folder/TC-037276.md](Result_MD_Folder/TC-037276.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Prompt Code is not valid | Test data defect | `E078` | [TD-TC-037276.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-037276.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type 'E' = Balance Inquiry; Card Type '078' = see Appendix E. |
| D-09 | The card data is empty (Card Discretionary Block Data) | Test data defect | `(empty)` | [TD-TC-037276.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-037276.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Fill in the data read from the card (entry mode 07 = contactless chip read) from the client's MasterCard Credit test card. Until the card profile is supplied, keep the test case blocked and write an explicit placeholder instead of an empty field. |
| Q-03 | The quote cited for p.363 is not word-for-word in ATL105 | Citation issue | `spec_basis[1]` = `p.363: "Account Number: ANS max 24"` | test case record [test_cases.jsonl line 541](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L541) → `spec_basis[1]` | Quote the text exactly as it appears on the page. |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-037276.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-037276.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=39F0862301A44DA4, 9F36=811D, 9F37=57409320, 95=8000008000` | [TD-TC-037276.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-037276.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-04 | Contactless chip data reuses the contact tag set | Awaiting client input / run-time value | `22 tags, CVM 9F34 = 5E0302` | [TD-TC-037276.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-037276.json#L54) → `EMV Request Data Segment → EMVChipData` | Confirm the contactless chip data with a MasterCard contactless (M/Chip) kernel trace. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-037276.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-037276.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| N-01 | Account Number is not valid | Intended violation of a negative test (correct) | `AAAAAAAAAAAAAAAAAAAAAAAAA` | [TD-TC-037276.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-037276.json#L14) → `Standard Message Data Segment → AccountNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule).`). |

<details><summary>Test data - actual, step 1: TD-TC-037276.json (click to expand)</summary>

```json
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "073",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "E",
        "CardType": "078"
      },
      "AccountNumber": "AAAAAAAAAAAAAAAAAAAAAAAAA",
      "CardDiscretionaryBlockData": "",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "372761",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "042",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "071"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        },
        {
          "VariableInformationIndicator": "030",
          "VariableInformationLength": "010",
          "VariableInformation": "0100000004"
        }
      ]
    },
    "EMV Request Data Segment": {
      "SegmentType": "130",
      "SegmentLength": "0204",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "001",
      "EMVChipDataLength": "147",
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601149C01319F02060000000000009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260839F0862301A44DA49F2701809F3303E0F0C89F34035E03029F3501229F3602811D9F3704574093209F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-037276.json (changed lines end with //)</summary>

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "073",  // I-01: recalculate: 060 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {  // D-09: A value that meets: Transaction Type 'E' = Balance Inquiry; Card Type '078' = see Appendix E.
        "TransactionType": "E",
        "CardType": "078"
      },
      "AccountNumber": "AAAAAAAAAAAAAAAAAAAAAAAAA",  // N-01: different from step None ('A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule).') on purpose - the rule this negative test breaks; keep
      "CardDiscretionaryBlockData": "",  // D-09: Fill in the data read from the card (entry mode 07 = contactless chip read) from the client's MasterCard Credit test card. Until the card pr
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "372761",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "042",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "071"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        },
        {
          "VariableInformationIndicator": "030",
          "VariableInformationLength": "010",
          "VariableInformation": "0100000004"
        }
      ]
    },
    "EMV Request Data Segment": {
      "SegmentType": "130",
      "SegmentLength": "0204",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "001",
      "EMVChipDataLength": "147",
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601149C01319F02060000000000009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260839F0862301A44DA49F2701809F3303E0F0C89F34035E03029F3501229F3602811D9F3704574093209F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<a id="tc-036655"></a>

### TC-036655 (BR61_TS1_TC15) - Running total / state: Purchase/Capture -> Purchase Reversal -> Totals Request

**Test name:** BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved. **What the test does:** step 1 sends `0078` (POS Purchase/Capture), expected Response Code `0`; step 2 sends `8078` (Purchase reversal), expected Response Code 0/2; step 3 sends `` (?), expected Response Code 5/6/B/D/N/W.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 14](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L14) · **Every field against ATL105:** [Result_MD_Folder/TC-036655.md](Result_MD_Folder/TC-036655.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Prompt Code is not valid | Test data defect | `0078` | [TD-TC-036655.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036655.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E. |
| D-11 | Prompt Code is not valid | Test data defect | `8078` | [TD-TC-036655.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036655.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '8' = Purchase reversal; Card Type '078' = see Appendix E. |
| D-01 | The totals do not match the transactions of the flow | Test data defect | `count 00001, amount 00000000, grand total 00000000` | [TD-TC-036655.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036655.step3.totals.json#L5) → `Totals Data Segment` | Leave out the CC bucket and send Grand Total 00000000 |
| C-04 | The test case does not state the expected Response Code | Test case issue to correct | `step 2 expected_response` = `null` | test case record [test_cases.jsonl line 14](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L14) → `step 2 expected_response` | State the expected Response Code for this transaction type (from BUYPASS or a reference run). |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-036655.step1.purchase.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036655.step1.purchase.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=E7543D92F720A228, 9F36=0F31, 9F37=3E1CB0AC, 95=8000008000` | [TD-TC-036655.step1.purchase.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036655.step1.purchase.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-05 | The device version fields of the Totals Request are generated values | Awaiting client input / run-time value | `57IGUO8K, 2BKE2I93, L7Y1AMQS` | [TD-TC-036655.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036655.step3.totals.json#L5) → `Totals Data Segment` | Use the versions of the certified device that runs the test. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-036655.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036655.step1.purchase.json#L9), [TD-TC-036655.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036655.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5563561456405371` | [TD-TC-036655.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036655.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `29102017064244108710` | [TD-TC-036655.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036655.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5563561456405371` | [TD-TC-036655.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036655.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `2910` | [TD-TC-036655.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036655.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5563561456405371 / 2910` | [TD-TC-036655.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036655.step2.reversal.json#L14), [TD-TC-036655.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036655.step2.reversal.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5563561456405371=2910. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-036655.step1.purchase.json (click to expand)</summary>

```json
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "088",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "078"
      },
      "AccountNumber": "5563561456405371",
      "CardDiscretionaryBlockData": "29102017064244108710",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "366551",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "042",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "051"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        },
        {
          "VariableInformationIndicator": "030",
          "VariableInformationLength": "010",
          "VariableInformation": "0100000004"
        }
      ]
    },
    "EMV Request Data Segment": {
      "SegmentType": "130",
      "SegmentLength": "0204",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "001",
      "EMVChipDataLength": "147",
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601069C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608E7543D92F720A2289F2701809F3303E0F0C89F34035E03029F3501229F36020F319F37043E1CB0AC9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-036655.step1.purchase.json (changed lines end with //)</summary>

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "088",  // I-01: recalculate: 075 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {  // D-11: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E.
        "TransactionType": "0",
        "CardType": "078"
      },
      "AccountNumber": "5563561456405371",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "29102017064244108710",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "366551",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "042",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "051"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        },
        {
          "VariableInformationIndicator": "030",
          "VariableInformationLength": "010",
          "VariableInformation": "0100000004"
        }
      ]
    },
    "EMV Request Data Segment": {
      "SegmentType": "130",
      "SegmentLength": "0204",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "001",
      "EMVChipDataLength": "147",
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601069C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608E7543D92F720A2289F2701809F3303E0F0C89F34035E03029F3501229F36020F319F37043E1CB0AC9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-036655.step2.reversal.json (click to expand)</summary>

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
        "CardType": "078"
      },
      "AccountNumber": "5563561456405371",
      "CardDiscretionaryBlockData": "2910",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "366551",
      "ApprovalNumber": "DYQ28U",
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
          "VariableInformation": "051"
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

<details open><summary>Test data - expected, step 2: TD-TC-036655.step2.reversal.json (changed lines end with //)</summary>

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
      "PromptCode": {  // D-11: A value that meets: Transaction Type '8' = Purchase reversal; Card Type '078' = see Appendix E.
        "TransactionType": "8",
        "CardType": "078"
      },
      "AccountNumber": "5563561456405371",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "2910",  // INFO: the wire message sends AccountNumber '=' this value: 5563561456405371=2910; I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "366551",
      "ApprovalNumber": "DYQ28U",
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
          "VariableInformation": "051"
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

<details><summary>Test data - actual, step 3: TD-TC-036655.step3.totals.json (click to expand)</summary>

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
      "HardwareVersion": "57IGUO8K",
      "SoftwareVersion": "2BKE2I93",
      "FirmwareVersion": "L7Y1AMQS",
      "SequenceNumber": "366552",
      "CurrencyCode": "840",
      "GrandTotal": "00000000",
      "CardLabel": "CC  ",
      "CardTypeTotalCount": "00001",
      "CardTypeTotalAmount": "00000000"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 3: TD-TC-036655.step3.totals.json (changed lines end with //)</summary>

```jsonc
{
  "Totals Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "01",
    "Totals Data Segment": {  // I-05: Use the versions of the certified device that runs the test.; D-01: Leave out the CC bucket and send Grand Total 00000000
      "SegmentType": "105",
      "SegmentLength": "101",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": "990",
      "EmployeeNumber": "",
      "Password": "",
      "TotalsDate": "111111",
      "HardwareVersion": "57IGUO8K",
      "SoftwareVersion": "2BKE2I93",
      "FirmwareVersion": "L7Y1AMQS",
      "SequenceNumber": "366552",
      "CurrencyCode": "840",
      "GrandTotal": "00000000",
      "CardLabel": "CC  ",
      "CardTypeTotalCount": "00001",
      "CardTypeTotalAmount": "00000000"
    }
  }
}
```

</details>

<a id="tc-036672"></a>

### TC-036672 (BR61_TS2_TC16) - Running total / state: Purchase/Capture -> Purchase Reversal -> Totals Request

**Test name:** BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved. **What the test does:** step 1 sends `0078` (POS Purchase/Capture), expected Response Code `0`; step 2 sends `8078` (Purchase reversal), expected Response Code 0/2; step 3 sends `` (?), expected Response Code 5/6/B/D/N/W.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 30](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L30) · **Every field against ATL105:** [Result_MD_Folder/TC-036672.md](Result_MD_Folder/TC-036672.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Prompt Code is not valid | Test data defect | `0078` | [TD-TC-036672.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036672.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E. |
| D-11 | Prompt Code is not valid | Test data defect | `8078` | [TD-TC-036672.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036672.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '8' = Purchase reversal; Card Type '078' = see Appendix E. |
| D-01 | The totals do not match the transactions of the flow | Test data defect | `count 00001, amount 00000000, grand total 00000000` | [TD-TC-036672.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036672.step3.totals.json#L5) → `Totals Data Segment` | Leave out the CC bucket and send Grand Total 00000000 |
| C-04 | The test case does not state the expected Response Code | Test case issue to correct | `step 2 expected_response` = `null` | test case record [test_cases.jsonl line 30](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L30) → `step 2 expected_response` | State the expected Response Code for this transaction type (from BUYPASS or a reference run). |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-036672.step1.purchase.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036672.step1.purchase.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=C7A994E4646DDB95, 9F36=EF6A, 9F37=044421B0, 95=8000008000` | [TD-TC-036672.step1.purchase.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036672.step1.purchase.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-04 | Contactless chip data reuses the contact tag set | Awaiting client input / run-time value | `22 tags, CVM 9F34 = 5E0302` | [TD-TC-036672.step1.purchase.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036672.step1.purchase.json#L54) → `EMV Request Data Segment → EMVChipData` | Confirm the contactless chip data with a MasterCard contactless (M/Chip) kernel trace. |
| I-05 | The device version fields of the Totals Request are generated values | Awaiting client input / run-time value | `6541L3W1, 5LBXHTPG, S9GVYCLZ` | [TD-TC-036672.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036672.step3.totals.json#L5) → `Totals Data Segment` | Use the versions of the certified device that runs the test. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-036672.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036672.step1.purchase.json#L9), [TD-TC-036672.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036672.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5562699615262944` | [TD-TC-036672.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036672.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `29042011897228076810` | [TD-TC-036672.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036672.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5562699615262944` | [TD-TC-036672.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036672.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `2904` | [TD-TC-036672.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036672.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5562699615262944 / 2904` | [TD-TC-036672.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036672.step2.reversal.json#L14), [TD-TC-036672.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036672.step2.reversal.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5562699615262944=2904. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-036672.step1.purchase.json (click to expand)</summary>

```json
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "088",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "078"
      },
      "AccountNumber": "5562699615262944",
      "CardDiscretionaryBlockData": "29042011897228076810",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "366721",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "042",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "071"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        },
        {
          "VariableInformationIndicator": "030",
          "VariableInformationLength": "010",
          "VariableInformation": "0100000004"
        }
      ]
    },
    "EMV Request Data Segment": {
      "SegmentType": "130",
      "SegmentLength": "0204",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "001",
      "EMVChipDataLength": "147",
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601239C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608C7A994E4646DDB959F2701809F3303E0F0C89F34035E03029F3501229F3602EF6A9F3704044421B09F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-036672.step1.purchase.json (changed lines end with //)</summary>

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "088",  // I-01: recalculate: 075 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {  // D-11: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E.
        "TransactionType": "0",
        "CardType": "078"
      },
      "AccountNumber": "5562699615262944",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "29042011897228076810",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "366721",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "042",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "071"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        },
        {
          "VariableInformationIndicator": "030",
          "VariableInformationLength": "010",
          "VariableInformation": "0100000004"
        }
      ]
    },
    "EMV Request Data Segment": {
      "SegmentType": "130",
      "SegmentLength": "0204",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "001",
      "EMVChipDataLength": "147",
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601239C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608C7A994E4646DDB959F2701809F3303E0F0C89F34035E03029F3501229F3602EF6A9F3704044421B09F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-036672.step2.reversal.json (click to expand)</summary>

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
        "CardType": "078"
      },
      "AccountNumber": "5562699615262944",
      "CardDiscretionaryBlockData": "2904",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "366721",
      "ApprovalNumber": "UPJHQG",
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
          "VariableInformation": "071"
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

<details open><summary>Test data - expected, step 2: TD-TC-036672.step2.reversal.json (changed lines end with //)</summary>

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
      "PromptCode": {  // D-11: A value that meets: Transaction Type '8' = Purchase reversal; Card Type '078' = see Appendix E.
        "TransactionType": "8",
        "CardType": "078"
      },
      "AccountNumber": "5562699615262944",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "2904",  // INFO: the wire message sends AccountNumber '=' this value: 5562699615262944=2904; I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "366721",
      "ApprovalNumber": "UPJHQG",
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
          "VariableInformation": "071"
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

<details><summary>Test data - actual, step 3: TD-TC-036672.step3.totals.json (click to expand)</summary>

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
      "HardwareVersion": "6541L3W1",
      "SoftwareVersion": "5LBXHTPG",
      "FirmwareVersion": "S9GVYCLZ",
      "SequenceNumber": "366722",
      "CurrencyCode": "840",
      "GrandTotal": "00000000",
      "CardLabel": "CC  ",
      "CardTypeTotalCount": "00001",
      "CardTypeTotalAmount": "00000000"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 3: TD-TC-036672.step3.totals.json (changed lines end with //)</summary>

```jsonc
{
  "Totals Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "01",
    "Totals Data Segment": {  // I-05: Use the versions of the certified device that runs the test.; D-01: Leave out the CC bucket and send Grand Total 00000000
      "SegmentType": "105",
      "SegmentLength": "101",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": "990",
      "EmployeeNumber": "",
      "Password": "",
      "TotalsDate": "111111",
      "HardwareVersion": "6541L3W1",
      "SoftwareVersion": "5LBXHTPG",
      "FirmwareVersion": "S9GVYCLZ",
      "SequenceNumber": "366722",
      "CurrencyCode": "840",
      "GrandTotal": "00000000",
      "CardLabel": "CC  ",
      "CardTypeTotalCount": "00001",
      "CardTypeTotalAmount": "00000000"
    }
  }
}
```

</details>

<a id="tc-036888"></a>

### TC-036888 (BR61_TS11_TC34) - Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 First Data Standard Gift Card Stored Value card (transaction not supported) -> declined

**Test name:** BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm). **What the test does:** step 1 sends `C078` (Mail/Phone Reversal), expected Response Code `1`.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 232](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L232) · **Every field against ATL105:** [Result_MD_Folder/TC-036888.md](Result_MD_Folder/TC-036888.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Prompt Code is not valid | Test data defect | `C078` | [TD-TC-036888.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036888.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type 'C' = Mail/Phone Reversal; Card Type '078' = see Appendix E. |
| C-02 | The rule this negative test claims to break is not in ATL105 | Test case defect | `test_objective` = `Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 First Data Standard Gift Card Stored Value card (transaction not supported) -> declined`; expected Response Code `1` | test case record [test_cases.jsonl line 232](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L232) → `test_objective` | Remove or rewrite the test around a rule ATL105 states. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-036888.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036888.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5533293938368293` | [TD-TC-036888.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036888.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `3206` | [TD-TC-036888.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036888.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| N-01 | Approval Number is empty | Intended violation of a negative test (correct) | `(empty)` | [TD-TC-036888.json line 23](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036888.json#L23) → `Standard Message Data Segment → ApprovalNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `Populate Approval Number.`). |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5533293938368293 / 3206` | [TD-TC-036888.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036888.json#L14), [TD-TC-036888.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036888.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5533293938368293=3206. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-036888.json (click to expand)</summary>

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
        "TransactionType": "C",
        "CardType": "078"
      },
      "AccountNumber": "5533293938368293",
      "CardDiscretionaryBlockData": "3206",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "368881",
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

<details open><summary>Test data - expected, step 1: TD-TC-036888.json (changed lines end with //)</summary>

```jsonc
{
  "Financial Transaction Request": {  // C-02: no change to the request - what must change is the test (its premise and the expected decline); see the finding
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "072",  // I-01: recalculate: 059 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {  // D-09: A value that meets: Transaction Type 'C' = Mail/Phone Reversal; Card Type '078' = see Appendix E.
        "TransactionType": "C",
        "CardType": "078"
      },
      "AccountNumber": "5533293938368293",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "3206",  // INFO: the wire message sends AccountNumber '=' this value: 5533293938368293=3206; I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "368881",
      "ApprovalNumber": "",  // N-01: different from step None ('Populate Approval Number.') on purpose - the rule this negative test breaks; keep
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

<a id="tc-036642"></a>

### TC-036642 (BR61_TS1_TC2) - Happy path: Purchase/Capture approved

**Test name:** BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved. **What the test does:** step 1 sends `0078` (POS Purchase/Capture), expected Response Code `0`.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 1](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L1) · **Every field against ATL105:** [Result_MD_Folder/TC-036642.md](Result_MD_Folder/TC-036642.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Prompt Code is not valid | Test data defect | `0078` | [TD-TC-036642.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036642.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E. |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-036642.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036642.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=5D4D3D73E1D4CE77, 9F36=B1AD, 9F37=E2F0F12E, 95=8000008000` | [TD-TC-036642.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036642.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-036642.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036642.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5560854884524332` | [TD-TC-036642.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036642.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `29102012335189719410` | [TD-TC-036642.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036642.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |

<details><summary>Test data - actual, step 1: TD-TC-036642.json (click to expand)</summary>

```json
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "088",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "078"
      },
      "AccountNumber": "5560854884524332",
      "CardDiscretionaryBlockData": "29102012335189719410",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "366421",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "042",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "051"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        },
        {
          "VariableInformationIndicator": "030",
          "VariableInformationLength": "010",
          "VariableInformation": "0100000004"
        }
      ]
    },
    "EMV Request Data Segment": {
      "SegmentType": "130",
      "SegmentLength": "0204",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "001",
      "EMVChipDataLength": "147",
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601189C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26085D4D3D73E1D4CE779F2701809F3303E0F0C89F34035E03029F3501229F3602B1AD9F3704E2F0F12E9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-036642.json (changed lines end with //)</summary>

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "088",  // I-01: recalculate: 075 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {  // D-11: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E.
        "TransactionType": "0",
        "CardType": "078"
      },
      "AccountNumber": "5560854884524332",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "29102012335189719410",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "366421",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "042",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "051"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        },
        {
          "VariableInformationIndicator": "030",
          "VariableInformationLength": "010",
          "VariableInformation": "0100000004"
        }
      ]
    },
    "EMV Request Data Segment": {
      "SegmentType": "130",
      "SegmentLength": "0204",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "001",
      "EMVChipDataLength": "147",
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601189C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26085D4D3D73E1D4CE779F2701809F3303E0F0C89F34035E03029F3501229F3602B1AD9F3704E2F0F12E9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<a id="tc-036741"></a>

### TC-036741 (BR61_TS7_TC1) - Happy path: Purchase/Capture approved

**Test name:** BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Credential on File Purchase/Capture → approved. **What the test does:** step 1 sends `0078` (POS Purchase/Capture), expected Response Code `0`.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 94](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L94) · **Every field against ATL105:** [Result_MD_Folder/TC-036741.md](Result_MD_Folder/TC-036741.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Prompt Code is not valid | Test data defect | `0078` | [TD-TC-036741.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036741.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E. |
| D-11 | The Credential on File indicators are missing | Test data defect | `tables sent: 005, 031, 030, 032, 049` | [TD-TC-036741.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036741.json#L27) → `Variable Information Data Segment` | Add Table 056 sub-table 09 (MasterCard MIT/CIT category). |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-036741.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036741.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5569253141346848` | [TD-TC-036741.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036741.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `0227` | [TD-TC-036741.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036741.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| S-01 | Expiry format for stored credentials is not stated | To confirm with BUYPASS / SME | `0227` | Card Discretionary Block Data (entry mode 10 steps) | Confirm the expiry format for entry mode 10 with BUYPASS. |

<details><summary>Test data - actual, step 1: TD-TC-036741.json (click to expand)</summary>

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
        "CardType": "078"
      },
      "AccountNumber": "5569253141346848",
      "CardDiscretionaryBlockData": "0227",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "367411",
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

<details open><summary>Test data - expected, step 1: TD-TC-036741.json (changed lines end with //)</summary>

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
      "PromptCode": {  // D-11: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E.
        "TransactionType": "0",
        "CardType": "078"
      },
      "AccountNumber": "5569253141346848",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "0227",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "367411",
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

<a id="tc-036802"></a>

### TC-036802 (BR61_TS9_TC31) - Running total / state: Authorization Only approved -> Totals Request

**Test name:** BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only, then Totals Request (totals include it) → approved. **What the test does:** step 1 sends `3078` (POS Authorization Only), expected Response Code `2`; step 2 sends `` (?), expected Response Code 5/6/B/D/N/W.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 153](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L153) · **Every field against ATL105:** [Result_MD_Folder/TC-036802.md](Result_MD_Folder/TC-036802.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Prompt Code is not valid | Test data defect | `3078` | [TD-TC-036802.step1.auth-only.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036802.step1.auth-only.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '3' = POS Authorization Only; Card Type '078' = see Appendix E. |
| D-11 | Card Label (Totals) is not valid | Test data defect | `AO  ` | [TD-TC-036802.step2.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036802.step2.totals.json#L20) → `Totals Data Segment → CardLabel` | A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket. |
| D-01 | The totals do not match the transactions of the flow | Test data defect | `count 00001, amount 00001500, grand total 00000000` | [TD-TC-036802.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036802.step2.totals.json#L5) → `Totals Data Segment` | Leave out the AO bucket and send Grand Total 00000000 |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-036802.step1.auth-only.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036802.step1.auth-only.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=297384A0A1F123CE, 9F36=24FE, 9F37=CD546FCC, 95=8000008000` | [TD-TC-036802.step1.auth-only.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036802.step1.auth-only.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-05 | The device version fields of the Totals Request are generated values | Awaiting client input / run-time value | `SA1072LK, CCV3RIU2, 44SFGT0Y` | [TD-TC-036802.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036802.step2.totals.json#L5) → `Totals Data Segment` | Use the versions of the certified device that runs the test. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-036802.step1.auth-only.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036802.step1.auth-only.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5564519033883741` | [TD-TC-036802.step1.auth-only.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036802.step1.auth-only.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `29082012922334054910` | [TD-TC-036802.step1.auth-only.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036802.step1.auth-only.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |

<details><summary>Test data - actual, step 1: TD-TC-036802.step1.auth-only.json (click to expand)</summary>

```json
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "088",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "3",
        "CardType": "078"
      },
      "AccountNumber": "5564519033883741",
      "CardDiscretionaryBlockData": "29082012922334054910",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "368021",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "042",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "051"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        },
        {
          "VariableInformationIndicator": "030",
          "VariableInformationLength": "010",
          "VariableInformation": "0100000004"
        }
      ]
    },
    "EMV Request Data Segment": {
      "SegmentType": "130",
      "SegmentLength": "0204",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "001",
      "EMVChipDataLength": "147",
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601159C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608297384A0A1F123CE9F2701809F3303E0F0C89F34035E03029F3501229F360224FE9F3704CD546FCC9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-036802.step1.auth-only.json (changed lines end with //)</summary>

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "088",  // I-01: recalculate: 075 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {  // D-11: A value that meets: Transaction Type '3' = POS Authorization Only; Card Type '078' = see Appendix E.
        "TransactionType": "3",
        "CardType": "078"
      },
      "AccountNumber": "5564519033883741",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "29082012922334054910",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "368021",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "042",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "051"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        },
        {
          "VariableInformationIndicator": "030",
          "VariableInformationLength": "010",
          "VariableInformation": "0100000004"
        }
      ]
    },
    "EMV Request Data Segment": {
      "SegmentType": "130",
      "SegmentLength": "0204",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "001",
      "EMVChipDataLength": "147",
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601159C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608297384A0A1F123CE9F2701809F3303E0F0C89F34035E03029F3501229F360224FE9F3704CD546FCC9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-036802.step2.totals.json (click to expand)</summary>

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
      "HardwareVersion": "SA1072LK",
      "SoftwareVersion": "CCV3RIU2",
      "FirmwareVersion": "44SFGT0Y",
      "SequenceNumber": "368022",
      "CurrencyCode": "840",
      "GrandTotal": "00000000",
      "CardLabel": "AO  ",
      "CardTypeTotalCount": "00001",
      "CardTypeTotalAmount": "00001500"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 2: TD-TC-036802.step2.totals.json (changed lines end with //)</summary>

```jsonc
{
  "Totals Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "01",
    "Totals Data Segment": {  // I-05: Use the versions of the certified device that runs the test.; D-01: Leave out the AO bucket and send Grand Total 00000000
      "SegmentType": "105",
      "SegmentLength": "101",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": "990",
      "EmployeeNumber": "",
      "Password": "",
      "TotalsDate": "111111",
      "HardwareVersion": "SA1072LK",
      "SoftwareVersion": "CCV3RIU2",
      "FirmwareVersion": "44SFGT0Y",
      "SequenceNumber": "368022",
      "CurrencyCode": "840",
      "GrandTotal": "00000000",
      "CardLabel": "AO  ",  // D-11: A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.
      "CardTypeTotalCount": "00001",
      "CardTypeTotalAmount": "00001500"
    }
  }
}
```

</details>

<a id="tc-037277"></a>

### TC-037277 (BR61_TS2_TC1) - Account Number exactly at its documented maximum length (24 bytes) is accepted

**Test name:** BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS EMV Contactless Chip Purchase/Capture Account Number exactly at its documented maximum length (24 bytes) is accepted → approved. **What the test does:** step 1 sends `0078` (POS Purchase/Capture), expected Response Code `0`.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 542](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L542) · **Every field against ATL105:** [Result_MD_Folder/TC-037277.md](Result_MD_Folder/TC-037277.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Prompt Code is not valid | Test data defect | `0078` | [TD-TC-037277.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-037277.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E. |
| D-15 | Account Number is not at its documented maximum length | Test data defect | `5533529812438615` | [TD-TC-037277.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-037277.json#L14) → `Standard Message Data Segment → AccountNumber` | A valid Account Number of exactly 24 characters, or drop the test if no such value can be approved. |
| Q-03 | The quote cited for p.363 is not word-for-word in ATL105 | Citation issue | `spec_basis[1]` = `p.363: "Account Number: ANS max 24"` | test case record [test_cases.jsonl line 542](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L542) → `spec_basis[1]` | Quote the text exactly as it appears on the page. |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-037277.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-037277.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=D8805E37172DC365, 9F36=952F, 9F37=AA8F92C2, 95=8000008000` | [TD-TC-037277.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-037277.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-04 | Contactless chip data reuses the contact tag set | Awaiting client input / run-time value | `22 tags, CVM 9F34 = 5E0302` | [TD-TC-037277.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-037277.json#L54) → `EMV Request Data Segment → EMVChipData` | Confirm the contactless chip data with a MasterCard contactless (M/Chip) kernel trace. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-037277.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-037277.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5533529812438615` | [TD-TC-037277.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-037277.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `27022014604606810410` | [TD-TC-037277.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-037277.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |

<details><summary>Test data - actual, step 1: TD-TC-037277.json (click to expand)</summary>

```json
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "088",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "078"
      },
      "AccountNumber": "5533529812438615",
      "CardDiscretionaryBlockData": "27022014604606810410",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "372771",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "042",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "071"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        },
        {
          "VariableInformationIndicator": "030",
          "VariableInformationLength": "010",
          "VariableInformation": "0100000004"
        }
      ]
    },
    "EMV Request Data Segment": {
      "SegmentType": "130",
      "SegmentLength": "0204",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "001",
      "EMVChipDataLength": "147",
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601199C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608D8805E37172DC3659F2701809F3303E0F0C89F34035E03029F3501229F3602952F9F3704AA8F92C29F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-037277.json (changed lines end with //)</summary>

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "088",  // I-01: recalculate: 075 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {  // D-11: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E.
        "TransactionType": "0",
        "CardType": "078"
      },
      "AccountNumber": "5533529812438615",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.; D-15: A valid Account Number of exactly 24 characters, or drop the test if no such value can be approved.
      "CardDiscretionaryBlockData": "27022014604606810410",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "372771",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "042",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "071"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        },
        {
          "VariableInformationIndicator": "030",
          "VariableInformationLength": "010",
          "VariableInformation": "0100000004"
        }
      ]
    },
    "EMV Request Data Segment": {
      "SegmentType": "130",
      "SegmentLength": "0204",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "001",
      "EMVChipDataLength": "147",
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601199C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608D8805E37172DC3659F2701809F3303E0F0C89F34035E03029F3501229F3602952F9F3704AA8F92C29F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<a id="tc-036787"></a>

### TC-036787 (BR61_TS9_TC16) - Single rule broken: Authorization Only -> Purchase/Capture with Sequence Number not matching the original -> declined

**Test name:** BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm). **What the test does:** step 1 sends `3078` (POS Authorization Only), expected Response Code `2`; step 2 sends `0078` (POS Purchase/Capture), expected Response Code `1`.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 138](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L138) · **Every field against ATL105:** [Result_MD_Folder/TC-036787.md](Result_MD_Folder/TC-036787.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Prompt Code is not valid | Test data defect | `3078` | [TD-TC-036787.step1.auth-only.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036787.step1.auth-only.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '3' = POS Authorization Only; Card Type '078' = see Appendix E. |
| D-09 | Prompt Code is not valid | Test data defect | `0078` | [TD-TC-036787.step2.completion.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036787.step2.completion.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E. |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-036787.step1.auth-only.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036787.step1.auth-only.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=9DAF35FF903627FF, 9F36=3445, 9F37=27B0E92A, 95=8000008000` | [TD-TC-036787.step1.auth-only.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036787.step1.auth-only.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-036787.step1.auth-only.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036787.step1.auth-only.json#L9), [TD-TC-036787.step2.completion.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036787.step2.completion.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5533296800732900` | [TD-TC-036787.step1.auth-only.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036787.step1.auth-only.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `31092013864829697410` | [TD-TC-036787.step1.auth-only.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036787.step1.auth-only.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5533296800732900` | [TD-TC-036787.step2.completion.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036787.step2.completion.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `3109` | [TD-TC-036787.step2.completion.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036787.step2.completion.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| S-05 | The completion of an EMV authorization carries no chip data | To confirm with BUYPASS / SME | `(absent)` | TD-TC-036787.step2.completion.json | Confirm with BUYPASS whether a completion of an EMV authorization is sent without Segment 130. |
| N-01 | Step 2: same sequence number as the original - check failed | Intended violation of a negative test (correct) | `000002` | [TD-TC-036787.step2.completion.json line 22](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036787.step2.completion.json#L22) → `Standard Message Data Segment → SequenceNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `367871`). |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5533296800732900 / 3109` | [TD-TC-036787.step2.completion.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036787.step2.completion.json#L14), [TD-TC-036787.step2.completion.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036787.step2.completion.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5533296800732900=3109. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-036787.step1.auth-only.json (click to expand)</summary>

```json
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "088",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "3",
        "CardType": "078"
      },
      "AccountNumber": "5533296800732900",
      "CardDiscretionaryBlockData": "31092013864829697410",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "367871",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "042",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "051"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        },
        {
          "VariableInformationIndicator": "030",
          "VariableInformationLength": "010",
          "VariableInformation": "0100000004"
        }
      ]
    },
    "EMV Request Data Segment": {
      "SegmentType": "130",
      "SegmentLength": "0204",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "001",
      "EMVChipDataLength": "147",
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601129C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26089DAF35FF903627FF9F2701809F3303E0F0C89F34035E03029F3501229F360234459F370427B0E92A9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-036787.step1.auth-only.json (changed lines end with //)</summary>

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "088",  // I-01: recalculate: 075 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {  // D-09: A value that meets: Transaction Type '3' = POS Authorization Only; Card Type '078' = see Appendix E.
        "TransactionType": "3",
        "CardType": "078"
      },
      "AccountNumber": "5533296800732900",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "31092013864829697410",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "367871",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "042",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "051"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        },
        {
          "VariableInformationIndicator": "030",
          "VariableInformationLength": "010",
          "VariableInformation": "0100000004"
        }
      ]
    },
    "EMV Request Data Segment": {
      "SegmentType": "130",
      "SegmentLength": "0204",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "001",
      "EMVChipDataLength": "147",
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601129C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26089DAF35FF903627FF9F2701809F3303E0F0C89F34035E03029F3501229F360234459F370427B0E92A9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-036787.step2.completion.json (click to expand)</summary>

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
        "CardType": "078"
      },
      "AccountNumber": "5533296800732900",
      "CardDiscretionaryBlockData": "3109",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",
      "ApprovalNumber": "2RH4O8",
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
          "VariableInformation": "051"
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

<details open><summary>Test data - expected, step 2: TD-TC-036787.step2.completion.json (changed lines end with //)</summary>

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
      "PromptCode": {  // D-09: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E.
        "TransactionType": "0",
        "CardType": "078"
      },
      "AccountNumber": "5533296800732900",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "3109",  // INFO: the wire message sends AccountNumber '=' this value: 5533296800732900=3109; I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",  // N-01: different from step 1 ('367871') on purpose - the rule this negative test breaks; keep
      "ApprovalNumber": "2RH4O8",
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
          "VariableInformation": "051"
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

<a id="tc-036801"></a>

### TC-036801 (BR61_TS9_TC30) - Running total / state: Authorization Only -> Purchase/Capture -> Totals Request

**Test name:** BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved. **What the test does:** step 1 sends `3078` (POS Authorization Only), expected Response Code `2`; step 2 sends `0078` (POS Purchase/Capture), expected Response Code `0`; step 3 sends `` (?), expected Response Code 5/6/B/D/N/W.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 152](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L152) · **Every field against ATL105:** [Result_MD_Folder/TC-036801.md](Result_MD_Folder/TC-036801.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Prompt Code is not valid | Test data defect | `3078` | [TD-TC-036801.step1.auth-only.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036801.step1.auth-only.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '3' = POS Authorization Only; Card Type '078' = see Appendix E. |
| D-11 | Prompt Code is not valid | Test data defect | `0078` | [TD-TC-036801.step2.completion.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036801.step2.completion.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E. |
| D-01 | The totals do not match the transactions of the flow | Test data defect | `count 00001, amount 00000000, grand total 00000000` | [TD-TC-036801.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036801.step3.totals.json#L5) → `Totals Data Segment` | Count 00001, amount 00001500, grand total 00001500 |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-036801.step1.auth-only.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036801.step1.auth-only.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=E9484A8D9AF39707, 9F36=632C, 9F37=8C0FC1B9, 95=8000008000` | [TD-TC-036801.step1.auth-only.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036801.step1.auth-only.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-05 | The device version fields of the Totals Request are generated values | Awaiting client input / run-time value | `CXSFQEKY, ADSLQLVO, HIVSP2ZF` | [TD-TC-036801.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036801.step3.totals.json#L5) → `Totals Data Segment` | Use the versions of the certified device that runs the test. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-036801.step1.auth-only.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036801.step1.auth-only.json#L9), [TD-TC-036801.step2.completion.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036801.step2.completion.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5568918084235460` | [TD-TC-036801.step1.auth-only.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036801.step1.auth-only.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `28072018435001164010` | [TD-TC-036801.step1.auth-only.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036801.step1.auth-only.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5568918084235460` | [TD-TC-036801.step2.completion.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036801.step2.completion.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `2807` | [TD-TC-036801.step2.completion.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036801.step2.completion.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| S-05 | The completion of an EMV authorization carries no chip data | To confirm with BUYPASS / SME | `(absent)` | TD-TC-036801.step2.completion.json | Confirm with BUYPASS whether a completion of an EMV authorization is sent without Segment 130. |
| S-02 | The Authorization Only step has no AO bucket in the totals | To confirm with BUYPASS / SME | `CC  ` | [TD-TC-036801.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036801.step3.totals.json#L5) → `Totals Data Segment` | Confirm with BUYPASS whether the AO bucket is sent after the authorization is completed. |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5568918084235460 / 2807` | [TD-TC-036801.step2.completion.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036801.step2.completion.json#L14), [TD-TC-036801.step2.completion.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036801.step2.completion.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5568918084235460=2807. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-036801.step1.auth-only.json (click to expand)</summary>

```json
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "088",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "3",
        "CardType": "078"
      },
      "AccountNumber": "5568918084235460",
      "CardDiscretionaryBlockData": "28072018435001164010",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "368011",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "042",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "051"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        },
        {
          "VariableInformationIndicator": "030",
          "VariableInformationLength": "010",
          "VariableInformation": "0100000004"
        }
      ]
    },
    "EMV Request Data Segment": {
      "SegmentType": "130",
      "SegmentLength": "0204",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "001",
      "EMVChipDataLength": "147",
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601119C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608E9484A8D9AF397079F2701809F3303E0F0C89F34035E03029F3501229F3602632C9F37048C0FC1B99F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-036801.step1.auth-only.json (changed lines end with //)</summary>

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "088",  // I-01: recalculate: 075 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {  // D-11: A value that meets: Transaction Type '3' = POS Authorization Only; Card Type '078' = see Appendix E.
        "TransactionType": "3",
        "CardType": "078"
      },
      "AccountNumber": "5568918084235460",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "28072018435001164010",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "368011",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "042",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "051"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        },
        {
          "VariableInformationIndicator": "030",
          "VariableInformationLength": "010",
          "VariableInformation": "0100000004"
        }
      ]
    },
    "EMV Request Data Segment": {
      "SegmentType": "130",
      "SegmentLength": "0204",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "001",
      "EMVChipDataLength": "147",
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601119C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608E9484A8D9AF397079F2701809F3303E0F0C89F34035E03029F3501229F3602632C9F37048C0FC1B99F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-036801.step2.completion.json (click to expand)</summary>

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
        "CardType": "078"
      },
      "AccountNumber": "5568918084235460",
      "CardDiscretionaryBlockData": "2807",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "368011",
      "ApprovalNumber": "LCMA0H",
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
          "VariableInformation": "051"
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

<details open><summary>Test data - expected, step 2: TD-TC-036801.step2.completion.json (changed lines end with //)</summary>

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
      "PromptCode": {  // D-11: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E.
        "TransactionType": "0",
        "CardType": "078"
      },
      "AccountNumber": "5568918084235460",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "2807",  // INFO: the wire message sends AccountNumber '=' this value: 5568918084235460=2807; I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "368011",
      "ApprovalNumber": "LCMA0H",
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
          "VariableInformation": "051"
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

<details><summary>Test data - actual, step 3: TD-TC-036801.step3.totals.json (click to expand)</summary>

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
      "HardwareVersion": "CXSFQEKY",
      "SoftwareVersion": "ADSLQLVO",
      "FirmwareVersion": "HIVSP2ZF",
      "SequenceNumber": "368012",
      "CurrencyCode": "840",
      "GrandTotal": "00000000",
      "CardLabel": "CC  ",
      "CardTypeTotalCount": "00001",
      "CardTypeTotalAmount": "00000000"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 3: TD-TC-036801.step3.totals.json (changed lines end with //)</summary>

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
      "HardwareVersion": "CXSFQEKY",
      "SoftwareVersion": "ADSLQLVO",
      "FirmwareVersion": "HIVSP2ZF",
      "SequenceNumber": "368012",
      "CurrencyCode": "840",
      "GrandTotal": "00000000",
      "CardLabel": "CC  ",
      "CardTypeTotalCount": "00001",
      "CardTypeTotalAmount": "00000000"
    }
  }
}
```

</details>

<a id="tc-037056"></a>

### TC-037056 (BR61_TS17_TC3) - Running total / state: Merchandise Return approved -> Totals Request

**Test name:** BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved. **What the test does:** step 1 sends `7078` (Merchandise return), expected Response Code 0/2; step 2 sends `` (?), expected Response Code 5/6/B/D/N/W.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 375](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L375) · **Every field against ATL105:** [Result_MD_Folder/TC-037056.md](Result_MD_Folder/TC-037056.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Prompt Code is not valid | Test data defect | `7078` | [TD-TC-037056.step1.return.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-037056.step1.return.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '7' = Merchandise return; Card Type '078' = see Appendix E. |
| C-04 | The test case does not state the expected Response Code | Test case issue to correct | `step 1 expected_response` = `null` | test case record [test_cases.jsonl line 375](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L375) → `step 1 expected_response` | State the expected Response Code for this transaction type (from BUYPASS or a reference run). |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-037056.step1.return.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-037056.step1.return.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=8B2FCCFDF09C9EB4, 9F36=AC7B, 9F37=0C9B084A, 95=8000008000` | [TD-TC-037056.step1.return.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-037056.step1.return.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-05 | The device version fields of the Totals Request are generated values | Awaiting client input / run-time value | `YDVOYBHL, 8PH28981, 7C65BCW2` | [TD-TC-037056.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-037056.step2.totals.json#L5) → `Totals Data Segment` | Use the versions of the certified device that runs the test. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-037056.step1.return.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-037056.step1.return.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5563039341280879` | [TD-TC-037056.step1.return.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-037056.step1.return.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `29092017693328947510` | [TD-TC-037056.step1.return.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-037056.step1.return.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| S-06 | The totals do not match the transactions of the flow | To confirm with BUYPASS / SME | `count 00001, amount 00000000, grand total 00000000` | [TD-TC-037056.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-037056.step2.totals.json#L5) → `Totals Data Segment` | Confirm with BUYPASS how a negative net amount is reported in the Totals Request. |

<details><summary>Test data - actual, step 1: TD-TC-037056.step1.return.json (click to expand)</summary>

```json
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "088",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "7",
        "CardType": "078"
      },
      "AccountNumber": "5563039341280879",
      "CardDiscretionaryBlockData": "29092017693328947510",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "370561",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "042",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "051"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        },
        {
          "VariableInformationIndicator": "030",
          "VariableInformationLength": "010",
          "VariableInformation": "0100000004"
        }
      ]
    },
    "EMV Request Data Segment": {
      "SegmentType": "130",
      "SegmentLength": "0204",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "001",
      "EMVChipDataLength": "147",
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601239C01209F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26088B2FCCFDF09C9EB49F2701809F3303E0F0C89F34035E03029F3501229F3602AC7B9F37040C9B084A9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-037056.step1.return.json (changed lines end with //)</summary>

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "088",  // I-01: recalculate: 075 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {  // D-11: A value that meets: Transaction Type '7' = Merchandise return; Card Type '078' = see Appendix E.
        "TransactionType": "7",
        "CardType": "078"
      },
      "AccountNumber": "5563039341280879",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "29092017693328947510",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "370561",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "042",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "051"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        },
        {
          "VariableInformationIndicator": "030",
          "VariableInformationLength": "010",
          "VariableInformation": "0100000004"
        }
      ]
    },
    "EMV Request Data Segment": {
      "SegmentType": "130",
      "SegmentLength": "0204",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "001",
      "EMVChipDataLength": "147",
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601239C01209F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26088B2FCCFDF09C9EB49F2701809F3303E0F0C89F34035E03029F3501229F3602AC7B9F37040C9B084A9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-037056.step2.totals.json (click to expand)</summary>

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
      "HardwareVersion": "YDVOYBHL",
      "SoftwareVersion": "8PH28981",
      "FirmwareVersion": "7C65BCW2",
      "SequenceNumber": "370562",
      "CurrencyCode": "840",
      "GrandTotal": "00000000",
      "CardLabel": "CC  ",
      "CardTypeTotalCount": "00001",
      "CardTypeTotalAmount": "00000000"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 2: TD-TC-037056.step2.totals.json (changed lines end with //)</summary>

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
      "HardwareVersion": "YDVOYBHL",
      "SoftwareVersion": "8PH28981",
      "FirmwareVersion": "7C65BCW2",
      "SequenceNumber": "370562",
      "CurrencyCode": "840",
      "GrandTotal": "00000000",
      "CardLabel": "CC  ",
      "CardTypeTotalCount": "00001",
      "CardTypeTotalAmount": "00000000"
    }
  }
}
```

</details>

## How to demonstrate the defects during the BA discussion

1. **Follow-on steps send the keyed card's expiry as MMYY instead of YYMM** - open [TC-036710](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L65) and read the test name and objective, then open [TD-TC-036710.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036710.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData`: actual `0632`; expected: `CardDiscretionaryBlockData` = `3206` - the expiry as YYMM (the original's MMYY `0632` with month and year swapped), as every follow-on transaction sends it.
2. **Other negative tests that break a second rule besides the one under test** - open [TC-036710](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L65) and read the test name and objective, then open [TD-TC-036710.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036710.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode`: actual `0078`; expected: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E.
3. **Totals Request does not match the transactions of the flow** - open [TC-036655](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L14) and read the test name and objective, then open [TD-TC-036655.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036655.step3.totals.json#L5) → `Totals Data Segment`: actual `count 00001, amount 00000000, grand total 00000000`; expected: Leave out the CC bucket and send Grand Total 00000000
4. **Negative tests whose premise is not in ATL105 - the expected decline is not justified** - open [TC-036888](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L232) and read the test name and objective, then open test case record [test_cases.jsonl line 232](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L232) → `test_objective`: actual `test_objective` = `Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 First Data Standard Gift Card Stored Value card (transaction not supported) -> declined`; expected Response Code `1`; expected: Remove or rewrite the test around a rule ATL105 states.
5. **The Terminal Identifier is a generated placeholder, yet the test cases are marked ready** - open [TC-036710](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L65) and read the test name and objective, then open [TD-TC-036710.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036710.step1.purchase.json#L9), [TD-TC-036710.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036710.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier`: actual `JX41894821001`; expected: Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier.
6. **Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)** - open [TC-036655](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L14) and read the test name and objective, then open [TD-TC-036655.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036655.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode`: actual `0078`; expected: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E.
7. **Positive boundary test: the value is not at the documented limit or is not a valid value** - open [TC-037277](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L542) and read the test name and objective, then open [TD-TC-037277.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-037277.json#L14) → `Standard Message Data Segment → AccountNumber`: actual `5533529812438615`; expected: A valid Account Number of exactly 24 characters, or drop the test if no such value can be approved.
8. **'Different terminal' negative tests use a terminal BUYPASS does not know** - open [TC-037267](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L533) and read the test name and objective, then open [TD-TC-037267.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-037267.json#L9) → `Standard Message Data Segment → TerminalIdentifier`: actual `None`; expected: Use a second real terminal of the same merchant.
9. **EMV chip data is generated, not captured from a card or simulator** - open [TC-036643](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L2) and read the test name and objective, then open [TD-TC-036643.step1.purchase.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036643.step1.purchase.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum`: actual `2012091700000100000102171`; expected: Confirm the checksum of the host's current CA Public Key file before execution.
10. **Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value)** - open [TC-036710](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L65) and read the test name and objective, then open [TD-TC-036710.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036710.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber`: actual `5560962461667307`; expected: Client to supply the value; recalculate the segment length when it is filled in.
11. **Expiry format for stored credentials (entry mode 10) not stated** - open [TC-036742](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L95) and read the test name and objective, then open Card Discretionary Block Data (entry mode 10 steps): actual `0827`; expected: Confirm the expiry format for entry mode 10 with BUYPASS.
12. **Expected Response Code not stated for a step, or several codes accepted** - open [TC-036655](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L14) and read the test name and objective, then open test case record [test_cases.jsonl line 14](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L14) → `step 2 expected_response`: actual `step 2 expected_response` = `null`; expected: State the expected Response Code for this transaction type (from BUYPASS or a reference run).
13. **Totals Request device versions are generated placeholders** - open [TC-036655](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L14) and read the test name and objective, then open [TD-TC-036655.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036655.step3.totals.json#L5) → `Totals Data Segment`: actual `57IGUO8K, 2BKE2I93, L7Y1AMQS`; expected: Use the versions of the certified device that runs the test.
14. **Other points to confirm** - open [TC-036787](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L138) and read the test name and objective, then open TD-TC-036787.step2.completion.json: actual `(absent)`; expected: Confirm with BUYPASS whether a completion of an EMV authorization is sent without Segment 130.
15. **Totals: Authorization Only (AO) bucket after the flow** - open [TC-036801](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L152) and read the test name and objective, then open [TD-TC-036801.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036801.step3.totals.json#L5) → `Totals Data Segment`: actual `CC  `; expected: Confirm with BUYPASS whether the AO bucket is sent after the authorization is completed.
16. **Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts** - open [TC-037056](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L375) and read the test name and objective, then open [TD-TC-037056.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-037056.step2.totals.json#L5) → `Totals Data Segment`: actual `count 00001, amount 00000000, grand total 00000000`; expected: Confirm with BUYPASS how a negative net amount is reported in the Totals Request.
17. **ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context** - open [TC-037267](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L533) and read the test name and objective, then open test case record [test_cases.jsonl line 533](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L533) → `spec_basis[0]`: actual `spec_basis[0]` = p.637: "Transaction The Terminal Transaction Number should be unique for each Number Original Auth (aka Estimated Auth). This field should be sent with the same value for all subsequent transactions tied to this original"; expected: Quote the text exactly as it appears on the page.

## Summary for BA

**17 defects in 16 of the 16 test cases; 7 of them are high priority.**

Raised in the BA defect log:

- Negative tests whose premise is not in ATL105 - the expected decline is not justified - 1 test case(s) (BA review 19-11-2026 (Segment 108); new in this run (0 test cases in 27-11)).

Also found by the validator (high priority):

- Follow-on steps send the keyed card's expiry as MMYY instead of YYMM - 3 test case(s) (new in this run (0 test cases in 27-11)).
- Other negative tests that break a second rule besides the one under test - 8 test case(s) (also in 27-11 (3 test cases)).
- Totals Request does not match the transactions of the flow - 4 test case(s) (also in 27-11 (28 test cases)).
- The Terminal Identifier is a generated placeholder, yet the test cases are marked ready - 15 test case(s) (also in 27-11 (838 test cases)).
- Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator) - 8 test case(s) (also in 27-11 (11 test cases)).
- Positive boundary test: the value is not at the documented limit or is not a valid value - 1 test case(s) (new in this run (0 test cases in 27-11)).

Medium and low priority: 'Different terminal' negative tests use a terminal BUYPASS does not know (1); EMV chip data is generated, not captured from a card or simulator (10); Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value) (15); Expiry format for stored credentials (entry mode 10) not stated (3); Expected Response Code not stated for a step, or several codes accepted (3); Totals Request device versions are generated placeholders (5); Other points to confirm (2); Totals: Authorization Only (AO) bucket after the flow (1); Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts (1); ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context (3).

The risk is misleading test results and coverage, not a demonstrated host defect: the requests must match the scenario each test claims, and nothing can run before the real client values are supplied.

## ATL105 v2026-5 compendium grounding

The validator quotes the ATL105 specification text of release 2026-4 (above). Every defect kind of this sheet is also linked to the rules of the BUYPASS ATL105 v2026-5 Reference Compendium (847 rules, recorded in `knowledge_base/atl105_knowledge.db`). **Basis** = the compendium rule states the requirement the defect checks; **related** = rules to read with the finding; **outside the compendium** = the requirement is in a chapter the compendium does not cover, so the 2026-4 text quoted above is the only basis. Each rule id below was checked against the knowledge base when this sheet was written.

| Defect id | Defect | Test cases in the run | Compendium basis (v2026-5) | Related rules | Outside the compendium |
|---|---|---:|---|---|---|
| D-16 | Follow-on step sends the keyed card's MMYY expiry instead of YYMM | 59 | - | ELEM-A-RULE-036, ELEM-A-RULE-016, ELEM-A-RULE-015 | The card data of a follow-on (reversal, time-out reversal, cancellation, void, completion) as YYMM is stated in ATL105 Chapter 10 (Sections 10.1.8.2 and 10.1.1.2 of release 2026-4), which the compendium does not cover; the validator quotes that text word for word. |
| D-09 | A negative test breaks more than the one rule it is meant to break | 125 | - | VARINFO-RULE-044, ELEM-A-RULE-112, CODE-RULE-033, ELEM-A-RULE-016 | - |
| D-01 | Totals Request: card bucket count/amount does not match the transactions of the flow | 32 | CODE-RULE-052, CODE-RULE-053, SEG-RULE-058, SEG-RULE-059 | SEG-RULE-057 | - |
| C-02 | Negative test premise contradicts ATL105 (the rule it claims to break does not exist) | 1 | - | SEG-RULE-061, SEG-RULE-043 | - |
| I-01 | Terminal Identifier is a generated placeholder | 539 | - | ELEM-A-RULE-111, ELEM-A-RULE-112, SEG-RULE-008 | - |
| D-11 | Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator) | 416 | - | SEG-RULE-007, SEG-RULE-012, VARINFO-RULE-013, VARINFO-RULE-044, VARINFO-RULE-098, VARINFO-RULE-059, SEG-RULE-116 | - |
| D-15 | Positive boundary test: the value is not at the documented limit or is not a valid value | 1 | - | - | - |
| C-07 | 'Different terminal' negative uses a generated terminal that is not set up at BUYPASS | 35 | - | ELEM-A-RULE-112, CODE-RULE-033, VARINFO-RULE-084 | - |
| I-04 | EMV chip data is generated, not from a card / simulator | 143 | - | SEG-RULE-116, ELEM-B-RULE-083 | - |
| I-12 | Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value) | 540 | - | SEG-RULE-073, SEG-RULE-002 | - |
| C-04 | Expected Response Code not stated for a step, or several codes accepted | 209 | - | ELEM-A-RULE-090, ELEM-A-RULE-091, ELEM-A-RULE-092 | - |
| I-05 | Totals Request device versions are generated placeholders | 86 | - | SEG-RULE-055, SEG-RULE-056 | - |
| S-01 | Expiry format for stored credentials (entry mode 10) not stated | 58 | - | CODE-RULE-024, VARINFO-RULE-060, ELEM-A-RULE-036, ELEM-A-RULE-016 | - |
| S-05 | Other points to confirm | 22 | - | - | - |
| S-02 | Totals: Authorization Only (AO) bucket after the flow | 8 | - | CODE-RULE-053, SEG-RULE-058 | - |
| S-06 | Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts | 8 | - | CODE-RULE-052 | - |
| Q-03 | Quote is not word-for-word | 36 | - | - | - |
| Q-04 | Citation or device checkpoint from an unrelated section or document | 1 | - | - | - |

Basis rules, word for word from the compendium:

- **CODE-RULE-052** (compendium p.292; spec p9-8): "Local totals: Purchase +count/+amount; Reversal −count/−amount; Merchandise Return +count/−amount; Account Verify +count only. p9-8"
- **CODE-RULE-053** (compendium p.292; spec p9-8): "Grand total excludes AO, SV1, SV3, SV4, HD; non-gift card cancellations subtract from AO. p9-8"
- **SEG-RULE-058** (compendium p.39; spec p12-20): "Seg 105 card type with no data -> its category total is not sent (sent only when data occurs). (p12-20)"
- **SEG-RULE-059** (compendium p.39; spec p12-20): "Seg 105 category totals -> identified by Card Label (4), Count (5), Amount (8). (p12-20)"

### v2026-5 rule changes that touch this run

Segments sent by the run's requests: 100 (818), 105 (86), 111 (819), 130 (144). Appendix I tables sent in Segment 111: 003 (10), 004 (1), 005 (819), 006 (8), 007 (7), 012 (8), 014 (8), 018 (8), 028 (3), 029 (3), 030 (235), 031 (819), 032 (90), 040 (6), 041 (8), 042 (8), 049 (89), 055 (8), 060 (8), 082 (8).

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
Run key `.tmp_first_data_standard_gift_card_stored_value:main:20261130-165657-ffad41` - 35 result(s) recorded by the AI / SME review between 2026-11-30T18:10 and 2026-11-30T18:39: NEEDS_SME 14 · CONFIRMED 8 · REJECTED 7 · COMPLIANT 5 · NEW_DEFECT 1. Every rule id and quote was checked against the ATL105 v2026-5 compendium when it was recorded (`add-finding` refuses anything else); corrected results are replaced by their correction.

| # | Result id | Verdict | Test case | Defect id | Field | Observed | Expected | Compendium basis | Confidence | Rationale | By |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | `c155b6aa` | **COMPLIANT** | TC-036642 | NONE | Segment 111 -> Table 082 | `Table 082 (absent)` | Table 082 on Incremental Authorization transaction types | CODE-RULE-063 | high | Worklist main A1: Opened TD-TC-036642.json and its sidecar. The test case is a Purchase/Capture approved (BR61_TS1_TC2), not an Incremental Authorization series, so the rule's Table 082 expectation does not apply to this request. | copilot |
| 2 | `fc53534d` | **COMPLIANT** | TC-036642 | NONE | Segments 102/111 -> non-fuel product measurement | `No Segment 102 or Table 078` | Apply when non-fuel product data is carried | ELEM-B-RULE-140 | high | Worklist main A2: Opened TD-TC-036642.json and its sidecar. The request has no product-code segment or Table 078; compliance is limited to the absence of this conditional payload - no fleet product payload was validated. | copilot |
| 3 | `ee366946` | **COMPLIANT** | TC-036647 | NONE | Segment 111 -> Table 082 | `Present, length 004, value 6813` | Table 082 with a 4-character Terminal Transaction Number | VARINFO-RULE-195 | high | Worklist main A3: Opened TD-TC-036647.json and its sidecar. The 'Decision table: Purchase/Capture with incremental = original' (BR61_TS1_TC7) request sends Table 082 with length 004 (6813, an awaited client value). The mandate is for Discover only; the First Data Standard Gift Card Stored Value requ | copilot |
| 4 | `3aeedaea` | **NEEDS_SME** | TC-036647 | NONE | Segment 111 -> Table 082 | `6813; awaiting_client_value` | Unique TTN per open original IA; retained across its series | VARINFO-RULE-196 | medium | Worklist main A4: Opened TD-TC-036647.json and its sidecar, which explicitly awaits a unique client/simulator transaction ID for Table 082. A single original request with a provisional value cannot establish terminal-wide uniqueness or retention across subsequent transactions of the series. | copilot |
| 5 | `60166e1f` | **COMPLIANT** | TC-036647 | NONE | Segment 111 -> Table 082 | `Present, length 004, value 6813` | Table 082 may be sent; the optionality statement covers Visa / MasterCard / Amex | VARINFO-RULE-197 | high | Worklist main A5: Opened TD-TC-036647.json and its sidecar. The rule makes Table 082 optional for Visa, MasterCard and Amex; the First Data Standard Gift Card Stored Value request sends it anyway, so its presence cannot break the rule. | copilot |
| 6 | `2c88ca09` | **COMPLIANT** | TC-036741 | NONE | Segment 111 -> Table 032 | `08001C` | Do not send or interpret sub-table 11 as a refund authorization indicator | VARINFO-RULE-167 | high | Worklist main A6: Opened TD-TC-036741.json and its sidecar; Table 032 carries sub-table(s) 08, not the reserved sub-table 11. | copilot |
| 7 | `bfe041e9` | **NEEDS_SME** | TC-036741 | NONE | Request I-049/18; response K-034 | `I-049=021C; gating sub-table 18 absent; no captured response` | Check a returned Table 034 against its request gate | ADDINFO-RULE-046 | medium | Worklist main A7: Opened TD-TC-036741.json and its sidecar. The request lacks Table 049 sub-table 18, but no actual Segment 112 response is supplied; the response table's presence, value and length cannot be certified from a request. | copilot |
| 8 | `b4553f5c` | **NEEDS_SME** | TC-036741 | NONE | Request I-049/22; response K-038 | `I-049=021C; gating sub-table 22 absent; no captured response` | Check a returned Table 038 against its request gate | ADDINFO-RULE-051 | medium | Worklist main A8: Opened TD-TC-036741.json and its sidecar. The request lacks Table 049 sub-table 22, but no actual Segment 112 response is supplied; the response table's presence, value and length cannot be certified from a request. | copilot |
| 9 | `8dbe0a42` | **NEEDS_SME** | TC-036741 | NONE | Request I-049/26; response K-039 | `I-049=021C; gating sub-table 26 absent; no captured response` | Check a returned Table 039 against its request gate | ADDINFO-RULE-058 | medium | Worklist main A9: Opened TD-TC-036741.json and its sidecar. The request lacks Table 049 sub-table 26, but no actual Segment 112 response is supplied; the response table's presence, value and length cannot be certified from a request. | copilot |
| 10 | `34a3db33` | **NEEDS_SME** | TC-036741 | NONE | Request I-049/25; response K-044 | `I-049=021C; gating sub-table 25 absent; no captured response` | Check a returned Table 044 against its request gate | ADDINFO-RULE-060 | medium | Worklist main A10: Opened TD-TC-036741.json and its sidecar. The request lacks Table 049 sub-table 25, but no actual Segment 112 response is supplied; the response table's presence, value and length cannot be certified from a request. | copilot |
| 11 | `52c7e48c` | **NEEDS_SME** | TC-036741 | NONE | Request I-049/27; response K-045 | `I-049=021C; gating sub-table 27 absent; no captured response` | Check a returned Table 045 against its request gate | ADDINFO-RULE-061 | medium | Worklist main A11: Opened TD-TC-036741.json and its sidecar. The request lacks Table 049 sub-table 27, but no actual Segment 112 response is supplied; the response table's presence, value and length cannot be certified from a request. | copilot |
| 12 | `c9f9853d` | **NEEDS_SME** | TC-036741 | NONE | Request I-049/28; response K-046 | `I-049=021C; gating sub-table 28 absent; no captured response` | Check a returned Table 046 against its request gate | ADDINFO-RULE-062 | medium | Worklist main A12: Opened TD-TC-036741.json and its sidecar. The request lacks Table 049 sub-table 28, but no actual Segment 112 response is supplied; the response table's presence, value and length cannot be certified from a request. | copilot |
| 13 | `a4a40ae8` | **NEEDS_SME** | TC-036741 | NONE | Request I-049/30; response K-047 | `I-049=021C; gating sub-table 30 absent; no captured response` | Check a returned Table 047 against its request gate | ADDINFO-RULE-063 | medium | Worklist main A13: Opened TD-TC-036741.json and its sidecar. The request lacks Table 049 sub-table 30, but no actual Segment 112 response is supplied; the response table's presence, value and length cannot be certified from a request. | copilot |
| 14 | `dff9617f` | **CONFIRMED** | TC-036710 | D-16 (FIELD_12) | Step 2 Segment 100 -> CardDiscretionaryBlockData | `0632 (step 1 keyed MMYY 0632; Table 005=011)` | 3206 (expiry as YYMM in the follow-on) | - | medium | Worklist main C1: Opened TD-TC-036710.step1.purchase.json and TD-TC-036710.step2.reversal.json (line 15) with their sidecars. Step 2 is a follow-on of the keyed step 1 (expiry MMYY 0632) and repeats 0632, which read in the storage format YYMM is month 32 - not a valid month. The stored value card tr | copilot |
| 15 | `55477087` | **REJECTED** | TC-036643 | D-09 (FIELD_78) | Segment 100 -> PromptCode -> CardType | `0078 (card type 078)` | An Appendix E-2b financial card type of the stored value card (SVC) family (078 is listed as '078 Phone Stored value'); not 020 Credit | - | high | Worklist main C2: Opened TD-TC-036643.step1.purchase.json. The validator expects card type 020 (Credit) on every request, but this is a First Data Standard Gift Card Stored Value test and Appendix E-2b lists 078 as a financial Prompt Code card type of the stored value card (SVC) family; the 'not 020 | copilot |
| 16 | `9a030191` | **CONFIRMED** | TC-036655 | D-01 (TOTALS_FLOW_MISMATCH) | Step 3 Segment 105 -> totals | `CC count 00001, amount 00000000, grand total 00000000` | bucket not sent, grand total 00000000 for this flow | CODE-RULE-052 | high | Worklist main C3: Opened all 3 requests and sidecars and recomputed the Section 9.2 effect of the financial legs (step1 type 0 purchase 1500; step2 type 8 reversal 1500): the expected card bucket is bucket not sent, grand total 00000000, but the totals request sends count 00001, amount 00000000, gra | copilot |
| 17 | `f4d761ea` | **REJECTED** | TC-036888 | C-02 (X_NEG_PREMISE) | Test objective (negative premise) | `Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 First Data Standard Gift Card Stored Value card (transa` | Keep the negative test: Mail/Phone Reversal is not a supported stored value card (SVC) transaction | - | high | Worklist main C4: Opened TD-TC-036888.json. The validator checks the premise against the credit card list of Section 10.1.2, but this is a test of First Data Standard Gift Card Stored Value: the stored value card (SVC) list of supported transactions does not include Mail/Phone Reversal, so the negat | copilot |
| 18 | `bf153bca` | **REJECTED** | TC-036642 | D-11 (FIELD_78) | Segment 100 -> PromptCode -> CardType | `0078 (card type 078)` | An Appendix E-2b financial card type of the stored value card (SVC) family (078 is listed as '078 Phone Stored value'); not 020 Credit | - | high | Worklist main C5: Opened TD-TC-036642.json. The validator expects card type 020 (Credit) on every request, but this is a First Data Standard Gift Card Stored Value test and Appendix E-2b lists 078 as a financial Prompt Code card type of the stored value card (SVC) family; the 'not 020' finding is a  | copilot |
| 19 | `2264d054` | **CONFIRMED** | TC-037277 | D-15 (X_BOUNDARY_NOT_AT_LIMIT) | Segment 100 -> AccountNumber | `5533529812438615 (16 characters)` | A valid value of exactly 24 characters | - | high | Worklist main C6: Opened TD-TC-037277.json and its sidecar. The positive boundary test claims the value is exactly at its documented maximum of 24, but the file sends 16 characters, so the boundary is not exercised; a declared stand-in must still meet the test's own format. | copilot |
| 20 | `e03c5e66` | **REJECTED** | TC-037267 | C-07 (X_NEG_RANDOM_TERMINAL) | Segment 100 -> TerminalIdentifier | `Segment 100 omitted; no TerminalIdentifier` | Do not infer a different generated terminal from an omitted segment | - | high | Worklist main C7: Opened TD-TC-037267.json. The negative objective (Required field Terminal Identifier omitted) does not set a different terminal; the finding's empty value comes from that design, not from an unregistered terminal. The recorded C-07 filter also treats the generated terminal as an en | copilot |
| 21 | `94494e6d` | **NEEDS_SME** | TC-036655 | C-04 (EXPECTED_RESPONSE_OPEN) | Expected Response Code | `? (FLAG)` | An operation-specific Response Code oracle | - | medium | Worklist main C8: Opened the test case definition, its request(s) and sidecar(s); the definition leaves the expected Response Code open (? (FLAG)). Keep the unresolved oracle for the SME rather than assert a code not supplied by verified evidence. Files opened: TD-TC-036655.step1.purchase.json, TD-T | copilot |
| 22 | `aaf89d6e` | **NEEDS_SME** | TC-036741 | S-01 (COF_EXPIRY_FORMAT) | Segment 100 -> CardDiscretionaryBlockData | `0227` | Clarify the expiry format for stored credentials | ELEM-A-RULE-036 | medium | Worklist main C9: Opened TD-TC-036741.json. The opened request uses stored-credential entry mode 10, not manual entry. The cited MMYY rule is conditional on manually keyed cards and cannot decide the stored-credential layout. | copilot |
| 23 | `3579d97d` | **NEEDS_SME** | TC-036787 | S-05 (EMV_COMPLETION_NO_CHIP_DATA) | Step 2 -> Segment 130 | `(absent)` | BUYPASS-confirmed chip-data requirements for this EMV completion | - | medium | Worklist main C10: Opened the original EMV request, the completion and their sidecars. The completion carries no chip-data segment; the worklist supplies no compendium basis that decides this completion-specific requirement. Files opened: TD-TC-036787.step1.auth-only.json, TD-TC-036787.step2.complet | copilot |
| 24 | `36a6d1e3` | **NEEDS_SME** | TC-036801 | S-02 (TOTALS_AO_BUCKET) | Segment 105 -> AO bucket | `CC  ` | Clarify the AO bucket treatment after the flow | CODE-RULE-053 | medium | Worklist main C11: Opened the flow and its sidecars. The grand-total exclusion of AO is stated, but the rules read do not settle a separate AO bucket after this flow; the arithmetic finding of the same flow is reviewed separately and is not extended to this point. Files opened: TD-TC-036801.step1.au | copilot |
| 25 | `00bdec2d` | **NEEDS_SME** | TC-037056 | S-06 (TOTALS_NEGATIVE_NET) | Segment 105 -> totals | `count 00001, amount 00000000, grand total 00000000` | BUYPASS-confirmed encoding of a negative amount after the return | CODE-RULE-052 | medium | Worklist main C12: Opened both requests and sidecars. The return reduces the dollar total, but no signed representation of a negative amount is established and the sidecar awaits the device totals. Files opened: TD-TC-037056.step1.return.json, TD-TC-037056.step2.totals.json. | copilot |
| 26 | `3acba6d1` | **CONFIRMED** | TC-036642 | I-12 (KB_DECLARED_STAND_IN) | Standard Message Data Segment -> AccountNumber | `5560854884524332` | Replace with the client value declared by the matching sidecar | - | high | Worklist main E1: Opened TD-TC-036642.json (line 14) and its test_data_meta sidecar; valueSubstitutions declares this exact wireKey and sentValue as awaiting_client_value. The comparison-only finding is awaiting input, not a test-data defect; unrelated format/content findings are not rejected. | copilot |
| 27 | `cbc6b43b` | **CONFIRMED** | TC-036643 | I-12 (KB_DECLARED_STAND_IN) | Standard Message Data Segment -> AccountNumber | `5562713501364415` | Replace with the client value declared by the matching sidecar | - | high | Worklist main E2: Opened TD-TC-036643.step1.purchase.json (line 14) and its test_data_meta sidecar; valueSubstitutions declares this exact wireKey and sentValue as awaiting_client_value. The comparison-only finding is awaiting input, not a test-data defect; unrelated format/content findings are not  | copilot |
| 28 | `3045a36d` | **CONFIRMED** | TC-036710 | D-16 (FIELD_12) | Step 2 Segment 100 -> CardDiscretionaryBlockData | `0632 (step 1 keyed MMYY 0632; Table 005=011)` | 3206 (expiry as YYMM in the follow-on) | - | medium | Worklist main E3: Opened TD-TC-036710.step1.purchase.json and TD-TC-036710.step2.reversal.json (line 15) with their sidecars. Step 2 is a follow-on of the keyed step 1 (expiry MMYY 0632) and repeats 0632, which read in the storage format YYMM is month 32 - not a valid month. The stored value card tr | copilot |
| 29 | `e951c21c` | **CONFIRMED** | TC-037277 | D-15 (X_BOUNDARY_NOT_AT_LIMIT) | Segment 100 -> AccountNumber | `5533529812438615 (16 characters)` | A valid value of exactly 24 characters | - | high | Worklist main E4: Opened TD-TC-037277.json and its sidecar. The positive boundary test claims the value is exactly at its documented maximum of 24, but the file sends 16 characters, so the boundary is not exercised; a declared stand-in must still meet the test's own format. | copilot |
| 30 | `ed287569` | **NEEDS_SME** | TC-036643 | C-05 | Segment 100 -> PromptCode -> CardType | `0078 (078 Phone Stored value); card type 078 in 818 of 818 test data files with a financial Prompt Code` | The Appendix E-2b card type BUYPASS uses for First Data Standard Gift Card Stored Value | - | medium | Additional review (not in the worklist): opened TD-TC-036643.step1.purchase.json and counted the card types of the network's test data. This is the First Data Standard Gift Card Stored Value business requirement (Appendix C authorizer 55 First Data™ Standard Gift Card Stored value/Gift), but its req | copilot |
| 31 | `19f4a6bd` | **REJECTED** | TC-036742 | D-09 (COF_INDICATORS_MISSING) | Step 1 Segment 111 -> Table 056 sub-table 09 | `Table 005=101, 032=08001C, 049=021C; Table 056 not sent` | No Table 056 sub-table 09 for a First Data Standard Gift Card Stored Value card; the COF indicators 032/08 and 049/02 are sent | - | high | Additional review of easy-read card P3 (COF_INDICATORS_MISSING, not in the worklist): opened TD-TC-036742.step1.purchase.json and its sidecar. The subsequent credential-on-file request already sends Table 032/08=C and Table 049/02=C. The only item the validator misses is Table 056 sub-table 09, the  | copilot |
| 32 | `6bace5c9` | **CONFIRMED** | TC-037267 | D-09 (TABLE_030_MISSING) | Step 1 Segment 111 -> Table 030 | `tables sent: 005, 031` | Table 030 (10 characters) for the certified terminal | VARINFO-RULE-044 | high | Additional review of easy-read card P4 (TABLE_030_MISSING, not in the worklist): opened TD-TC-037267.json and its sidecar. The step is a credential-on-file transaction (entry mode 10) and sends no Table 030; the negative objective ('Required field Terminal Identifier omitted') targets another rule,  | copilot |
| 33 | `00415e1b` | **REJECTED** | TC-036741 | D-11 (COF_INDICATORS_MISSING) | Step 1 Segment 111 -> Table 056 sub-table 09 | `Table 005=101, 032=08001C, 049=021C; Table 056 not sent` | No Table 056 sub-table 09 for a First Data Standard Gift Card Stored Value card; the COF indicators 032/08 and 049/02 are sent | - | high | Additional review of easy-read card P9 (COF_INDICATORS_MISSING, not in the worklist): opened TD-TC-036741.json and its sidecar. The subsequent credential-on-file request already sends Table 032/08=C and Table 049/02=C. The only item the validator misses is Table 056 sub-table 09, the MasterCard MIT/ | copilot |
| 34 | `294e52e0` | **REJECTED** | TC-036802 | D-11 (FIELD_105_13) | Step 2 Segment 105 -> CardLabel | `'AO'` | 'AO' (Section 9.2 category of this flow), as sent | - | high | Additional review of easy-read card P10 (FIELD_105_13, not in the worklist): opened TD-TC-036802.step1.auth-only.json, TD-TC-036802.step2.totals.json. The totals request (line 20) uses the 'AO' category and every financial step is an Authorization Only, which Section 9.2 groups under 'AO'. The valid | copilot |
| 35 | `02b0e9dd` | **NEW_DEFECT** | TC-036655 | NEW | Step 3 Segment 105 -> CardLabel | `'CC  '` | 'SV2 ' for the First Data Standard Gift Card Stored Value transactions of this flow | - | high | Additional review (not in the worklist; corrects the earlier result, which was recorded under the validator id D-11 and so also labelled the unrelated D-11 findings of this test case): opened TD-TC-036655.step1.purchase.json, TD-TC-036655.step2.reversal.json, TD-TC-036655.step3.totals.json. The fina | copilot |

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
- **ATL105 2026-3, PDF p.129** [result 14]: "followed by the 4-digit expiration date (Storage format:  YYMM)"
- **compendium p.275** [result 15]: "078 Phone Stored value"
- **CODE-RULE-052** (compendium p.292; spec p9-8) [result 16]: "Local totals: Purchase +count/+amount; Reversal −count/−amount; Merchandise Return +count/−amount"
- **ATL105 2026-3, PDF p.126** [result 17]: "The following point-of-sale transactions are supported for SVC processing:"
- **compendium p.275** [result 18]: "078 Phone Stored value"
- **ELEM-A-RULE-036** (compendium p.80; spec p13-32) [result 22]: "Manually keyed card → expiration date MMYY in No. 12"
- **CODE-RULE-053** (compendium p.292; spec p9-8) [result 24]: "Grand total excludes AO, SV1, SV3, SV4, HD"
- **CODE-RULE-052** (compendium p.292; spec p9-8) [result 25]: "Merchandise Return +count/−amount"
- **ATL105 2026-3, PDF p.129** [result 28]: "followed by the 4-digit expiration date (Storage format:  YYMM)"
- **compendium p.275** [result 30]: "078 Phone Stored value"
- **ATL105 2026-3, PDF p.142** [result 31]: "used to indicate category and subcategory data for Cardholder initiated transaction (CIT) and Merchant initiated transactions (MIT) for MasterCard card type"
- **VARINFO-RULE-044** (compendium p.258; spec pI-19) [result 32]: "EMV, internet (mCommerce, eCommerce, In-App) or COF txn → Table 030 present, 10 chars"
- **ATL105 2026-3, PDF p.142** [result 33]: "used to indicate category and subcategory data for Cardholder initiated transaction (CIT) and Merchant initiated transactions (MIT) for MasterCard card type"
- **ATL105 2026-3, PDF p.69** [result 34]: "AO Authorization only"
- **ATL105 2026-3, PDF p.69** [result 35]: "SV2 Stored value card (POS/CAT)—Purchase/Capture; Merchandise Return"
<!-- ATL105-KB:AI-REVIEW:END -->

<a id="appendix"></a>

## Appendix - run files checked, documents and how this sheet was produced

The run's `MANIFEST.json` lists 1,882 files with their SHA-256; 1,882 of them are in the folder. Files these test cases use:

| File | SHA-256 | Same as MANIFEST.json |
|---|---|---|
| [test_cases/test_cases.jsonl](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl) | `54dca80f65260ca7…` | yes |
| [test_data/TD-TC-036710.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036710.step1.purchase.json) | `f4e9fd45195be058…` | yes |
| [test_data/TD-TC-036710.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036710.step2.reversal.json) | `a81a7d06db12fc65…` | yes |
| [test_data/TD-TC-036726.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036726.step1.purchase.json) | `cdae88601a96e056…` | yes |
| [test_data/TD-TC-036726.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036726.step2.reversal.json) | `9aafce04d24b0e79…` | yes |
| [test_data/TD-TC-036643.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036643.step1.purchase.json) | `2673c5dcef280e2a…` | yes |
| [test_data/TD-TC-036643.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036643.step2.reversal.json) | `13fbb5f3c6b106a7…` | yes |
| [test_data/TD-TC-036742.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036742.step1.purchase.json) | `c1912c6bfa86fbba…` | yes |
| [test_data/TD-TC-036742.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036742.step2.reversal.json) | `52e9fdc3887c0bc8…` | yes |
| [test_data/TD-TC-037267.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-037267.json) | `e970cab47d3280d7…` | yes |
| [test_data/TD-TC-037276.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-037276.json) | `e4b756bd4a24b01f…` | yes |
| [test_data/TD-TC-036655.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036655.step1.purchase.json) | `e892ae640b6337ab…` | yes |
| [test_data/TD-TC-036655.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036655.step2.reversal.json) | `7174c82e6eb68626…` | yes |
| [test_data/TD-TC-036655.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036655.step3.totals.json) | `4c95bf66760a46d5…` | yes |
| [test_data/TD-TC-036672.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036672.step1.purchase.json) | `2fcc3743656a627d…` | yes |
| [test_data/TD-TC-036672.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036672.step2.reversal.json) | `649dabbd331fade5…` | yes |
| [test_data/TD-TC-036672.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036672.step3.totals.json) | `835e165ba14e60f3…` | yes |
| [test_data/TD-TC-036888.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036888.json) | `fbccbb999f0c88ea…` | yes |
| [test_data/TD-TC-036642.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036642.json) | `7ae7ba84d3ff3485…` | yes |
| [test_data/TD-TC-036741.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036741.json) | `0825e2fde75c2d1e…` | yes |
| [test_data/TD-TC-036802.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036802.step1.auth-only.json) | `eaa8690d108308e1…` | yes |
| [test_data/TD-TC-036802.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036802.step2.totals.json) | `b0062fc60c30a520…` | yes |
| [test_data/TD-TC-037277.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-037277.json) | `dab61b31ce2b5627…` | yes |
| [test_data/TD-TC-036787.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036787.step1.auth-only.json) | `bc698387962f4b9a…` | yes |
| [test_data/TD-TC-036787.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036787.step2.completion.json) | `b66acfdc8db20279…` | yes |
| [test_data/TD-TC-036801.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036801.step1.auth-only.json) | `95ed51b34e38698f…` | yes |
| [test_data/TD-TC-036801.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036801.step2.completion.json) | `007034ca8aef5d8e…` | yes |
| [test_data/TD-TC-036801.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-036801.step3.totals.json) | `4e5a56f58f38e1e7…` | yes |
| [test_data/TD-TC-037056.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-037056.step1.return.json) | `1c7a6698afb34647…` | yes |
| [test_data/TD-TC-037056.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/.tmp_first_data_standard_gift_card_stored_value/test_data/TD-TC-037056.step2.totals.json) | `d0ca7497a97e5c3c…` | yes |

The other 876 test data files of the run were read as well, for the checks across test cases (Sequence Number per terminal, identical requests).

| Document | What it is |
|---|---|
| [Result_MD_Folder/ATL105-TD-Validation-Summary.md](Result_MD_Folder/ATL105-TD-Validation-Summary.md) | Summary: every finding with the ATL105 section, PDF page, printed page and exact text, how to check it by hand and the fix |
| [Result_MD_Folder/TC-036710.md](Result_MD_Folder/TC-036710.md) | BR61_TS5_TC2: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-036726.md](Result_MD_Folder/TC-036726.md) | BR61_TS6_TC2: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-036643.md](Result_MD_Folder/TC-036643.md) | BR61_TS1_TC3: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-036742.md](Result_MD_Folder/TC-036742.md) | BR61_TS7_TC2: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-037267.md](Result_MD_Folder/TC-037267.md) | BR61_TS61_TC1: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-037276.md](Result_MD_Folder/TC-037276.md) | BR61_TS26_TC1: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-036655.md](Result_MD_Folder/TC-036655.md) | BR61_TS1_TC15: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-036672.md](Result_MD_Folder/TC-036672.md) | BR61_TS2_TC16: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-036888.md](Result_MD_Folder/TC-036888.md) | BR61_TS11_TC34: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-036642.md](Result_MD_Folder/TC-036642.md) | BR61_TS1_TC2: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-036741.md](Result_MD_Folder/TC-036741.md) | BR61_TS7_TC1: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-036802.md](Result_MD_Folder/TC-036802.md) | BR61_TS9_TC31: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-037277.md](Result_MD_Folder/TC-037277.md) | BR61_TS2_TC1: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-036787.md](Result_MD_Folder/TC-036787.md) | BR61_TS9_TC16: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-036801.md](Result_MD_Folder/TC-036801.md) | BR61_TS9_TC30: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-037056.md](Result_MD_Folder/TC-037056.md) | BR61_TS17_TC3: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Manual Validation/TC-036710-Manual-Validation.md](Manual%20Validation/TC-036710-Manual-Validation.md) | BR61_TS5_TC2: step-by-step manual validation guide with the ATL105 extracts |
| [Manual Validation/TC-036726-Manual-Validation.md](Manual%20Validation/TC-036726-Manual-Validation.md) | BR61_TS6_TC2: step-by-step manual validation guide with the ATL105 extracts |
| [Manual Validation/TC-036643-Manual-Validation.md](Manual%20Validation/TC-036643-Manual-Validation.md) | BR61_TS1_TC3: step-by-step manual validation guide with the ATL105 extracts |
| [Manual Validation/TC-036742-Manual-Validation.md](Manual%20Validation/TC-036742-Manual-Validation.md) | BR61_TS7_TC2: step-by-step manual validation guide with the ATL105 extracts |
| [Manual Validation/TC-037267-Manual-Validation.md](Manual%20Validation/TC-037267-Manual-Validation.md) | BR61_TS61_TC1: step-by-step manual validation guide with the ATL105 extracts |

Produced with (from `core-auth-ai-validation-framework/regression-artifact-validator`): `python knowledge_base/atl105_kb.py validate-run --run C:\Users\F5QGZOJ\Downloads\65_BR_dump_27_11\.tmp_first_data_standard_gift_card_stored_value --out "C:\Users\F5QGZOJ\OneDrive - Fiserv Corp\Desktop\TestAISol\core-auth-ai-validation-framework\regression-artifact-validator\65_BR_dump_27_11_output\first_data_standard_gift_card_stored_value" --label 65BR-27-11 --compare-to mastercard_Credit_27_11_24:main:20261127-171107-62a3bc`. The validator ran on all 542 test cases of the run; this sheet covers the test cases above.

