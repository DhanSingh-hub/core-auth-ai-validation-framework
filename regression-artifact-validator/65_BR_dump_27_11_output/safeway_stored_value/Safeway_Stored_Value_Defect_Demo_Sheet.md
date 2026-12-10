# Safeway Stored Value run 65BR-27-11: defect demo sheet for the BA review

> <!-- ATL105-KB:EASY-READ --> **Easier to read:** [Safeway_Stored_Value_Defect_Sheet_Easy_Read.md](Safeway_Stored_Value_Defect_Sheet_Easy_Read.md) lists only the defects, each with one example test case - test data, where the issue is, actual and expected value, what is wrong, and the ATL105 2026-3 PDF page to check it by hand. This sheet keeps the full technical detail.

## Purpose and scope

This sheet validates the AI-generated run `safeway_stored_value` (main run, 542 test cases) with the ATL105 validator and the ATL105 v2026-5 knowledge base. It shows what changed since the previous recorded run, every defect the validator finds with all affected test cases, and the actual and expected test data of representative test cases. Every finding was produced by the ATL105 validator from the test case definitions and their test data files, every ATL105 text quoted here was found word for word on its PDF page, and every compendium rule cited was checked against the knowledge base.

| Item | Value |
|---|---|
| Run | [safeway_stored_value](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/) - MasterCard Credit run of 27 Nov 2026, build `atl105-full-generated-51fcacc8c8` (only this run was used; its files were checked against the run's own MANIFEST.json - see the appendix) |
| Specification | BUYPASS Platform ATL105 Message Format Specifications, release 2026-4 (October 09, 2026) - the attached `BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-4 (1).pdf` |
| Test cases | [TC-018900](#tc-018900), [TC-018916](#tc-018916), [TC-018833](#tc-018833), [TC-018932](#tc-018932), [TC-019457](#tc-019457), [TC-019466](#tc-019466), [TC-018845](#tc-018845), [TC-018862](#tc-018862), [TC-019078](#tc-019078), [TC-018832](#tc-018832), [TC-018931](#tc-018931), [TC-018992](#tc-018992), [TC-019467](#tc-019467), [TC-018977](#tc-018977), [TC-018991](#tc-018991), [TC-019246](#tc-019246) |
| AI result | FAIL 16 |
| Readiness | 16 `pending_sme` |

- **TC** = test case: what the test says it will exercise (`test_cases.jsonl`, one test case per line).
- **TD** = test data: the request prepared for transmission to the host (`test_data/TD-TC-....json`).
- **DS** = data segment (Segment 100, 111, ...); **on the wire** = actually included in the transmitted request.
- **Element** = ATL105 data element (Chapter 13); **Table** = Variable Information table in Segment 111 (Appendix I).
- **FAIL** = must be fixed; **BLOCKED** = cannot run until a client or run-time value is supplied; **REVIEW** = to correct or to confirm with BUYPASS.

These are composition defects in the delivered test cases and test data, found by reading them against ATL105 - not observed production failures. No host transactions were executed for this review.

## What changed since the 27-11 run

The same validator (same ATL105 rules) was run on the 27-11 run (`mastercard_Credit_27_11_24`, 839 test cases, 1,440 test data files: FAIL 34 · BLOCKED 804 · REVIEW 1) and on this run (542 test cases, 905 test data files: FAIL 541 · REVIEW 1), so the counts below can be compared. Both runs are recorded in the ATL105 knowledge base (run keys `mastercard_Credit_27_11_24:main:20261127-171107-62a3bc` and `safeway_stored_value:main:20261130-170610-049ac3`). A regenerated run changes test case ids, names and scenario numbers, so the defects are compared by kind.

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

[TC-018900](#tc-018900), [TC-018901](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L66), [TC-018902](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L67), [TC-018903](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L68), [TC-018905](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L70), [TC-018906](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L71), [TC-018907](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L72), [TC-018908](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L73), [TC-018909](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L74), [TC-018910](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L75), [TC-018911](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L76), [TC-018912](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L77), [TC-018916](#tc-018916), [TC-018917](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L81), [TC-018918](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L82), [TC-018919](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L83), [TC-018921](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L85), [TC-018922](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L86), [TC-018923](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L87), [TC-018924](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L88), [TC-018925](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L89), [TC-018926](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L90), [TC-018927](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L91), [TC-018928](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L92), [TC-018932](#tc-018932), [TC-018933](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L96), [TC-018934](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L97), [TC-018935](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L98), [TC-018937](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L100), [TC-018938](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L101), [TC-018939](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L102), [TC-018940](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L103), [TC-018941](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L104), [TC-018942](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L105), [TC-018943](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L106), [TC-018944](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L107), [TC-019124](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L271), [TC-019125](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L272), [TC-019130](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L276), [TC-019132](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L278), [TC-019133](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L279), [TC-019136](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L282), [TC-019137](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L283), [TC-019157](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L299), [TC-019158](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L300), [TC-019163](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L304), [TC-019165](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L306), [TC-019166](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L307), [TC-019169](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L310), [TC-019170](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L311), [TC-019190](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L327), [TC-019191](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L328), [TC-019195](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L332), [TC-019197](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L334), [TC-019198](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L335), [TC-019201](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L338), [TC-019202](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L339), [TC-019420](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L503), [TC-019422](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L505)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-018900](#tc-018900) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L65)) | `pending_sme` | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-018900.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018900.step1.purchase.json), [TD-TC-018900.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018900.step2.reversal.json) |
| [TC-018916](#tc-018916) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L80)) | `pending_sme` | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-018916.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018916.step1.purchase.json), [TD-TC-018916.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018916.step2.reversal.json) |
| [TC-018932](#tc-018932) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L95)) | `pending_sme` | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-018932.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018932.step1.purchase.json), [TD-TC-018932.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018932.step2.reversal.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-018900 | 2 | [TD-TC-018900.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018900.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `1031` | Card Discretionary Block Data is not valid |
| TC-018916 | 2 | [TD-TC-018916.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018916.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `0129` | Card Discretionary Block Data is not valid |
| TC-018932 | 2 | [TD-TC-018932.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018932.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `0427` | Card Discretionary Block Data is not valid |

### Expected behavior

- `CardDiscretionaryBlockData` = `3110` - the expiry as YYMM (the original's MMYY `1031` with month and year swapped), as every follow-on transaction sends it.

### Why this is a defect

- Note: test_data_meta/TD-TC-018900.step2.reversal.meta.json declares CardDiscretionaryBlockData as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '1031' (October 2031). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '3110'; the file repeats '1031', which read as YYMM is month '31' - not a valid month.
- Note: test_data_meta/TD-TC-018916.step2.reversal.meta.json declares CardDiscretionaryBlockData as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '0129' (January 2029). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '2901'; the file repeats '0129', which read as YYMM is month '29' - not a valid month.
- Note: test_data_meta/TD-TC-018932.step2.reversal.meta.json declares CardDiscretionaryBlockData as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '0427' (April 2027). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '2704'; the file repeats '0427', which read as YYMM is month '27' - not a valid month.

**BA explanation:** "A reversal, time-out reversal, cancellation or void is built from the card data stored with the original transaction, and ATL105 sends that card data as Account Number = YYMM. These follow-on steps copy the keyed MMYY expiry of the original (for example 0131 = January 2031), which read as YYMM is month 31. The follow-on can be rejected or not matched for a reason the test does not intend."

### Acceptance criteria

- Every follow-on step of a keyed original (Table 005 entry mode 01) sends the expiry as YYMM: month and year of the original's MMYY swapped (0131 -> 3101).
- The Segment 100 length does not change (4 characters either way).
- A regression check compares the follow-on expiry with the original's MMYY.

**Specification reference (ATL105, word for word):**

- Section 10.1.8.2 Track Support Requirements, PDF p.94 (printed 10-15): "The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date (Storage format – YYMM)." ([ATL105 text line 4564](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L4564))
- Section 10.1.1.2 Track Support, PDF p.81 (printed 10-2): "All follow-up transactions should use truncated Track 2 or truncated Track 2 facsimile." ([ATL105 text line 4062](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L4062))

**Test data excerpt - [TC-018900](#tc-018900), step 2, `TD-TC-018900.step2.reversal.json` (selected fields, actual then expected):**

```jsonc
// actual - line 15
"CardDiscretionaryBlockData": "1031",
// expected
"CardDiscretionaryBlockData": "3110",  // INFO: the wire message sends AccountNumber '=' this value: 5560917117356465=1031; D-16: expiry as YYMM - the original's MMYY 1031 with month and year swapped (follow-on transaction, Section 10.1.8.2); I-12: Client to supply the value; recalculate the segment length when it is filled in.
```

<a id="d2"></a>

## Defect 2: Other negative tests that break a second rule besides the one under test

**Priority:** High · **Kind:** Test data defect · **Test cases:** 8 shown (125 in the run) · **Defect id:** D-09 (also in 27-11 (3 test cases))

<details><summary>All 125 test cases of the run with this defect (click to expand)</summary>

[TC-018833](#tc-018833), [TC-018834](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L3), [TC-018835](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L4), [TC-018836](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L5), [TC-018840](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L9), [TC-018841](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L10), [TC-018850](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L18), [TC-018851](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L19), [TC-018852](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L20), [TC-018853](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L21), [TC-018857](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L25), [TC-018858](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L26), [TC-018868](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L35), [TC-018869](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L36), [TC-018870](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L37), [TC-018871](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L38), [TC-018875](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L42), [TC-018876](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L43), [TC-018884](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L50), [TC-018885](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L51), [TC-018886](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L52), [TC-018887](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L53), [TC-018891](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L57), [TC-018892](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L58), [TC-018900](#tc-018900), [TC-018901](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L66), [TC-018902](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L67), [TC-018903](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L68), [TC-018907](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L72), [TC-018908](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L73), [TC-018916](#tc-018916), [TC-018917](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L81), [TC-018918](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L82), [TC-018919](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L83), [TC-018923](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L87), [TC-018924](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L88), [TC-018932](#tc-018932), [TC-018933](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L96), [TC-018934](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L97), [TC-018935](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L98), [TC-018939](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L102), [TC-018940](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L103), [TC-018948](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L110), [TC-018949](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L111), [TC-018950](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L112), [TC-018951](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L113), [TC-018955](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L117), [TC-018956](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L118), [TC-018975](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L136), [TC-018976](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L137), [TC-018977](#tc-018977), [TC-018978](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L139), [TC-018989](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L150), [TC-018997](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L158), [TC-019014](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L174), [TC-019015](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L175), [TC-019016](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L176), [TC-019017](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L177), [TC-019029](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L189), [TC-019035](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L195), [TC-019053](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L210), [TC-019054](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L211), [TC-019055](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L212), [TC-019056](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L213), [TC-019065](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L221), [TC-019070](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L226), [TC-019077](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L231), [TC-019078](#tc-019078), [TC-019091](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L243), [TC-019092](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L244), [TC-019093](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L245), [TC-019094](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L246), [TC-019103](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L254), [TC-019108](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L259), [TC-019124](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L271), [TC-019125](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L272), [TC-019126](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L273), [TC-019127](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L274), [TC-019136](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L282), [TC-019141](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L287), [TC-019157](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L299), [TC-019158](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L300), [TC-019159](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L301), [TC-019160](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L302), [TC-019169](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L310), [TC-019174](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L315), [TC-019190](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L327), [TC-019191](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L328), [TC-019192](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L329), [TC-019193](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L330), [TC-019201](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L338), [TC-019205](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L342), [TC-019223](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L355), [TC-019224](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L356), [TC-019225](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L357), [TC-019226](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L358), [TC-019235](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L366), [TC-019240](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L371), [TC-019300](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L412), [TC-019301](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L413), [TC-019320](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L426), [TC-019321](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L427), [TC-019340](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L440), [TC-019341](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L441), [TC-019360](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L454), [TC-019361](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L455), [TC-019380](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L468), [TC-019381](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L469), [TC-019412](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L495), [TC-019414](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L497), [TC-019416](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L499), [TC-019418](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L501), [TC-019420](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L503), [TC-019422](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L505), [TC-019424](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L507), [TC-019455](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L531), [TC-019456](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L532), [TC-019457](#tc-019457), [TC-019458](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L534), [TC-019459](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L535), [TC-019460](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L536), [TC-019462](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L537), [TC-019463](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L538), [TC-019465](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L540), [TC-019466](#tc-019466)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-018900](#tc-018900) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L65)) | `pending_sme` | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-018900.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018900.step1.purchase.json), [TD-TC-018900.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018900.step2.reversal.json) |
| [TC-018916](#tc-018916) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L80)) | `pending_sme` | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-018916.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018916.step1.purchase.json), [TD-TC-018916.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018916.step2.reversal.json) |
| [TC-018833](#tc-018833) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L2)) | `pending_sme` | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-018833.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018833.step1.purchase.json), [TD-TC-018833.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018833.step2.reversal.json) |
| [TC-018932](#tc-018932) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L95)) | `pending_sme` | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-018932.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018932.step1.purchase.json), [TD-TC-018932.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018932.step2.reversal.json) |
| [TC-019457](#tc-019457) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L533)) | `pending_sme` | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Credential on File Recharge Card Required field Terminal Identifier omitted → declined | Required field Terminal Identifier omitted | [TD-TC-019457.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-019457.json) |
| [TC-019466](#tc-019466) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L541)) | `pending_sme` | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS EMV Contactless Chip Balance Inquiry Account Number one byte over its documented maximum length (24) → declined | Account Number one byte over its documented maximum length (24) | [TD-TC-019466.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-019466.json) |
| [TC-019078](#tc-019078) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L232)) | `pending_sme` | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm) | Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 Safeway Stored Value card (transaction not supported) -> declined | [TD-TC-019078.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-019078.json) |
| [TC-018977](#tc-018977) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L138)) | `pending_sme` | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) | Single rule broken: Authorization Only -> Purchase/Capture with Sequence Number not matching the original -> declined | [TD-TC-018977.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018977.step1.auth-only.json), [TD-TC-018977.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018977.step2.completion.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-018900 | 1 | [TD-TC-018900.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018900.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | `0078` | Prompt Code is not valid |
| TC-018900 | 2 | [TD-TC-018900.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018900.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | `8078` | Prompt Code is not valid |
| TC-018916 | 1 | [TD-TC-018916.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018916.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | `0078` | Prompt Code is not valid |
| TC-018916 | 2 | [TD-TC-018916.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018916.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | `8078` | Prompt Code is not valid |
| TC-018833 | 1 | [TD-TC-018833.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018833.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | `0078` | Prompt Code is not valid |
| TC-018833 | 2 | [TD-TC-018833.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018833.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | `8078` | Prompt Code is not valid |
| TC-018932 | 1 | [TD-TC-018932.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018932.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | `0078` | Prompt Code is not valid |
| TC-018932 | 1 | [TD-TC-018932.step1.purchase.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018932.step1.purchase.json#L27) → `Variable Information Data Segment` | `tables sent: 005, 031, 030, 032, 049` | The Credential on File indicators are missing |
| TC-018932 | 2 | [TD-TC-018932.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018932.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | `8078` | Prompt Code is not valid |
| TC-018932 | 2 | [TD-TC-018932.step2.reversal.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018932.step2.reversal.json#L27) → `Variable Information Data Segment` | `tables sent: 005, 031, 030, 032, 049` | The Credential on File indicators are missing |
| TC-019457 | 1 | [TD-TC-019457.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-019457.json#L10) → `Standard Message Data Segment → PromptCode` | `Q078` | Prompt Code is not valid |
| TC-019457 | 1 | [TD-TC-019457.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-019457.json#L27) → `Variable Information Data Segment` | `tables sent: 005, 031` | Table 030 (POS Condition Code) is missing |
| TC-019457 | 1 | [TD-TC-019457.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-019457.json#L27) → `Variable Information Data Segment` | `tables sent: 005, 031` | The Credential on File indicators are missing |
| TC-019466 | 1 | [TD-TC-019466.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-019466.json#L10) → `Standard Message Data Segment → PromptCode` | `E078` | Prompt Code is not valid |
| TC-019466 | 1 | [TD-TC-019466.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-019466.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `(empty)` | The card data is empty (Card Discretionary Block Data) |
| TC-019078 | 1 | [TD-TC-019078.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-019078.json#L10) → `Standard Message Data Segment → PromptCode` | `C078` | Prompt Code is not valid |
| TC-018977 | 1 | [TD-TC-018977.step1.auth-only.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018977.step1.auth-only.json#L10) → `Standard Message Data Segment → PromptCode` | `3078` | Prompt Code is not valid |
| TC-018977 | 2 | [TD-TC-018977.step2.completion.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018977.step2.completion.json#L10) → `Standard Message Data Segment → PromptCode` | `0078` | Prompt Code is not valid |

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

**Test data excerpt - [TC-018900](#tc-018900), step 1, `TD-TC-018900.step1.purchase.json` (selected fields, actual then expected):**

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

[TC-018845](#tc-018845), [TC-018846](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L15), [TC-018862](#tc-018862), [TC-018863](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L31), [TC-018880](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L47), [TC-018881](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L48), [TC-018896](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L62), [TC-018897](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L63), [TC-018912](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L77), [TC-018913](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L78), [TC-018928](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L92), [TC-018929](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L93), [TC-018944](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L107), [TC-018945](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L108), [TC-018960](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L122), [TC-018961](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L123), [TC-018991](#tc-018991), [TC-018992](#tc-018992), [TC-019031](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L191), [TC-019032](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L192), [TC-019067](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L223), [TC-019068](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L224), [TC-019105](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L256), [TC-019106](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L257), [TC-019138](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L284), [TC-019139](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L285), [TC-019171](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L312), [TC-019172](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L313), [TC-019203](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L340), [TC-019204](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L341), [TC-019237](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L368), [TC-019238](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L369)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-018845](#tc-018845) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L14)) | `pending_sme` | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture -> Purchase Reversal -> Totals Request | [TD-TC-018845.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018845.step1.purchase.json), [TD-TC-018845.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018845.step2.reversal.json), [TD-TC-018845.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018845.step3.totals.json) |
| [TC-018862](#tc-018862) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L30)) | `pending_sme` | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture -> Purchase Reversal -> Totals Request | [TD-TC-018862.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018862.step1.purchase.json), [TD-TC-018862.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018862.step2.reversal.json), [TD-TC-018862.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018862.step3.totals.json) |
| [TC-018992](#tc-018992) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L153)) | `pending_sme` | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only, then Totals Request (totals include it) → approved | Running total / state: Authorization Only approved -> Totals Request | [TD-TC-018992.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018992.step1.auth-only.json), [TD-TC-018992.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018992.step2.totals.json) |
| [TC-018991](#tc-018991) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L152)) | `pending_sme` | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-018991.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018991.step1.auth-only.json), [TD-TC-018991.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018991.step2.completion.json), [TD-TC-018991.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018991.step3.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-018845 | 3 | [TD-TC-018845.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018845.step3.totals.json#L5) → `Totals Data Segment` | `count 00001, amount 00000000, grand total 00000000` | The totals do not match the transactions of the flow |
| TC-018862 | 3 | [TD-TC-018862.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018862.step3.totals.json#L5) → `Totals Data Segment` | `count 00001, amount 00000000, grand total 00000000` | The totals do not match the transactions of the flow |
| TC-018992 | 2 | [TD-TC-018992.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018992.step2.totals.json#L5) → `Totals Data Segment` | `count 00001, amount 00001500, grand total 00000000` | The totals do not match the transactions of the flow |
| TC-018991 | 3 | [TD-TC-018991.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018991.step3.totals.json#L5) → `Totals Data Segment` | `count 00001, amount 00000000, grand total 00000000` | The totals do not match the transactions of the flow |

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

**Test data excerpt - [TC-018845](#tc-018845), step 3, `TD-TC-018845.step3.totals.json` (selected fields, actual then expected):**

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

[TC-019078](#tc-019078)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-019078](#tc-019078) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L232)) | `pending_sme` | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm) | Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 Safeway Stored Value card (transaction not supported) -> declined | [TD-TC-019078.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-019078.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-019078 | - | test case record [test_cases.jsonl line 232](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L232) → `test_objective` | `test_objective` = `Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 Safeway Stored Value card (transaction not supported) -> declined`; expected Response Code `1` | The rule this negative test claims to break is not in ATL105 |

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

**Test data excerpt - [TC-019078](#tc-019078), step 1, `TD-TC-019078.json` (selected fields, actual then expected):**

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

[TC-018832](#tc-018832), [TC-018833](#tc-018833), [TC-018834](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L3), [TC-018835](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L4), [TC-018836](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L5), [TC-018837](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L6), [TC-018838](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L7), [TC-018839](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L8), [TC-018840](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L9), [TC-018841](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L10), [TC-018842](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L11), [TC-018843](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L12), [TC-018844](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L13), [TC-018845](#tc-018845), [TC-018846](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L15), [TC-018847](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L16), [TC-018849](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L17), [TC-018850](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L18), [TC-018851](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L19), [TC-018852](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L20), [TC-018853](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L21), [TC-018854](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L22), [TC-018855](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L23), [TC-018856](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L24), [TC-018857](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L25), [TC-018858](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L26), [TC-018859](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L27), [TC-018860](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L28), [TC-018861](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L29), [TC-018862](#tc-018862), [TC-018863](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L31), [TC-018864](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L32), [TC-018866](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L33), [TC-018867](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L34), [TC-018868](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L35), [TC-018869](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L36), [TC-018870](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L37), [TC-018871](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L38), [TC-018872](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L39), [TC-018873](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L40), [TC-018874](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L41), [TC-018875](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L42), [TC-018876](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L43), [TC-018877](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L44), [TC-018878](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L45), [TC-018879](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L46), [TC-018880](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L47), [TC-018881](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L48), [TC-018883](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L49), [TC-018884](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L50), [TC-018885](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L51), [TC-018886](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L52), [TC-018887](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L53), [TC-018888](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L54), [TC-018889](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L55), [TC-018890](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L56), [TC-018891](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L57), [TC-018892](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L58), [TC-018893](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L59), [TC-018894](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L60), [TC-018895](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L61), [TC-018896](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L62), [TC-018897](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L63), [TC-018899](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L64), [TC-018900](#tc-018900), [TC-018901](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L66), [TC-018902](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L67), [TC-018903](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L68), [TC-018904](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L69), [TC-018905](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L70), [TC-018906](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L71), [TC-018907](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L72), [TC-018908](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L73), [TC-018909](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L74), [TC-018910](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L75), [TC-018911](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L76), [TC-018912](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L77), [TC-018913](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L78), [TC-018915](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L79), [TC-018916](#tc-018916), [TC-018917](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L81), [TC-018918](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L82), [TC-018919](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L83), [TC-018920](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L84), [TC-018921](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L85), [TC-018922](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L86), [TC-018923](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L87), [TC-018924](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L88), [TC-018925](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L89), [TC-018926](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L90), [TC-018927](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L91), [TC-018928](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L92), [TC-018929](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L93), [TC-018931](#tc-018931), [TC-018932](#tc-018932), [TC-018933](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L96), [TC-018934](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L97), [TC-018935](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L98), [TC-018936](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L99), [TC-018937](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L100), [TC-018938](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L101), [TC-018939](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L102), [TC-018940](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L103), [TC-018941](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L104), [TC-018942](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L105), [TC-018943](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L106), [TC-018944](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L107), [TC-018945](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L108), [TC-018947](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L109), [TC-018948](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L110), [TC-018949](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L111), [TC-018950](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L112), [TC-018951](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L113), [TC-018952](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L114), [TC-018953](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L115), [TC-018954](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L116), [TC-018955](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L117), [TC-018956](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L118), [TC-018957](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L119), [TC-018958](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L120), [TC-018959](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L121), [TC-018960](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L122), [TC-018961](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L123), [TC-018963](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L124), [TC-018964](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L125), [TC-018965](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L126), [TC-018966](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L127), [TC-018967](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L128), [TC-018968](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L129), [TC-018969](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L130), [TC-018970](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L131), [TC-018971](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L132), [TC-018972](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L133), [TC-018973](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L134), [TC-018974](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L135), [TC-018975](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L136), [TC-018976](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L137), [TC-018977](#tc-018977), [TC-018978](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L139), [TC-018979](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L140), [TC-018980](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L141), [TC-018981](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L142), [TC-018982](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L143), [TC-018983](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L144), [TC-018984](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L145), [TC-018985](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L146), [TC-018986](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L147), [TC-018987](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L148), [TC-018988](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L149), [TC-018989](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L150), [TC-018990](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L151), [TC-018991](#tc-018991), [TC-018992](#tc-018992), [TC-018993](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L154), [TC-018994](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L155), [TC-018995](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L156), [TC-018996](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L157), [TC-018997](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L158), [TC-018998](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L159), [TC-018999](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L160), [TC-019001](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L161), [TC-019002](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L162), [TC-019003](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L163), [TC-019004](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L164), [TC-019005](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L165), [TC-019006](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L166), [TC-019007](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L167), [TC-019008](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L168), [TC-019009](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L169), [TC-019010](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L170), [TC-019011](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L171), [TC-019012](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L172), [TC-019013](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L173), [TC-019014](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L174), [TC-019015](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L175), [TC-019016](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L176), [TC-019017](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L177), [TC-019018](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L178), [TC-019019](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L179), [TC-019020](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L180), [TC-019021](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L181), [TC-019022](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L182), [TC-019023](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L183), [TC-019024](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L184), [TC-019025](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L185), [TC-019026](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L186), [TC-019027](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L187), [TC-019028](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L188), [TC-019029](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L189), [TC-019030](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L190), [TC-019031](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L191), [TC-019032](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L192), [TC-019033](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L193), [TC-019034](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L194), [TC-019035](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L195), [TC-019036](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L196), [TC-019037](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L197), [TC-019039](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L198), [TC-019040](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L199), [TC-019041](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L200), [TC-019042](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L201), [TC-019044](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L202), [TC-019045](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L203), [TC-019046](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L204), [TC-019047](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L205), [TC-019049](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L206), [TC-019050](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L207), [TC-019051](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L208), [TC-019052](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L209), [TC-019053](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L210), [TC-019054](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L211), [TC-019055](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L212), [TC-019056](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L213), [TC-019057](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L214), [TC-019059](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L215), [TC-019060](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L216), [TC-019061](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L217), [TC-019062](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L218), [TC-019063](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L219), [TC-019064](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L220), [TC-019065](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L221), [TC-019066](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L222), [TC-019067](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L223), [TC-019068](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L224), [TC-019069](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L225), [TC-019070](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L226), [TC-019071](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L227), [TC-019072](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L228), [TC-019075](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L229), [TC-019076](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L230), [TC-019077](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L231), [TC-019078](#tc-019078), [TC-019079](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L233), [TC-019080](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L234), [TC-019082](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L235), [TC-019083](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L236), [TC-019084](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L237), [TC-019085](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L238), [TC-019087](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L239), [TC-019088](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L240), [TC-019089](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L241), [TC-019090](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L242), [TC-019091](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L243), [TC-019092](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L244), [TC-019093](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L245), [TC-019094](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L246), [TC-019095](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L247), [TC-019097](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L248), [TC-019098](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L249), [TC-019099](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L250) and 289 more - every one is in [Defects_in_the_run.csv](Defects_in_the_run.csv)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-018900](#tc-018900) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L65)) | `pending_sme` | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-018900.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018900.step1.purchase.json), [TD-TC-018900.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018900.step2.reversal.json) |
| [TC-018916](#tc-018916) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L80)) | `pending_sme` | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-018916.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018916.step1.purchase.json), [TD-TC-018916.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018916.step2.reversal.json) |
| [TC-018833](#tc-018833) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L2)) | `pending_sme` | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-018833.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018833.step1.purchase.json), [TD-TC-018833.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018833.step2.reversal.json) |
| [TC-018932](#tc-018932) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L95)) | `pending_sme` | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-018932.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018932.step1.purchase.json), [TD-TC-018932.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018932.step2.reversal.json) |
| [TC-019466](#tc-019466) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L541)) | `pending_sme` | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS EMV Contactless Chip Balance Inquiry Account Number one byte over its documented maximum length (24) → declined | Account Number one byte over its documented maximum length (24) | [TD-TC-019466.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-019466.json) |
| [TC-018845](#tc-018845) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L14)) | `pending_sme` | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture -> Purchase Reversal -> Totals Request | [TD-TC-018845.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018845.step1.purchase.json), [TD-TC-018845.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018845.step2.reversal.json), [TD-TC-018845.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018845.step3.totals.json) |
| [TC-018862](#tc-018862) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L30)) | `pending_sme` | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture -> Purchase Reversal -> Totals Request | [TD-TC-018862.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018862.step1.purchase.json), [TD-TC-018862.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018862.step2.reversal.json), [TD-TC-018862.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018862.step3.totals.json) |
| [TC-019078](#tc-019078) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L232)) | `pending_sme` | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm) | Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 Safeway Stored Value card (transaction not supported) -> declined | [TD-TC-019078.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-019078.json) |
| [TC-018832](#tc-018832) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L1)) | `pending_sme` | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved | Happy path: Purchase/Capture approved | [TD-TC-018832.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018832.json) |
| [TC-018931](#tc-018931) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L94)) | `pending_sme` | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Credential on File Purchase/Capture → approved | Happy path: Purchase/Capture approved | [TD-TC-018931.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018931.json) |
| [TC-018992](#tc-018992) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L153)) | `pending_sme` | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only, then Totals Request (totals include it) → approved | Running total / state: Authorization Only approved -> Totals Request | [TD-TC-018992.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018992.step1.auth-only.json), [TD-TC-018992.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018992.step2.totals.json) |
| [TC-019467](#tc-019467) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L542)) | `pending_sme` | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS EMV Contactless Chip Purchase/Capture Account Number exactly at its documented maximum length (24 bytes) is accepted → approved | Account Number exactly at its documented maximum length (24 bytes) is accepted | [TD-TC-019467.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-019467.json) |
| + 3 more: [TC-018977](#tc-018977), [TC-018991](#tc-018991), [TC-019246](#tc-019246) | | | | |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-018900 | - | [TD-TC-018900.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018900.step1.purchase.json#L9), [TD-TC-018900.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018900.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-018916 | - | [TD-TC-018916.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018916.step1.purchase.json#L9), [TD-TC-018916.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018916.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-018833 | - | [TD-TC-018833.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018833.step1.purchase.json#L9), [TD-TC-018833.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018833.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-018932 | - | [TD-TC-018932.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018932.step1.purchase.json#L9), [TD-TC-018932.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018932.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-019466 | - | [TD-TC-019466.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-019466.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-018845 | - | [TD-TC-018845.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018845.step1.purchase.json#L9), [TD-TC-018845.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018845.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-018862 | - | [TD-TC-018862.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018862.step1.purchase.json#L9), [TD-TC-018862.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018862.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-019078 | - | [TD-TC-019078.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-019078.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-018832 | - | [TD-TC-018832.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018832.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-018931 | - | [TD-TC-018931.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018931.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-018992 | - | [TD-TC-018992.step1.auth-only.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018992.step1.auth-only.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-019467 | - | [TD-TC-019467.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-019467.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-018977 | - | [TD-TC-018977.step1.auth-only.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018977.step1.auth-only.json#L9), [TD-TC-018977.step2.completion.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018977.step2.completion.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-018991 | - | [TD-TC-018991.step1.auth-only.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018991.step1.auth-only.json#L9), [TD-TC-018991.step2.completion.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018991.step2.completion.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-019246 | - | [TD-TC-019246.step1.return.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-019246.step1.return.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |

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

**Test data excerpt - [TC-018900](#tc-018900), step 1, `TD-TC-018900.step1.purchase.json` (selected fields, actual then expected):**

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

[TC-018832](#tc-018832), [TC-018837](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L6), [TC-018838](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L7), [TC-018839](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L8), [TC-018842](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L11), [TC-018843](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L12), [TC-018844](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L13), [TC-018845](#tc-018845), [TC-018846](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L15), [TC-018847](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L16), [TC-018849](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L17), [TC-018854](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L22), [TC-018855](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L23), [TC-018856](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L24), [TC-018859](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L27), [TC-018860](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L28), [TC-018861](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L29), [TC-018862](#tc-018862), [TC-018863](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L31), [TC-018864](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L32), [TC-018866](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L33), [TC-018867](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L34), [TC-018872](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L39), [TC-018873](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L40), [TC-018874](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L41), [TC-018877](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L44), [TC-018878](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L45), [TC-018879](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L46), [TC-018880](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L47), [TC-018881](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L48), [TC-018883](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L49), [TC-018888](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L54), [TC-018889](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L55), [TC-018890](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L56), [TC-018893](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L59), [TC-018894](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L60), [TC-018895](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L61), [TC-018896](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L62), [TC-018897](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L63), [TC-018899](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L64), [TC-018904](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L69), [TC-018905](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L70), [TC-018906](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L71), [TC-018909](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L74), [TC-018910](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L75), [TC-018911](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L76), [TC-018912](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L77), [TC-018913](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L78), [TC-018915](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L79), [TC-018920](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L84), [TC-018921](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L85), [TC-018922](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L86), [TC-018925](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L89), [TC-018926](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L90), [TC-018927](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L91), [TC-018928](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L92), [TC-018929](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L93), [TC-018931](#tc-018931), [TC-018936](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L99), [TC-018937](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L100), [TC-018938](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L101), [TC-018941](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L104), [TC-018942](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L105), [TC-018943](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L106), [TC-018944](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L107), [TC-018945](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L108), [TC-018947](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L109), [TC-018952](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L114), [TC-018953](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L115), [TC-018954](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L116), [TC-018957](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L119), [TC-018958](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L120), [TC-018959](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L121), [TC-018960](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L122), [TC-018961](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L123), [TC-018963](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L124), [TC-018964](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L125), [TC-018965](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L126), [TC-018966](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L127), [TC-018967](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L128), [TC-018968](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L129), [TC-018969](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L130), [TC-018970](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L131), [TC-018971](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L132), [TC-018972](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L133), [TC-018973](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L134), [TC-018974](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L135), [TC-018979](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L140), [TC-018980](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L141), [TC-018981](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L142), [TC-018982](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L143), [TC-018983](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L144), [TC-018984](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L145), [TC-018985](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L146), [TC-018986](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L147), [TC-018987](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L148), [TC-018988](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L149), [TC-018990](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L151), [TC-018991](#tc-018991), [TC-018992](#tc-018992), [TC-018993](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L154), [TC-018994](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L155), [TC-018995](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L156), [TC-018996](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L157), [TC-018998](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L159), [TC-018999](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L160), [TC-019001](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L161), [TC-019002](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L162), [TC-019003](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L163), [TC-019004](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L164), [TC-019005](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L165), [TC-019006](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L166), [TC-019007](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L167), [TC-019008](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L168), [TC-019009](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L169), [TC-019010](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L170), [TC-019011](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L171), [TC-019012](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L172), [TC-019013](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L173), [TC-019018](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L178), [TC-019019](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L179), [TC-019020](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L180), [TC-019021](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L181), [TC-019022](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L182), [TC-019023](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L183), [TC-019024](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L184), [TC-019025](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L185), [TC-019026](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L186), [TC-019027](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L187), [TC-019028](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L188), [TC-019030](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L190), [TC-019031](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L191), [TC-019032](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L192), [TC-019033](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L193), [TC-019034](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L194), [TC-019036](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L196), [TC-019037](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L197), [TC-019039](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L198), [TC-019040](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L199), [TC-019041](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L200), [TC-019042](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L201), [TC-019044](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L202), [TC-019045](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L203), [TC-019046](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L204), [TC-019047](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L205), [TC-019049](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L206), [TC-019050](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L207), [TC-019051](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L208), [TC-019052](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L209), [TC-019057](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L214), [TC-019059](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L215), [TC-019060](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L216), [TC-019061](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L217), [TC-019062](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L218), [TC-019063](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L219), [TC-019064](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L220), [TC-019066](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L222), [TC-019067](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L223), [TC-019068](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L224), [TC-019069](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L225), [TC-019071](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L227), [TC-019072](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L228), [TC-019075](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L229), [TC-019076](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L230), [TC-019079](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L233), [TC-019080](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L234), [TC-019082](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L235), [TC-019083](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L236), [TC-019084](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L237), [TC-019085](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L238), [TC-019087](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L239), [TC-019088](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L240), [TC-019089](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L241), [TC-019090](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L242), [TC-019095](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L247), [TC-019097](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L248), [TC-019098](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L249), [TC-019099](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L250), [TC-019100](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L251), [TC-019101](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L252), [TC-019102](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L253), [TC-019104](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L255), [TC-019105](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L256), [TC-019106](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L257), [TC-019107](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L258), [TC-019109](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L260), [TC-019110](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L261), [TC-019113](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L262), [TC-019115](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L263), [TC-019116](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L264), [TC-019117](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L265), [TC-019118](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L266), [TC-019120](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L267), [TC-019121](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L268), [TC-019122](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L269), [TC-019123](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L270), [TC-019128](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L275), [TC-019130](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L276), [TC-019131](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L277), [TC-019132](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L278), [TC-019133](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L279), [TC-019134](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L280), [TC-019135](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L281), [TC-019137](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L283), [TC-019138](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L284), [TC-019139](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L285), [TC-019140](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L286), [TC-019142](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L288), [TC-019143](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L289), [TC-019146](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L290), [TC-019148](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L291), [TC-019149](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L292), [TC-019150](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L293), [TC-019151](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L294), [TC-019153](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L295), [TC-019154](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L296), [TC-019155](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L297), [TC-019156](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L298), [TC-019161](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L303), [TC-019163](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L304), [TC-019164](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L305), [TC-019165](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L306), [TC-019166](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L307), [TC-019167](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L308), [TC-019168](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L309), [TC-019170](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L311), [TC-019171](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L312), [TC-019172](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L313), [TC-019173](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L314), [TC-019175](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L316), [TC-019176](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L317), [TC-019179](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L318), [TC-019181](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L319), [TC-019182](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L320), [TC-019183](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L321), [TC-019184](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L322), [TC-019186](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L323), [TC-019187](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L324), [TC-019188](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L325), [TC-019189](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L326), [TC-019194](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L331), [TC-019195](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L332), [TC-019196](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L333), [TC-019197](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L334), [TC-019198](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L335), [TC-019199](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L336), [TC-019200](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L337), [TC-019202](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L339), [TC-019203](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L340), [TC-019204](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L341) and 166 more - every one is in [Defects_in_the_run.csv](Defects_in_the_run.csv)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-018845](#tc-018845) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L14)) | `pending_sme` | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture -> Purchase Reversal -> Totals Request | [TD-TC-018845.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018845.step1.purchase.json), [TD-TC-018845.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018845.step2.reversal.json), [TD-TC-018845.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018845.step3.totals.json) |
| [TC-018862](#tc-018862) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L30)) | `pending_sme` | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture -> Purchase Reversal -> Totals Request | [TD-TC-018862.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018862.step1.purchase.json), [TD-TC-018862.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018862.step2.reversal.json), [TD-TC-018862.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018862.step3.totals.json) |
| [TC-018832](#tc-018832) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L1)) | `pending_sme` | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved | Happy path: Purchase/Capture approved | [TD-TC-018832.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018832.json) |
| [TC-018931](#tc-018931) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L94)) | `pending_sme` | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Credential on File Purchase/Capture → approved | Happy path: Purchase/Capture approved | [TD-TC-018931.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018931.json) |
| [TC-018992](#tc-018992) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L153)) | `pending_sme` | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only, then Totals Request (totals include it) → approved | Running total / state: Authorization Only approved -> Totals Request | [TD-TC-018992.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018992.step1.auth-only.json), [TD-TC-018992.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018992.step2.totals.json) |
| [TC-019467](#tc-019467) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L542)) | `pending_sme` | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS EMV Contactless Chip Purchase/Capture Account Number exactly at its documented maximum length (24 bytes) is accepted → approved | Account Number exactly at its documented maximum length (24 bytes) is accepted | [TD-TC-019467.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-019467.json) |
| [TC-018991](#tc-018991) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L152)) | `pending_sme` | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-018991.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018991.step1.auth-only.json), [TD-TC-018991.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018991.step2.completion.json), [TD-TC-018991.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018991.step3.totals.json) |
| [TC-019246](#tc-019246) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L375)) | `pending_sme` | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return approved -> Totals Request | [TD-TC-019246.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-019246.step1.return.json), [TD-TC-019246.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-019246.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-018845 | 1 | [TD-TC-018845.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018845.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | `0078` | Prompt Code is not valid |
| TC-018845 | 2 | [TD-TC-018845.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018845.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | `8078` | Prompt Code is not valid |
| TC-018862 | 1 | [TD-TC-018862.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018862.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | `0078` | Prompt Code is not valid |
| TC-018862 | 2 | [TD-TC-018862.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018862.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | `8078` | Prompt Code is not valid |
| TC-018832 | 1 | [TD-TC-018832.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018832.json#L10) → `Standard Message Data Segment → PromptCode` | `0078` | Prompt Code is not valid |
| TC-018931 | 1 | [TD-TC-018931.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018931.json#L10) → `Standard Message Data Segment → PromptCode` | `0078` | Prompt Code is not valid |
| TC-018931 | 1 | [TD-TC-018931.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018931.json#L27) → `Variable Information Data Segment` | `tables sent: 005, 031, 030, 032, 049` | The Credential on File indicators are missing |
| TC-018992 | 1 | [TD-TC-018992.step1.auth-only.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018992.step1.auth-only.json#L10) → `Standard Message Data Segment → PromptCode` | `3078` | Prompt Code is not valid |
| TC-018992 | 2 | [TD-TC-018992.step2.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018992.step2.totals.json#L20) → `Totals Data Segment → CardLabel` | `AO  ` | Card Label (Totals) is not valid |
| TC-019467 | 1 | [TD-TC-019467.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-019467.json#L10) → `Standard Message Data Segment → PromptCode` | `0078` | Prompt Code is not valid |
| TC-018991 | 1 | [TD-TC-018991.step1.auth-only.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018991.step1.auth-only.json#L10) → `Standard Message Data Segment → PromptCode` | `3078` | Prompt Code is not valid |
| TC-018991 | 2 | [TD-TC-018991.step2.completion.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018991.step2.completion.json#L10) → `Standard Message Data Segment → PromptCode` | `0078` | Prompt Code is not valid |
| TC-019246 | 1 | [TD-TC-019246.step1.return.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-019246.step1.return.json#L10) → `Standard Message Data Segment → PromptCode` | `7078` | Prompt Code is not valid |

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

**Test data excerpt - [TC-018845](#tc-018845), step 1, `TD-TC-018845.step1.purchase.json` (selected fields, actual then expected):**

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

[TC-019467](#tc-019467)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-019467](#tc-019467) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L542)) | `pending_sme` | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS EMV Contactless Chip Purchase/Capture Account Number exactly at its documented maximum length (24 bytes) is accepted → approved | Account Number exactly at its documented maximum length (24 bytes) is accepted | [TD-TC-019467.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-019467.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-019467 | 1 | [TD-TC-019467.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-019467.json#L14) → `Standard Message Data Segment → AccountNumber` | `5562784312368143` | Account Number is not at its documented maximum length |

### Expected behavior

- A valid Account Number of exactly 24 characters, or drop the test if no such value can be approved.

### Why this is a defect

- Note: test_data_meta/TD-TC-019467.meta.json declares AccountNumber as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). The test is meant to send Account Number at exactly 24 characters, but '5562784312368143' has 16, so the boundary is not tested.

### Acceptance criteria

- Send a valid value of exactly the documented maximum length; if no such value can be approved (a MasterCard card number is 16 digits, not 24), drop the positive boundary test.

**Specification reference (ATL105, word for word):**

- Element 2 Account Number (Chapter 13), PDF p.364 (printed 13-24): "a variable length (up to 24 alphanumeric bytes) Account Number" ([ATL105 text line 21375](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L21375))

**Test data excerpt - [TC-019467](#tc-019467), step 1, `TD-TC-019467.json` (selected fields, actual then expected):**

```jsonc
// actual - line 14
"AccountNumber": "5562784312368143",
// expected
"AccountNumber": "5562784312368143",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.; D-15: A valid Account Number of exactly 24 characters, or drop the test if no such value can be approved.
```

<a id="d8"></a>

## Defect 8: 'Different terminal' negative tests use a terminal BUYPASS does not know

**Priority:** Medium · **Kind:** To confirm with BUYPASS / SME · **Test cases:** 1 shown (35 in the run) · **Defect id:** C-07 (also in 27-11 (49 test cases))

<details><summary>All 35 test cases of the run with this defect (click to expand)</summary>

[TC-018834](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L3), [TC-018836](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L5), [TC-018851](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L19), [TC-018853](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L21), [TC-018869](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L36), [TC-018871](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L38), [TC-018885](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L51), [TC-018887](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L53), [TC-018901](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L66), [TC-018903](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L68), [TC-018917](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L81), [TC-018919](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L83), [TC-018933](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L96), [TC-018935](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L98), [TC-018949](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L111), [TC-018951](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L113), [TC-018976](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L137), [TC-018978](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L139), [TC-019015](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L175), [TC-019017](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L177), [TC-019054](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L211), [TC-019056](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L213), [TC-019092](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L244), [TC-019094](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L246), [TC-019125](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L272), [TC-019127](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L274), [TC-019158](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L300), [TC-019160](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L302), [TC-019191](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L328), [TC-019193](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L330), [TC-019224](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L356), [TC-019226](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L358), [TC-019457](#tc-019457), [TC-019458](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L534), [TC-019464](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L539)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-019457](#tc-019457) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L533)) | `pending_sme` | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Credential on File Recharge Card Required field Terminal Identifier omitted → declined | Required field Terminal Identifier omitted | [TD-TC-019457.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-019457.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-019457 | 1 | [TD-TC-019457.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-019457.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `None` | The 'different terminal' is a generated value not set up at BUYPASS |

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

**Test data excerpt - [TC-019457](#tc-019457), step 1, `TD-TC-019457.json` (selected fields, actual then expected):**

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

[TC-018832](#tc-018832), [TC-018833](#tc-018833), [TC-018834](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L3), [TC-018835](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L4), [TC-018836](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L5), [TC-018837](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L6), [TC-018838](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L7), [TC-018839](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L8), [TC-018840](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L9), [TC-018841](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L10), [TC-018842](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L11), [TC-018843](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L12), [TC-018844](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L13), [TC-018845](#tc-018845), [TC-018846](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L15), [TC-018847](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L16), [TC-018849](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L17), [TC-018850](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L18), [TC-018851](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L19), [TC-018852](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L20), [TC-018853](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L21), [TC-018854](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L22), [TC-018855](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L23), [TC-018856](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L24), [TC-018857](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L25), [TC-018858](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L26), [TC-018859](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L27), [TC-018860](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L28), [TC-018861](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L29), [TC-018862](#tc-018862), [TC-018863](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L31), [TC-018864](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L32), [TC-018963](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L124), [TC-018964](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L125), [TC-018965](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L126), [TC-018966](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L127), [TC-018967](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L128), [TC-018968](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L129), [TC-018969](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L130), [TC-018970](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L131), [TC-018971](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L132), [TC-018972](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L133), [TC-018973](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L134), [TC-018974](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L135), [TC-018975](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L136), [TC-018976](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L137), [TC-018977](#tc-018977), [TC-018978](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L139), [TC-018979](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L140), [TC-018980](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L141), [TC-018981](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L142), [TC-018982](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L143), [TC-018983](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L144), [TC-018984](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L145), [TC-018985](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L146), [TC-018986](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L147), [TC-018987](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L148), [TC-018988](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L149), [TC-018989](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L150), [TC-018990](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L151), [TC-018991](#tc-018991), [TC-018992](#tc-018992), [TC-018993](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L154), [TC-018994](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L155), [TC-018995](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L156), [TC-018996](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L157), [TC-018997](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L158), [TC-018998](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L159), [TC-018999](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L160), [TC-019001](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L161), [TC-019002](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L162), [TC-019003](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L163), [TC-019004](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L164), [TC-019005](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L165), [TC-019006](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L166), [TC-019007](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L167), [TC-019008](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L168), [TC-019009](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L169), [TC-019010](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L170), [TC-019011](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L171), [TC-019012](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L172), [TC-019013](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L173), [TC-019014](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L174), [TC-019015](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L175), [TC-019016](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L176), [TC-019017](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L177), [TC-019018](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L178), [TC-019019](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L179), [TC-019020](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L180), [TC-019021](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L181), [TC-019022](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L182), [TC-019023](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L183), [TC-019024](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L184), [TC-019025](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L185), [TC-019026](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L186), [TC-019027](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L187), [TC-019028](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L188), [TC-019029](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L189), [TC-019030](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L190), [TC-019031](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L191), [TC-019032](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L192), [TC-019033](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L193), [TC-019034](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L194), [TC-019035](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L195), [TC-019036](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L196), [TC-019037](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L197), [TC-019039](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L198), [TC-019245](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L374), [TC-019246](#tc-019246), [TC-019247](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L376), [TC-019249](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L377), [TC-019250](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L378), [TC-019251](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L379), [TC-019271](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L392), [TC-019272](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L393), [TC-019273](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L394), [TC-019275](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L395), [TC-019276](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L396), [TC-019277](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L397), [TC-019397](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L480), [TC-019398](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L481), [TC-019404](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L487), [TC-019405](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L488), [TC-019411](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L494), [TC-019412](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L495), [TC-019413](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L496), [TC-019414](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L497), [TC-019425](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L508), [TC-019426](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L509), [TC-019428](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L510), [TC-019429](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L511), [TC-019441](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L517), [TC-019442](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L518), [TC-019448](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L524), [TC-019449](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L525), [TC-019456](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L532), [TC-019458](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L534), [TC-019459](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L535), [TC-019460](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L536), [TC-019462](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L537), [TC-019463](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L538), [TC-019466](#tc-019466), [TC-019467](#tc-019467)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-018833](#tc-018833) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L2)) | `pending_sme` | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-018833.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018833.step1.purchase.json), [TD-TC-018833.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018833.step2.reversal.json) |
| [TC-019466](#tc-019466) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L541)) | `pending_sme` | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS EMV Contactless Chip Balance Inquiry Account Number one byte over its documented maximum length (24) → declined | Account Number one byte over its documented maximum length (24) | [TD-TC-019466.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-019466.json) |
| [TC-018845](#tc-018845) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L14)) | `pending_sme` | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture -> Purchase Reversal -> Totals Request | [TD-TC-018845.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018845.step1.purchase.json), [TD-TC-018845.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018845.step2.reversal.json), [TD-TC-018845.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018845.step3.totals.json) |
| [TC-018862](#tc-018862) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L30)) | `pending_sme` | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture -> Purchase Reversal -> Totals Request | [TD-TC-018862.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018862.step1.purchase.json), [TD-TC-018862.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018862.step2.reversal.json), [TD-TC-018862.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018862.step3.totals.json) |
| [TC-018832](#tc-018832) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L1)) | `pending_sme` | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved | Happy path: Purchase/Capture approved | [TD-TC-018832.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018832.json) |
| [TC-018992](#tc-018992) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L153)) | `pending_sme` | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only, then Totals Request (totals include it) → approved | Running total / state: Authorization Only approved -> Totals Request | [TD-TC-018992.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018992.step1.auth-only.json), [TD-TC-018992.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018992.step2.totals.json) |
| [TC-019467](#tc-019467) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L542)) | `pending_sme` | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS EMV Contactless Chip Purchase/Capture Account Number exactly at its documented maximum length (24 bytes) is accepted → approved | Account Number exactly at its documented maximum length (24 bytes) is accepted | [TD-TC-019467.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-019467.json) |
| [TC-018977](#tc-018977) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L138)) | `pending_sme` | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) | Single rule broken: Authorization Only -> Purchase/Capture with Sequence Number not matching the original -> declined | [TD-TC-018977.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018977.step1.auth-only.json), [TD-TC-018977.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018977.step2.completion.json) |
| [TC-018991](#tc-018991) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L152)) | `pending_sme` | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-018991.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018991.step1.auth-only.json), [TD-TC-018991.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018991.step2.completion.json), [TD-TC-018991.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018991.step3.totals.json) |
| [TC-019246](#tc-019246) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L375)) | `pending_sme` | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return approved -> Totals Request | [TD-TC-019246.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-019246.step1.return.json), [TD-TC-019246.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-019246.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-018833 | - | [TD-TC-018833.step1.purchase.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018833.step1.purchase.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-018833 | - | [TD-TC-018833.step1.purchase.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018833.step1.purchase.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=608BD2314353B7ED, 9F36=A7A5, 9F37=CEA418A0, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-019466 | - | [TD-TC-019466.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-019466.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-019466 | - | [TD-TC-019466.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-019466.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=A6B8F3A2E155F563, 9F36=5ADE, 9F37=EEAD6AC0, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-019466 | - | [TD-TC-019466.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-019466.json#L54) → `EMV Request Data Segment → EMVChipData` | `22 tags, CVM 9F34 = 5E0302` | Contactless chip data reuses the contact tag set |
| TC-018845 | - | [TD-TC-018845.step1.purchase.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018845.step1.purchase.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-018845 | - | [TD-TC-018845.step1.purchase.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018845.step1.purchase.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=08D0232B4177CEB0, 9F36=6AAD, 9F37=1610DD61, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-018862 | - | [TD-TC-018862.step1.purchase.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018862.step1.purchase.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-018862 | - | [TD-TC-018862.step1.purchase.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018862.step1.purchase.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=538C089C4342CAA8, 9F36=87C9, 9F37=A45BFDD6, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-018862 | - | [TD-TC-018862.step1.purchase.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018862.step1.purchase.json#L54) → `EMV Request Data Segment → EMVChipData` | `22 tags, CVM 9F34 = 5E0302` | Contactless chip data reuses the contact tag set |
| TC-018832 | - | [TD-TC-018832.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018832.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-018832 | - | [TD-TC-018832.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018832.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=EA3DFDF0485A28CE, 9F36=4942, 9F37=35335920, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-018992 | - | [TD-TC-018992.step1.auth-only.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018992.step1.auth-only.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-018992 | - | [TD-TC-018992.step1.auth-only.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018992.step1.auth-only.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=6DA56480D09138ED, 9F36=7246, 9F37=6AEAE37B, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-019467 | - | [TD-TC-019467.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-019467.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-019467 | - | [TD-TC-019467.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-019467.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=2313174135824EEB, 9F36=2875, 9F37=CA746176, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-019467 | - | [TD-TC-019467.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-019467.json#L54) → `EMV Request Data Segment → EMVChipData` | `22 tags, CVM 9F34 = 5E0302` | Contactless chip data reuses the contact tag set |
| TC-018977 | - | [TD-TC-018977.step1.auth-only.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018977.step1.auth-only.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-018977 | - | [TD-TC-018977.step1.auth-only.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018977.step1.auth-only.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=8F1793FE1818C689, 9F36=E646, 9F37=CD5B53B1, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-018991 | - | [TD-TC-018991.step1.auth-only.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018991.step1.auth-only.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-018991 | - | [TD-TC-018991.step1.auth-only.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018991.step1.auth-only.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=80BAD63CEF5B8139, 9F36=F1FD, 9F37=575431BD, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-019246 | - | [TD-TC-019246.step1.return.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-019246.step1.return.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-019246 | - | [TD-TC-019246.step1.return.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-019246.step1.return.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=79B9C0922813B4B8, 9F36=D625, 9F37=11D589ED, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |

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

[TC-018832](#tc-018832), [TC-018833](#tc-018833), [TC-018834](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L3), [TC-018835](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L4), [TC-018836](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L5), [TC-018837](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L6), [TC-018838](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L7), [TC-018839](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L8), [TC-018840](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L9), [TC-018841](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L10), [TC-018842](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L11), [TC-018843](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L12), [TC-018844](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L13), [TC-018845](#tc-018845), [TC-018846](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L15), [TC-018847](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L16), [TC-018849](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L17), [TC-018850](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L18), [TC-018851](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L19), [TC-018852](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L20), [TC-018853](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L21), [TC-018854](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L22), [TC-018855](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L23), [TC-018856](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L24), [TC-018857](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L25), [TC-018858](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L26), [TC-018859](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L27), [TC-018860](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L28), [TC-018861](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L29), [TC-018862](#tc-018862), [TC-018863](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L31), [TC-018864](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L32), [TC-018866](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L33), [TC-018867](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L34), [TC-018868](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L35), [TC-018869](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L36), [TC-018870](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L37), [TC-018871](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L38), [TC-018872](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L39), [TC-018873](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L40), [TC-018874](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L41), [TC-018875](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L42), [TC-018876](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L43), [TC-018877](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L44), [TC-018878](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L45), [TC-018879](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L46), [TC-018880](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L47), [TC-018881](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L48), [TC-018883](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L49), [TC-018884](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L50), [TC-018885](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L51), [TC-018886](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L52), [TC-018887](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L53), [TC-018888](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L54), [TC-018889](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L55), [TC-018890](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L56), [TC-018891](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L57), [TC-018892](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L58), [TC-018893](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L59), [TC-018894](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L60), [TC-018895](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L61), [TC-018896](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L62), [TC-018897](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L63), [TC-018899](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L64), [TC-018900](#tc-018900), [TC-018901](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L66), [TC-018902](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L67), [TC-018903](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L68), [TC-018904](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L69), [TC-018905](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L70), [TC-018906](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L71), [TC-018907](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L72), [TC-018908](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L73), [TC-018909](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L74), [TC-018910](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L75), [TC-018911](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L76), [TC-018912](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L77), [TC-018913](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L78), [TC-018915](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L79), [TC-018916](#tc-018916), [TC-018917](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L81), [TC-018918](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L82), [TC-018919](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L83), [TC-018920](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L84), [TC-018921](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L85), [TC-018922](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L86), [TC-018923](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L87), [TC-018924](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L88), [TC-018925](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L89), [TC-018926](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L90), [TC-018927](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L91), [TC-018928](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L92), [TC-018929](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L93), [TC-018931](#tc-018931), [TC-018932](#tc-018932), [TC-018933](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L96), [TC-018934](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L97), [TC-018935](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L98), [TC-018936](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L99), [TC-018937](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L100), [TC-018938](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L101), [TC-018939](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L102), [TC-018940](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L103), [TC-018941](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L104), [TC-018942](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L105), [TC-018943](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L106), [TC-018944](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L107), [TC-018945](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L108), [TC-018947](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L109), [TC-018948](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L110), [TC-018949](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L111), [TC-018950](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L112), [TC-018951](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L113), [TC-018952](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L114), [TC-018953](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L115), [TC-018954](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L116), [TC-018955](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L117), [TC-018956](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L118), [TC-018957](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L119), [TC-018958](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L120), [TC-018959](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L121), [TC-018960](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L122), [TC-018961](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L123), [TC-018963](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L124), [TC-018964](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L125), [TC-018965](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L126), [TC-018966](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L127), [TC-018967](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L128), [TC-018968](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L129), [TC-018969](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L130), [TC-018970](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L131), [TC-018971](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L132), [TC-018972](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L133), [TC-018973](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L134), [TC-018974](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L135), [TC-018975](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L136), [TC-018976](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L137), [TC-018977](#tc-018977), [TC-018978](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L139), [TC-018979](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L140), [TC-018980](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L141), [TC-018981](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L142), [TC-018982](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L143), [TC-018983](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L144), [TC-018984](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L145), [TC-018985](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L146), [TC-018986](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L147), [TC-018987](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L148), [TC-018988](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L149), [TC-018989](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L150), [TC-018990](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L151), [TC-018991](#tc-018991), [TC-018992](#tc-018992), [TC-018993](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L154), [TC-018994](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L155), [TC-018995](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L156), [TC-018996](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L157), [TC-018997](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L158), [TC-018998](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L159), [TC-018999](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L160), [TC-019001](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L161), [TC-019002](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L162), [TC-019003](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L163), [TC-019004](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L164), [TC-019005](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L165), [TC-019006](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L166), [TC-019007](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L167), [TC-019008](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L168), [TC-019009](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L169), [TC-019010](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L170), [TC-019011](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L171), [TC-019012](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L172), [TC-019013](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L173), [TC-019014](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L174), [TC-019015](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L175), [TC-019016](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L176), [TC-019017](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L177), [TC-019018](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L178), [TC-019019](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L179), [TC-019020](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L180), [TC-019021](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L181), [TC-019022](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L182), [TC-019023](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L183), [TC-019024](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L184), [TC-019025](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L185), [TC-019026](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L186), [TC-019027](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L187), [TC-019028](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L188), [TC-019029](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L189), [TC-019030](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L190), [TC-019031](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L191), [TC-019032](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L192), [TC-019033](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L193), [TC-019034](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L194), [TC-019035](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L195), [TC-019036](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L196), [TC-019037](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L197), [TC-019039](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L198), [TC-019040](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L199), [TC-019041](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L200), [TC-019042](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L201), [TC-019044](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L202), [TC-019045](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L203), [TC-019046](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L204), [TC-019047](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L205), [TC-019049](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L206), [TC-019050](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L207), [TC-019051](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L208), [TC-019052](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L209), [TC-019053](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L210), [TC-019054](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L211), [TC-019055](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L212), [TC-019056](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L213), [TC-019057](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L214), [TC-019059](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L215), [TC-019060](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L216), [TC-019061](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L217), [TC-019062](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L218), [TC-019063](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L219), [TC-019064](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L220), [TC-019065](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L221), [TC-019066](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L222), [TC-019067](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L223), [TC-019068](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L224), [TC-019069](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L225), [TC-019070](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L226), [TC-019071](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L227), [TC-019072](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L228), [TC-019075](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L229), [TC-019076](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L230), [TC-019077](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L231), [TC-019078](#tc-019078), [TC-019079](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L233), [TC-019080](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L234), [TC-019082](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L235), [TC-019083](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L236), [TC-019084](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L237), [TC-019085](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L238), [TC-019087](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L239), [TC-019088](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L240), [TC-019089](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L241), [TC-019090](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L242), [TC-019091](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L243), [TC-019092](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L244), [TC-019093](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L245), [TC-019094](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L246), [TC-019095](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L247), [TC-019097](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L248), [TC-019098](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L249), [TC-019099](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L250) and 290 more - every one is in [Defects_in_the_run.csv](Defects_in_the_run.csv)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-018900](#tc-018900) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L65)) | `pending_sme` | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-018900.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018900.step1.purchase.json), [TD-TC-018900.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018900.step2.reversal.json) |
| [TC-018916](#tc-018916) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L80)) | `pending_sme` | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-018916.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018916.step1.purchase.json), [TD-TC-018916.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018916.step2.reversal.json) |
| [TC-018833](#tc-018833) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L2)) | `pending_sme` | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-018833.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018833.step1.purchase.json), [TD-TC-018833.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018833.step2.reversal.json) |
| [TC-018932](#tc-018932) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L95)) | `pending_sme` | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-018932.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018932.step1.purchase.json), [TD-TC-018932.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018932.step2.reversal.json) |
| [TC-019457](#tc-019457) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L533)) | `pending_sme` | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Credential on File Recharge Card Required field Terminal Identifier omitted → declined | Required field Terminal Identifier omitted | [TD-TC-019457.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-019457.json) |
| [TC-018845](#tc-018845) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L14)) | `pending_sme` | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture -> Purchase Reversal -> Totals Request | [TD-TC-018845.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018845.step1.purchase.json), [TD-TC-018845.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018845.step2.reversal.json), [TD-TC-018845.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018845.step3.totals.json) |
| [TC-018862](#tc-018862) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L30)) | `pending_sme` | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture -> Purchase Reversal -> Totals Request | [TD-TC-018862.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018862.step1.purchase.json), [TD-TC-018862.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018862.step2.reversal.json), [TD-TC-018862.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018862.step3.totals.json) |
| [TC-019078](#tc-019078) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L232)) | `pending_sme` | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm) | Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 Safeway Stored Value card (transaction not supported) -> declined | [TD-TC-019078.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-019078.json) |
| [TC-018832](#tc-018832) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L1)) | `pending_sme` | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved | Happy path: Purchase/Capture approved | [TD-TC-018832.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018832.json) |
| [TC-018931](#tc-018931) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L94)) | `pending_sme` | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Credential on File Purchase/Capture → approved | Happy path: Purchase/Capture approved | [TD-TC-018931.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018931.json) |
| [TC-018992](#tc-018992) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L153)) | `pending_sme` | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only, then Totals Request (totals include it) → approved | Running total / state: Authorization Only approved -> Totals Request | [TD-TC-018992.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018992.step1.auth-only.json), [TD-TC-018992.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018992.step2.totals.json) |
| [TC-019467](#tc-019467) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L542)) | `pending_sme` | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS EMV Contactless Chip Purchase/Capture Account Number exactly at its documented maximum length (24 bytes) is accepted → approved | Account Number exactly at its documented maximum length (24 bytes) is accepted | [TD-TC-019467.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-019467.json) |
| + 3 more: [TC-018977](#tc-018977), [TC-018991](#tc-018991), [TC-019246](#tc-019246) | | | | |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-018900 | 1 | [TD-TC-018900.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018900.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | `5560917117356465` | Declared stand-in (awaiting_client_value): Account Number |
| TC-018900 | 1 | [TD-TC-018900.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018900.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `1031` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-018900 | 2 | [TD-TC-018900.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018900.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | `5560917117356465` | Declared stand-in (awaiting_client_value): Account Number |
| TC-018900 | 2 | [TD-TC-018900.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018900.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `1031` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-018916 | 1 | [TD-TC-018916.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018916.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | `5564527604173897` | Declared stand-in (awaiting_client_value): Account Number |
| TC-018916 | 1 | [TD-TC-018916.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018916.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `0129` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-018916 | 2 | [TD-TC-018916.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018916.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | `5564527604173897` | Declared stand-in (awaiting_client_value): Account Number |
| TC-018916 | 2 | [TD-TC-018916.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018916.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `0129` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-018833 | 1 | [TD-TC-018833.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018833.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | `5560892272868853` | Declared stand-in (awaiting_client_value): Account Number |
| TC-018833 | 1 | [TD-TC-018833.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018833.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `32062017415242876710` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-018833 | 2 | [TD-TC-018833.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018833.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | `5560892272868853` | Declared stand-in (awaiting_client_value): Account Number |
| TC-018833 | 2 | [TD-TC-018833.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018833.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `3206` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-018932 | 1 | [TD-TC-018932.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018932.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | `5564859153677295` | Declared stand-in (awaiting_client_value): Account Number |
| TC-018932 | 1 | [TD-TC-018932.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018932.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `0427` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-018932 | 2 | [TD-TC-018932.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018932.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | `5564859153677295` | Declared stand-in (awaiting_client_value): Account Number |
| TC-018932 | 2 | [TD-TC-018932.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018932.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `0427` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-019457 | 1 | [TD-TC-019457.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-019457.json#L14) → `Standard Message Data Segment → AccountNumber` | `5560925209376812` | Declared stand-in (awaiting_client_value): Account Number |
| TC-019457 | 1 | [TD-TC-019457.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-019457.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `1028` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-018845 | 1 | [TD-TC-018845.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018845.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | `5567103438558625` | Declared stand-in (awaiting_client_value): Account Number |
| TC-018845 | 1 | [TD-TC-018845.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018845.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `31102013282280366110` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-018845 | 2 | [TD-TC-018845.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018845.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | `5567103438558625` | Declared stand-in (awaiting_client_value): Account Number |
| TC-018845 | 2 | [TD-TC-018845.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018845.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `3110` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-018862 | 1 | [TD-TC-018862.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018862.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | `5560948167084731` | Declared stand-in (awaiting_client_value): Account Number |
| TC-018862 | 1 | [TD-TC-018862.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018862.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `28112013062556378210` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| + 9 more with the same kind of finding: [TC-018862](#tc-018862), [TC-019078](#tc-019078), [TC-018832](#tc-018832), [TC-018931](#tc-018931), [TC-018992](#tc-018992), [TC-019467](#tc-019467), [TC-018977](#tc-018977), [TC-018991](#tc-018991), [TC-019246](#tc-019246) | | | | |

### Expected behavior

- Client to supply the value; recalculate the segment length when it is filled in.

### Why it matters

- Declared stand-in: test_data_meta/TD-TC-018900.step1.purchase.meta.json lists AccountNumber = '5560917117356465' as awaiting_client_value. The validator reported D-09 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5560917117356465'.
- Declared stand-in: test_data_meta/TD-TC-018900.step1.purchase.meta.json lists CardDiscretionaryBlockData = '1031' as awaiting_client_value (replaced by data read from the card (p.371) of the client's test card, together with its Account Number). The validator reported D-09 X_TD_DIFFERS_FROM_TC: Card Discretionary Block Data is sent although the test case omits it - The test case leaves Card Discretionary Block Data out (method awaiting_client_value), but the file sends '1031'.
- Declared stand-in: test_data_meta/TD-TC-018900.step2.reversal.meta.json lists AccountNumber = '5560917117356465' as awaiting_client_value. The validator reported D-09 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5560917117356465'.
- Declared stand-in: test_data_meta/TD-TC-018900.step2.reversal.meta.json lists CardDiscretionaryBlockData = '1031' as awaiting_client_value (replaced by expiration date YYMM (follow-on, p.105) of the client's test card, together with its Account Number). The validator reported D-09 X_TD_DIFFERS_FROM_TC: Card Discretionary Block Data is sent although the test case omits it - The test case leaves Card Discretionary Block Data out (method awaiting_client_value), but the file sends '1031'.
- Declared stand-in: test_data_meta/TD-TC-019457.meta.json lists AccountNumber = '5560925209376812' as awaiting_client_value. The validator reported D-09 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5560925209376812'.
- Declared stand-in: test_data_meta/TD-TC-019457.meta.json lists CardDiscretionaryBlockData = '1028' as awaiting_client_value (replaced by data read from the card (p.371) of the client's test card, together with its Account Number). The validator reported D-09 X_TD_DIFFERS_FROM_TC: Card Discretionary Block Data is sent although the test case omits it - The test case leaves Card Discretionary Block Data out (method awaiting_client_value), but the file sends '1028'.
- Declared stand-in: test_data_meta/TD-TC-019078.meta.json lists CardDiscretionaryBlockData = '2811' as awaiting_client_value (replaced by expiration date YYMM (follow-on, p.105) of the client's test card, together with its Account Number). The validator reported D-09 X_TD_DIFFERS_FROM_TC: Card Discretionary Block Data is sent although the test case omits it - The test case leaves Card Discretionary Block Data out (method awaiting_client_value), but the file sends '2811'.
- Declared stand-in: test_data_meta/TD-TC-018992.step1.auth-only.meta.json lists AccountNumber = '5532382612088623' as awaiting_client_value. The validator reported D-06 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5532382612088623'.
- Declared stand-in: test_data_meta/TD-TC-018992.step1.auth-only.meta.json lists CardDiscretionaryBlockData = '29122018256053745610' as awaiting_client_value (replaced by data read from the card (p.371) of the client's test card, together with its Account Number). The validator reported D-06 X_TD_DIFFERS_FROM_TC: Card Discretionary Block Data is sent although the test case omits it - The test case leaves Card Discretionary Block Data out (method awaiting_client_value), but the file sends '29122018256053745610'.
- Declared stand-in: test_data_meta/TD-TC-018977.step2.completion.meta.json lists AccountNumber = '5532980012828504' as awaiting_client_value. The validator reported D-09 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5532980012828504'.
- Declared stand-in: test_data_meta/TD-TC-018977.step2.completion.meta.json lists CardDiscretionaryBlockData = '3109' as awaiting_client_value (replaced by expiration date YYMM (follow-on, p.105) of the client's test card, together with its Account Number). The validator reported D-09 X_TD_DIFFERS_FROM_TC: Card Discretionary Block Data is sent although the test case omits it - The test case leaves Card Discretionary Block Data out (method awaiting_client_value), but the file sends '3109'.
- Declared stand-in: test_data_meta/TD-TC-019246.step1.return.meta.json lists AccountNumber = '5567548092154352' as awaiting_client_value. The validator reported D-06 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5567548092154352'.
- Declared stand-in: test_data_meta/TD-TC-019246.step1.return.meta.json lists CardDiscretionaryBlockData = '28092019777368921910' as awaiting_client_value (replaced by data read from the card (p.371) of the client's test card, together with its Account Number). The validator reported D-06 X_TD_DIFFERS_FROM_TC: Card Discretionary Block Data is sent although the test case omits it - The test case leaves Card Discretionary Block Data out (method awaiting_client_value), but the file sends '28092019777368921910'.

### Acceptance criteria

- Client to supply the value; recalculate the segment length when it is filled in.

**Test data excerpt - [TC-018900](#tc-018900), step 1, `TD-TC-018900.step1.purchase.json` (selected fields, actual then expected):**

```jsonc
// actual - line 14
"AccountNumber": "5560917117356465",
// expected
"AccountNumber": "5560917117356465",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
// actual - line 15
"CardDiscretionaryBlockData": "1031",
// expected
"CardDiscretionaryBlockData": "1031",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
```

<a id="d11"></a>

## Defect 11: Expiry format for stored credentials (entry mode 10) not stated

**Priority:** Medium · **Kind:** To confirm with BUYPASS / SME · **Test cases:** 3 shown (58 in the run) · **Defect id:** S-01 (also in 27-11 (95 test cases))

<details><summary>All 58 test cases of the run with this defect (click to expand)</summary>

[TC-018931](#tc-018931), [TC-018932](#tc-018932), [TC-018933](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L96), [TC-018934](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L97), [TC-018935](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L98), [TC-018936](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L99), [TC-018937](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L100), [TC-018938](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L101), [TC-018939](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L102), [TC-018940](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L103), [TC-018941](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L104), [TC-018942](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L105), [TC-018943](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L106), [TC-018944](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L107), [TC-018945](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L108), [TC-019179](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L318), [TC-019181](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L319), [TC-019182](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L320), [TC-019183](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L321), [TC-019184](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L322), [TC-019186](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L323), [TC-019187](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L324), [TC-019188](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L325), [TC-019189](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L326), [TC-019190](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L327), [TC-019191](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L328), [TC-019192](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L329), [TC-019193](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L330), [TC-019194](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L331), [TC-019195](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L332), [TC-019196](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L333), [TC-019197](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L334), [TC-019198](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L335), [TC-019199](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L336), [TC-019200](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L337), [TC-019201](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L338), [TC-019202](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L339), [TC-019203](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L340), [TC-019204](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L341), [TC-019205](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L342), [TC-019206](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L343), [TC-019207](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L344), [TC-019211](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L345), [TC-019265](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L388), [TC-019266](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L389), [TC-019291](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L406), [TC-019292](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L407), [TC-019311](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L420), [TC-019312](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L421), [TC-019331](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L434), [TC-019332](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L435), [TC-019351](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L448), [TC-019352](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L449), [TC-019371](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L462), [TC-019372](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L463), [TC-019391](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L476), [TC-019392](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L477), [TC-019457](#tc-019457)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-018932](#tc-018932) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L95)) | `pending_sme` | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-018932.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018932.step1.purchase.json), [TD-TC-018932.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018932.step2.reversal.json) |
| [TC-019457](#tc-019457) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L533)) | `pending_sme` | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Credential on File Recharge Card Required field Terminal Identifier omitted → declined | Required field Terminal Identifier omitted | [TD-TC-019457.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-019457.json) |
| [TC-018931](#tc-018931) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L94)) | `pending_sme` | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Credential on File Purchase/Capture → approved | Happy path: Purchase/Capture approved | [TD-TC-018931.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018931.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-018932 | - | Card Discretionary Block Data (entry mode 10 steps) | `0427` | Expiry format for stored credentials is not stated |
| TC-019457 | - | Card Discretionary Block Data (entry mode 10 steps) | `1028` | Expiry format for stored credentials is not stated |
| TC-018931 | - | Card Discretionary Block Data (entry mode 10 steps) | `1027` | Expiry format for stored credentials is not stated |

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

[TC-018838](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L7), [TC-018839](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L8), [TC-018840](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L9), [TC-018842](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L11), [TC-018843](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L12), [TC-018844](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L13), [TC-018845](#tc-018845), [TC-018855](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L23), [TC-018856](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L24), [TC-018857](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L25), [TC-018859](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L27), [TC-018860](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L28), [TC-018861](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L29), [TC-018862](#tc-018862), [TC-018866](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L33), [TC-018873](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L40), [TC-018874](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L41), [TC-018875](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L42), [TC-018877](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L44), [TC-018878](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L45), [TC-018879](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L46), [TC-018880](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L47), [TC-018889](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L55), [TC-018890](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L56), [TC-018891](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L57), [TC-018893](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L59), [TC-018894](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L60), [TC-018895](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L61), [TC-018896](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L62), [TC-018905](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L70), [TC-018906](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L71), [TC-018907](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L72), [TC-018909](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L74), [TC-018910](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L75), [TC-018911](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L76), [TC-018912](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L77), [TC-018921](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L85), [TC-018922](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L86), [TC-018923](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L87), [TC-018925](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L89), [TC-018926](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L90), [TC-018927](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L91), [TC-018928](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L92), [TC-018937](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L100), [TC-018938](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L101), [TC-018939](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L102), [TC-018941](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L104), [TC-018942](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L105), [TC-018943](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L106), [TC-018944](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L107), [TC-018953](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L115), [TC-018954](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L116), [TC-018955](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L117), [TC-018957](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L119), [TC-018958](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L120), [TC-018959](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L121), [TC-018960](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L122), [TC-018981](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L142), [TC-018983](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L144), [TC-018984](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L145), [TC-018989](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L150), [TC-018990](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L151), [TC-019021](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L181), [TC-019023](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L183), [TC-019024](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L184), [TC-019029](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L189), [TC-019030](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L190), [TC-019040](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L199), [TC-019059](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L215), [TC-019061](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L217), [TC-019062](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L218), [TC-019065](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L221), [TC-019066](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L222), [TC-019079](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L233), [TC-019097](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L248), [TC-019099](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L250), [TC-019100](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L251), [TC-019103](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L254), [TC-019104](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L255), [TC-019130](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L276), [TC-019132](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L278), [TC-019133](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L279), [TC-019136](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L282), [TC-019137](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L283), [TC-019163](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L304), [TC-019165](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L306), [TC-019166](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L307), [TC-019169](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L310), [TC-019170](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L311), [TC-019195](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L332), [TC-019197](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L334), [TC-019198](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L335), [TC-019201](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L338), [TC-019202](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L339), [TC-019229](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L360), [TC-019231](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L362), [TC-019232](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L363), [TC-019235](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L366), [TC-019236](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L367), [TC-019245](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L374), [TC-019246](#tc-019246), [TC-019247](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L376), [TC-019249](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L377), [TC-019250](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L378), [TC-019251](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L379), [TC-019253](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L380), [TC-019254](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L381), [TC-019256](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L382), [TC-019257](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L383), [TC-019259](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L384), [TC-019260](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L385), [TC-019262](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L386), [TC-019263](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L387), [TC-019265](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L388), [TC-019266](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L389), [TC-019268](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L390), [TC-019269](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L391), [TC-019271](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L392), [TC-019272](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L393), [TC-019273](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L394), [TC-019275](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L395), [TC-019276](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L396), [TC-019277](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L397), [TC-019279](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L398), [TC-019280](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L399), [TC-019282](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L400), [TC-019283](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L401), [TC-019285](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L402), [TC-019286](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L403), [TC-019288](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L404), [TC-019289](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L405), [TC-019291](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L406), [TC-019292](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L407), [TC-019294](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L408), [TC-019295](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L409), [TC-019297](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L410), [TC-019298](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L411), [TC-019302](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L414), [TC-019303](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L415), [TC-019305](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L416), [TC-019306](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L417), [TC-019308](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L418), [TC-019309](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L419), [TC-019311](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L420), [TC-019312](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L421), [TC-019314](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L422), [TC-019315](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L423), [TC-019317](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L424), [TC-019318](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L425), [TC-019322](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L428), [TC-019323](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L429), [TC-019325](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L430), [TC-019326](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L431), [TC-019328](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L432), [TC-019329](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L433), [TC-019331](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L434), [TC-019332](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L435), [TC-019334](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L436), [TC-019335](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L437), [TC-019337](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L438), [TC-019338](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L439), [TC-019342](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L442), [TC-019343](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L443), [TC-019345](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L444), [TC-019346](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L445), [TC-019348](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L446), [TC-019349](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L447), [TC-019351](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L448), [TC-019352](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L449), [TC-019354](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L450), [TC-019355](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L451), [TC-019357](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L452), [TC-019358](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L453), [TC-019362](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L456), [TC-019363](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L457), [TC-019365](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L458), [TC-019366](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L459), [TC-019368](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L460), [TC-019369](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L461), [TC-019371](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L462), [TC-019372](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L463), [TC-019374](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L464), [TC-019375](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L465), [TC-019377](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L466), [TC-019378](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L467), [TC-019382](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L470), [TC-019383](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L471), [TC-019385](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L472), [TC-019386](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L473), [TC-019388](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L474), [TC-019389](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L475), [TC-019391](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L476), [TC-019392](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L477), [TC-019394](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L478), [TC-019395](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L479), [TC-019412](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L495), [TC-019414](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L497), [TC-019416](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L499), [TC-019418](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L501), [TC-019420](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L503), [TC-019422](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L505), [TC-019424](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L507), [TC-019441](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L517), [TC-019442](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L518), [TC-019443](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L519), [TC-019444](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L520), [TC-019445](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L521), [TC-019446](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L522), [TC-019447](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L523)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-018845](#tc-018845) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L14)) | `pending_sme` | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture -> Purchase Reversal -> Totals Request | [TD-TC-018845.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018845.step1.purchase.json), [TD-TC-018845.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018845.step2.reversal.json), [TD-TC-018845.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018845.step3.totals.json) |
| [TC-018862](#tc-018862) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L30)) | `pending_sme` | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture -> Purchase Reversal -> Totals Request | [TD-TC-018862.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018862.step1.purchase.json), [TD-TC-018862.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018862.step2.reversal.json), [TD-TC-018862.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018862.step3.totals.json) |
| [TC-019246](#tc-019246) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L375)) | `pending_sme` | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return approved -> Totals Request | [TD-TC-019246.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-019246.step1.return.json), [TD-TC-019246.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-019246.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-018845 | - | test case record [test_cases.jsonl line 14](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L14) → `step 2 expected_response` | `step 2 expected_response` = `null` | The test case does not state the expected Response Code |
| TC-018862 | - | test case record [test_cases.jsonl line 30](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L30) → `step 2 expected_response` | `step 2 expected_response` = `null` | The test case does not state the expected Response Code |
| TC-019246 | - | test case record [test_cases.jsonl line 375](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L375) → `step 1 expected_response` | `step 1 expected_response` = `null` | The test case does not state the expected Response Code |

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

[TC-018845](#tc-018845), [TC-018846](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L15), [TC-018862](#tc-018862), [TC-018863](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L31), [TC-018880](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L47), [TC-018881](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L48), [TC-018896](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L62), [TC-018897](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L63), [TC-018912](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L77), [TC-018913](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L78), [TC-018928](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L92), [TC-018929](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L93), [TC-018944](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L107), [TC-018945](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L108), [TC-018960](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L122), [TC-018961](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L123), [TC-018990](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L151), [TC-018991](#tc-018991), [TC-018992](#tc-018992), [TC-019030](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L190), [TC-019031](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L191), [TC-019032](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L192), [TC-019066](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L222), [TC-019067](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L223), [TC-019068](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L224), [TC-019104](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L255), [TC-019105](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L256), [TC-019106](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L257), [TC-019137](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L283), [TC-019138](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L284), [TC-019139](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L285), [TC-019170](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L311), [TC-019171](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L312), [TC-019172](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L313), [TC-019202](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L339), [TC-019203](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L340), [TC-019204](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L341), [TC-019236](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L367), [TC-019237](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L368), [TC-019238](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L369), [TC-019246](#tc-019246), [TC-019250](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L378), [TC-019254](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L381), [TC-019257](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L383), [TC-019260](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L385), [TC-019263](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L387), [TC-019266](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L389), [TC-019269](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L391), [TC-019272](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L393), [TC-019276](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L396), [TC-019280](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L399), [TC-019283](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L401), [TC-019286](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L403), [TC-019289](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L405), [TC-019292](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L407), [TC-019295](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L409), [TC-019298](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L411), [TC-019303](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L415), [TC-019306](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L417), [TC-019309](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L419), [TC-019312](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L421), [TC-019315](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L423), [TC-019318](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L425), [TC-019323](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L429), [TC-019326](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L431), [TC-019329](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L433), [TC-019332](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L435), [TC-019335](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L437), [TC-019338](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L439), [TC-019343](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L443), [TC-019346](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L445), [TC-019349](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L447), [TC-019352](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L449), [TC-019355](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L451), [TC-019358](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L453), [TC-019363](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L457), [TC-019366](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L459), [TC-019369](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L461), [TC-019372](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L463), [TC-019375](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L465), [TC-019378](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L467), [TC-019383](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L471), [TC-019386](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L473), [TC-019389](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L475), [TC-019392](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L477), [TC-019395](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L479)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-018845](#tc-018845) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L14)) | `pending_sme` | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture -> Purchase Reversal -> Totals Request | [TD-TC-018845.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018845.step1.purchase.json), [TD-TC-018845.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018845.step2.reversal.json), [TD-TC-018845.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018845.step3.totals.json) |
| [TC-018862](#tc-018862) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L30)) | `pending_sme` | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture -> Purchase Reversal -> Totals Request | [TD-TC-018862.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018862.step1.purchase.json), [TD-TC-018862.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018862.step2.reversal.json), [TD-TC-018862.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018862.step3.totals.json) |
| [TC-018992](#tc-018992) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L153)) | `pending_sme` | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only, then Totals Request (totals include it) → approved | Running total / state: Authorization Only approved -> Totals Request | [TD-TC-018992.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018992.step1.auth-only.json), [TD-TC-018992.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018992.step2.totals.json) |
| [TC-018991](#tc-018991) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L152)) | `pending_sme` | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-018991.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018991.step1.auth-only.json), [TD-TC-018991.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018991.step2.completion.json), [TD-TC-018991.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018991.step3.totals.json) |
| [TC-019246](#tc-019246) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L375)) | `pending_sme` | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return approved -> Totals Request | [TD-TC-019246.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-019246.step1.return.json), [TD-TC-019246.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-019246.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-018845 | 3 | [TD-TC-018845.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018845.step3.totals.json#L5) → `Totals Data Segment` | `TUU38T2M, IPALWIPW, N3069P5Y` | The device version fields of the Totals Request are generated values |
| TC-018862 | 3 | [TD-TC-018862.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018862.step3.totals.json#L5) → `Totals Data Segment` | `T4XIQC8N, U3N9Q7NS, 6Y4EQCT2` | The device version fields of the Totals Request are generated values |
| TC-018992 | 2 | [TD-TC-018992.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018992.step2.totals.json#L5) → `Totals Data Segment` | `G7ESPUTV, 4FWBEGIX, T7TMXXPC` | The device version fields of the Totals Request are generated values |
| TC-018991 | 3 | [TD-TC-018991.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018991.step3.totals.json#L5) → `Totals Data Segment` | `2PVTD2A0, 4U5XBUDI, K1HVWUIU` | The device version fields of the Totals Request are generated values |
| TC-019246 | 2 | [TD-TC-019246.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-019246.step2.totals.json#L5) → `Totals Data Segment` | `THRCS8EH, ZRWHC61P, A5Q1XE3M` | The device version fields of the Totals Request are generated values |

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

**Test data excerpt - [TC-018845](#tc-018845), step 3, `TD-TC-018845.step3.totals.json` (selected fields, actual then expected):**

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

[TC-018977](#tc-018977), [TC-018978](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L139), [TC-018982](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L143), [TC-018983](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L144), [TC-018984](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L145), [TC-018985](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L146), [TC-018986](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L147), [TC-018987](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L148), [TC-018988](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L149), [TC-018991](#tc-018991), [TC-018997](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L158), [TC-019016](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L176), [TC-019017](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L177), [TC-019022](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L182), [TC-019023](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L183), [TC-019024](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L184), [TC-019025](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L185), [TC-019026](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L186), [TC-019027](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L187), [TC-019028](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L188), [TC-019031](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L191), [TC-019035](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L195)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-018977](#tc-018977) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L138)) | `pending_sme` | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) | Single rule broken: Authorization Only -> Purchase/Capture with Sequence Number not matching the original -> declined | [TD-TC-018977.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018977.step1.auth-only.json), [TD-TC-018977.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018977.step2.completion.json) |
| [TC-018991](#tc-018991) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L152)) | `pending_sme` | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-018991.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018991.step1.auth-only.json), [TD-TC-018991.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018991.step2.completion.json), [TD-TC-018991.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018991.step3.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-018977 | 2 | TD-TC-018977.step2.completion.json | `(absent)` | The completion of an EMV authorization carries no chip data |
| TC-018991 | 2 | TD-TC-018991.step2.completion.json | `(absent)` | The completion of an EMV authorization carries no chip data |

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

[TC-018991](#tc-018991), [TC-019031](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L191), [TC-019067](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L223), [TC-019105](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L256), [TC-019138](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L284), [TC-019171](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L312), [TC-019203](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L340), [TC-019237](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L368)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-018991](#tc-018991) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L152)) | `pending_sme` | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-018991.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018991.step1.auth-only.json), [TD-TC-018991.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018991.step2.completion.json), [TD-TC-018991.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018991.step3.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-018991 | 3 | [TD-TC-018991.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018991.step3.totals.json#L5) → `Totals Data Segment` | `CC  ` | The Authorization Only step has no AO bucket in the totals |

### Expected behavior

- Confirm with BUYPASS whether the AO bucket is sent after the authorization is completed.

### Why it matters

- Section 12.6 lists Preauthorization (AO) as bucket 4, and the grand total leaves the AO bucket out. This flow has an approved Authorization Only, but only the CC bucket is sent. ATL105 says cancellations subtract from the AO bucket; it does not say whether a completed authorization stays in it.

### Acceptance criteria

- Confirm with BUYPASS.

**Specification reference (ATL105, word for word):**

- Section 12.6 Totals Data Segment, PDF p.237 (printed 12-20): "Field Nos. 15–17 are sent up to a maximum of 18 times—once for each of the following card types—in the order shown and only when data occurs for a card type." ([ATL105 text line 13692](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L13692))
- Section 9.2 Local Totals, PDF p.72 (printed 9-8): "The grand total includes all transactions except the non-financial transactions grouped in the following categories: • AO—Authorization only" ([ATL105 text line 3719](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L3719))

**Test data excerpt - [TC-018991](#tc-018991), step 3, `TD-TC-018991.step3.totals.json` (selected fields, actual then expected):**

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

[TC-019246](#tc-019246), [TC-019250](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L378), [TC-019254](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L381), [TC-019257](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L383), [TC-019260](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L385), [TC-019263](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L387), [TC-019266](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L389), [TC-019269](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L391)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-019246](#tc-019246) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L375)) | `pending_sme` | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return approved -> Totals Request | [TD-TC-019246.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-019246.step1.return.json), [TD-TC-019246.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-019246.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-019246 | 2 | [TD-TC-019246.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-019246.step2.totals.json#L5) → `Totals Data Segment` | `count 00001, amount 00000000, grand total 00000000` | The totals do not match the transactions of the flow |

### Expected behavior

- Confirm with BUYPASS how a negative net amount is reported in the Totals Request.

### Why it matters

- Section 9.2: a Merchandise Return increases the count and decreases the dollar amount, so the card bucket nets to count 00001 and amount -$15.00. Card Type Total Amount (Element 15) is a fixed-length unsigned 8-digit amount and ATL105 does not say how a negative net amount is sent; the file sends 00000000.

### Acceptance criteria

- Confirm with BUYPASS how a negative net amount is reported in the Totals Request.

**Specification reference (ATL105, word for word):**

- Section 9.2 Local Totals, PDF p.72 (printed 9-8): "A Merchandise Return increases the count and decreases the dollar amount for the corresponding category as well as the grand total." ([ATL105 text line 3733](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L3733))
- Element 15 Card Type Total Amount (Chapter 13), PDF p.374 (printed 13-34): "Fixed length of eight digits with two assumed decimal places" ([ATL105 text line 21868](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L21868))

**Test data excerpt - [TC-019246](#tc-019246), step 2, `TD-TC-019246.step2.totals.json` (selected fields, actual then expected):**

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

[TC-018964](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L125), [TC-018970](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L131), [TC-018971](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L132), [TC-018979](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L140), [TC-019003](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L163), [TC-019009](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L169), [TC-019010](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L170), [TC-019018](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L178), [TC-019042](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L201), [TC-019049](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L206), [TC-019057](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L214), [TC-019080](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L234), [TC-019087](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L239), [TC-019095](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L247), [TC-019113](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L262), [TC-019120](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L267), [TC-019128](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L275), [TC-019146](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L290), [TC-019153](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L295), [TC-019161](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L303), [TC-019179](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L318), [TC-019186](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L323), [TC-019194](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L331), [TC-019212](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L346), [TC-019219](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L351), [TC-019227](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L359), [TC-019455](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L531), [TC-019456](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L532), [TC-019457](#tc-019457), [TC-019458](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L534), [TC-019459](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L535), [TC-019460](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L536), [TC-019462](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L537), [TC-019463](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L538), [TC-019465](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L540), [TC-019466](#tc-019466), [TC-019467](#tc-019467)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-019457](#tc-019457) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L533)) | `pending_sme` | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Credential on File Recharge Card Required field Terminal Identifier omitted → declined | Required field Terminal Identifier omitted | [TD-TC-019457.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-019457.json) |
| [TC-019466](#tc-019466) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L541)) | `pending_sme` | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS EMV Contactless Chip Balance Inquiry Account Number one byte over its documented maximum length (24) → declined | Account Number one byte over its documented maximum length (24) | [TD-TC-019466.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-019466.json) |
| [TC-019467](#tc-019467) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L542)) | `pending_sme` | BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS EMV Contactless Chip Purchase/Capture Account Number exactly at its documented maximum length (24 bytes) is accepted → approved | Account Number exactly at its documented maximum length (24 bytes) is accepted | [TD-TC-019467.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-019467.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-019457 | - | test case record [test_cases.jsonl line 533](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L533) → `spec_basis[0]` | `spec_basis[0]` = p.637: "Transaction The Terminal Transaction Number should be unique for each Number Original Auth (aka Estimated Auth). This field should be sent with the same value for all subsequent transactions tied to this original" | The quote cited for p.637 is not word-for-word in ATL105 |
| TC-019457 | - | test case record [test_cases.jsonl line 533](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L533) → `spec_basis[1]` | `spec_basis[1]` = `p.417: "Terminal Identifier: AN max 22"` | The quote cited for p.417 is not word-for-word in ATL105 |
| TC-019466 | - | test case record [test_cases.jsonl line 541](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L541) → `spec_basis[1]` | `spec_basis[1]` = `p.363: "Account Number: ANS max 24"` | The quote cited for p.363 is not word-for-word in ATL105 |
| TC-019467 | - | test case record [test_cases.jsonl line 542](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L542) → `spec_basis[1]` | `spec_basis[1]` = `p.363: "Account Number: ANS max 24"` | The quote cited for p.363 is not word-for-word in ATL105 |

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
| Information | Join Account Number and expiry with '=' in the wire message | [TC-018900](#tc-018900), [TC-018916](#tc-018916), [TC-018833](#tc-018833), [TC-018932](#tc-018932), [TC-018845](#tc-018845), [TC-018862](#tc-018862), [TC-019078](#tc-019078), [TC-018977](#tc-018977), [TC-018991](#tc-018991) | `5560917117356465 / 1031` | [TD-TC-018900.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018900.step2.reversal.json#L14), [TD-TC-018900.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018900.step2.reversal.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5560917117356465=1031. No change in the test data. |
| Intended violation of a negative test (correct) | Step 2: same sequence number as the original - check failed | [TC-018900](#tc-018900), [TC-018916](#tc-018916), [TC-018833](#tc-018833), [TC-018932](#tc-018932), [TC-018977](#tc-018977) | `000002` | [TD-TC-018900.step2.reversal.json line 22](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018900.step2.reversal.json#L22) → `Standard Message Data Segment → SequenceNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `189001`). |
| Intended violation of a negative test (correct) | Terminal Identifier is empty | [TC-019457](#tc-019457), [TC-019078](#tc-019078) | `(empty)` | [TD-TC-019457.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-019457.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `Populate Terminal Identifier.`). |
| Intended violation of a negative test (correct) | Account Number is not valid | [TC-019466](#tc-019466) | `AAAAAAAAAAAAAAAAAAAAAAAAA` | [TD-TC-019466.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-019466.json#L14) → `Standard Message Data Segment → AccountNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule).`). |

<a id="test-data"></a>

## Test data - actual and expected, per test case

For each test case: its findings (actual value, where it is, what it should be), the test data as delivered (click to expand) and the expected test data - the same file with every change; each changed line ends with a `//` comment naming the defect id. Values in `<...>` must come from the client, BUYPASS or the previous response.

<a id="tc-018900"></a>

### TC-018900 (BR18_TS5_TC2) - Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined

**Test name:** BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm). **What the test does:** step 1 sends `0078` (POS Purchase/Capture), expected Response Code `0`; step 2 sends `8078` (Purchase reversal), expected Response Code `1`.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 65](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L65) · **Every field against ATL105:** [Result_MD_Folder/TC-018900.md](Result_MD_Folder/TC-018900.md) · **Step-by-step guide:** [TC-018900-Manual-Validation.md](Manual%20Validation/TC-018900-Manual-Validation.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Prompt Code is not valid | Test data defect | `0078` | [TD-TC-018900.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018900.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E. |
| D-09 | Prompt Code is not valid | Test data defect | `8078` | [TD-TC-018900.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018900.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '8' = Purchase reversal; Card Type '078' = see Appendix E. |
| D-16 | Card Discretionary Block Data is not valid | Test data defect | `1031` | [TD-TC-018900.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018900.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `CardDiscretionaryBlockData` = `3110` - the expiry as YYMM (the original's MMYY `1031` with month and year swapped), as every follow-on transaction sends it. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-018900.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018900.step1.purchase.json#L9), [TD-TC-018900.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018900.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5560917117356465` | [TD-TC-018900.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018900.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `1031` | [TD-TC-018900.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018900.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5560917117356465` | [TD-TC-018900.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018900.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `1031` | [TD-TC-018900.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018900.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| N-01 | Step 2: same sequence number as the original - check failed | Intended violation of a negative test (correct) | `000002` | [TD-TC-018900.step2.reversal.json line 22](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018900.step2.reversal.json#L22) → `Standard Message Data Segment → SequenceNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `189001`). |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5560917117356465 / 1031` | [TD-TC-018900.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018900.step2.reversal.json#L14), [TD-TC-018900.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018900.step2.reversal.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5560917117356465=1031. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-018900.step1.purchase.json (click to expand)</summary>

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
      "AccountNumber": "5560917117356465",
      "CardDiscretionaryBlockData": "1031",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "189001",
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

<details open><summary>Test data - expected, step 1: TD-TC-018900.step1.purchase.json (changed lines end with //)</summary>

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
      "AccountNumber": "5560917117356465",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "1031",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "189001",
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

<details><summary>Test data - actual, step 2: TD-TC-018900.step2.reversal.json (click to expand)</summary>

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
      "AccountNumber": "5560917117356465",
      "CardDiscretionaryBlockData": "1031",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",
      "ApprovalNumber": "LMHK8R",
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

<details open><summary>Test data - expected, step 2: TD-TC-018900.step2.reversal.json (changed lines end with //)</summary>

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
      "AccountNumber": "5560917117356465",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "3110",  // INFO: the wire message sends AccountNumber '=' this value: 5560917117356465=1031; D-16: expiry as YYMM - the original's MMYY 1031 with month and year swapped (follow-on transaction, Section 10.1.8.2); I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",  // N-01: different from step 1 ('189001') on purpose - the rule this negative test breaks; keep
      "ApprovalNumber": "LMHK8R",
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

<a id="tc-018916"></a>

### TC-018916 (BR18_TS6_TC2) - Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined

**Test name:** BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm). **What the test does:** step 1 sends `0078` (POS Purchase/Capture), expected Response Code `0`; step 2 sends `8078` (Purchase reversal), expected Response Code `1`.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 80](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L80) · **Every field against ATL105:** [Result_MD_Folder/TC-018916.md](Result_MD_Folder/TC-018916.md) · **Step-by-step guide:** [TC-018916-Manual-Validation.md](Manual%20Validation/TC-018916-Manual-Validation.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Prompt Code is not valid | Test data defect | `0078` | [TD-TC-018916.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018916.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E. |
| D-09 | Prompt Code is not valid | Test data defect | `8078` | [TD-TC-018916.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018916.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '8' = Purchase reversal; Card Type '078' = see Appendix E. |
| D-16 | Card Discretionary Block Data is not valid | Test data defect | `0129` | [TD-TC-018916.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018916.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `CardDiscretionaryBlockData` = `2901` - the expiry as YYMM (the original's MMYY `0129` with month and year swapped), as every follow-on transaction sends it. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-018916.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018916.step1.purchase.json#L9), [TD-TC-018916.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018916.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5564527604173897` | [TD-TC-018916.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018916.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `0129` | [TD-TC-018916.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018916.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5564527604173897` | [TD-TC-018916.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018916.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `0129` | [TD-TC-018916.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018916.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| N-01 | Step 2: same sequence number as the original - check failed | Intended violation of a negative test (correct) | `000002` | [TD-TC-018916.step2.reversal.json line 22](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018916.step2.reversal.json#L22) → `Standard Message Data Segment → SequenceNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `189161`). |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5564527604173897 / 0129` | [TD-TC-018916.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018916.step2.reversal.json#L14), [TD-TC-018916.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018916.step2.reversal.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5564527604173897=0129. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-018916.step1.purchase.json (click to expand)</summary>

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
      "AccountNumber": "5564527604173897",
      "CardDiscretionaryBlockData": "0129",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "189161",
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

<details open><summary>Test data - expected, step 1: TD-TC-018916.step1.purchase.json (changed lines end with //)</summary>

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
      "AccountNumber": "5564527604173897",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "0129",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "189161",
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

<details><summary>Test data - actual, step 2: TD-TC-018916.step2.reversal.json (click to expand)</summary>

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
      "AccountNumber": "5564527604173897",
      "CardDiscretionaryBlockData": "0129",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",
      "ApprovalNumber": "02P5H3",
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

<details open><summary>Test data - expected, step 2: TD-TC-018916.step2.reversal.json (changed lines end with //)</summary>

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
      "AccountNumber": "5564527604173897",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "2901",  // INFO: the wire message sends AccountNumber '=' this value: 5564527604173897=0129; D-16: expiry as YYMM - the original's MMYY 0129 with month and year swapped (follow-on transaction, Section 10.1.8.2); I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",  // N-01: different from step 1 ('189161') on purpose - the rule this negative test breaks; keep
      "ApprovalNumber": "02P5H3",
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

<a id="tc-018833"></a>

### TC-018833 (BR18_TS1_TC3) - Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined

**Test name:** BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm). **What the test does:** step 1 sends `0078` (POS Purchase/Capture), expected Response Code `0`; step 2 sends `8078` (Purchase reversal), expected Response Code `1`.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 2](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L2) · **Every field against ATL105:** [Result_MD_Folder/TC-018833.md](Result_MD_Folder/TC-018833.md) · **Step-by-step guide:** [TC-018833-Manual-Validation.md](Manual%20Validation/TC-018833-Manual-Validation.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Prompt Code is not valid | Test data defect | `0078` | [TD-TC-018833.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018833.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E. |
| D-09 | Prompt Code is not valid | Test data defect | `8078` | [TD-TC-018833.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018833.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '8' = Purchase reversal; Card Type '078' = see Appendix E. |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-018833.step1.purchase.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018833.step1.purchase.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=608BD2314353B7ED, 9F36=A7A5, 9F37=CEA418A0, 95=8000008000` | [TD-TC-018833.step1.purchase.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018833.step1.purchase.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-018833.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018833.step1.purchase.json#L9), [TD-TC-018833.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018833.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5560892272868853` | [TD-TC-018833.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018833.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `32062017415242876710` | [TD-TC-018833.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018833.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5560892272868853` | [TD-TC-018833.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018833.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `3206` | [TD-TC-018833.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018833.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| N-01 | Step 2: same sequence number as the original - check failed | Intended violation of a negative test (correct) | `000002` | [TD-TC-018833.step2.reversal.json line 22](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018833.step2.reversal.json#L22) → `Standard Message Data Segment → SequenceNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `188331`). |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5560892272868853 / 3206` | [TD-TC-018833.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018833.step2.reversal.json#L14), [TD-TC-018833.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018833.step2.reversal.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5560892272868853=3206. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-018833.step1.purchase.json (click to expand)</summary>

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
      "AccountNumber": "5560892272868853",
      "CardDiscretionaryBlockData": "32062017415242876710",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "188331",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601089C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608608BD2314353B7ED9F2701809F3303E0F0C89F34035E03029F3501229F3602A7A59F3704CEA418A09F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-018833.step1.purchase.json (changed lines end with //)</summary>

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
      "AccountNumber": "5560892272868853",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "32062017415242876710",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "188331",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601089C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608608BD2314353B7ED9F2701809F3303E0F0C89F34035E03029F3501229F3602A7A59F3704CEA418A09F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-018833.step2.reversal.json (click to expand)</summary>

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
      "AccountNumber": "5560892272868853",
      "CardDiscretionaryBlockData": "3206",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",
      "ApprovalNumber": "7VURS2",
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

<details open><summary>Test data - expected, step 2: TD-TC-018833.step2.reversal.json (changed lines end with //)</summary>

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
      "AccountNumber": "5560892272868853",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "3206",  // INFO: the wire message sends AccountNumber '=' this value: 5560892272868853=3206; I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",  // N-01: different from step 1 ('188331') on purpose - the rule this negative test breaks; keep
      "ApprovalNumber": "7VURS2",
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

<a id="tc-018932"></a>

### TC-018932 (BR18_TS7_TC2) - Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined

**Test name:** BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm). **What the test does:** step 1 sends `0078` (POS Purchase/Capture), expected Response Code `0`; step 2 sends `8078` (Purchase reversal), expected Response Code `1`.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 95](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L95) · **Every field against ATL105:** [Result_MD_Folder/TC-018932.md](Result_MD_Folder/TC-018932.md) · **Step-by-step guide:** [TC-018932-Manual-Validation.md](Manual%20Validation/TC-018932-Manual-Validation.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Prompt Code is not valid | Test data defect | `0078` | [TD-TC-018932.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018932.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E. |
| D-09 | The Credential on File indicators are missing | Test data defect | `tables sent: 005, 031, 030, 032, 049` | [TD-TC-018932.step1.purchase.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018932.step1.purchase.json#L27) → `Variable Information Data Segment` | Add Table 056 sub-table 09 (MasterCard MIT/CIT category). |
| D-09 | Prompt Code is not valid | Test data defect | `8078` | [TD-TC-018932.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018932.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '8' = Purchase reversal; Card Type '078' = see Appendix E. |
| D-16 | Card Discretionary Block Data is not valid | Test data defect | `0427` | [TD-TC-018932.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018932.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `CardDiscretionaryBlockData` = `2704` - the expiry as YYMM (the original's MMYY `0427` with month and year swapped), as every follow-on transaction sends it. |
| D-09 | The Credential on File indicators are missing | Test data defect | `tables sent: 005, 031, 030, 032, 049` | [TD-TC-018932.step2.reversal.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018932.step2.reversal.json#L27) → `Variable Information Data Segment` | Add Table 056 sub-table 09 (MasterCard MIT/CIT category). |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-018932.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018932.step1.purchase.json#L9), [TD-TC-018932.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018932.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5564859153677295` | [TD-TC-018932.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018932.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `0427` | [TD-TC-018932.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018932.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5564859153677295` | [TD-TC-018932.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018932.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `0427` | [TD-TC-018932.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018932.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| S-01 | Expiry format for stored credentials is not stated | To confirm with BUYPASS / SME | `0427` | Card Discretionary Block Data (entry mode 10 steps) | Confirm the expiry format for entry mode 10 with BUYPASS. |
| N-01 | Step 2: same sequence number as the original - check failed | Intended violation of a negative test (correct) | `000002` | [TD-TC-018932.step2.reversal.json line 22](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018932.step2.reversal.json#L22) → `Standard Message Data Segment → SequenceNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `189321`). |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5564859153677295 / 0427` | [TD-TC-018932.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018932.step2.reversal.json#L14), [TD-TC-018932.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018932.step2.reversal.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5564859153677295=0427. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-018932.step1.purchase.json (click to expand)</summary>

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
      "AccountNumber": "5564859153677295",
      "CardDiscretionaryBlockData": "0427",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "189321",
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

<details open><summary>Test data - expected, step 1: TD-TC-018932.step1.purchase.json (changed lines end with //)</summary>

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
      "AccountNumber": "5564859153677295",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "0427",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "189321",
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

<details><summary>Test data - actual, step 2: TD-TC-018932.step2.reversal.json (click to expand)</summary>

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
      "AccountNumber": "5564859153677295",
      "CardDiscretionaryBlockData": "0427",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",
      "ApprovalNumber": "ZFPN6N",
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

<details open><summary>Test data - expected, step 2: TD-TC-018932.step2.reversal.json (changed lines end with //)</summary>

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
      "AccountNumber": "5564859153677295",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "2704",  // INFO: the wire message sends AccountNumber '=' this value: 5564859153677295=0427; D-16: expiry as YYMM - the original's MMYY 0427 with month and year swapped (follow-on transaction, Section 10.1.8.2); I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",  // N-01: different from step 1 ('189321') on purpose - the rule this negative test breaks; keep
      "ApprovalNumber": "ZFPN6N",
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

<a id="tc-019457"></a>

### TC-019457 (BR18_TS61_TC1) - Required field Terminal Identifier omitted

**Test name:** BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Credential on File Recharge Card Required field Terminal Identifier omitted → declined. **What the test does:** step 1 sends `Q078` (Recharge Card), expected Response Code `1`.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 533](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L533) · **Every field against ATL105:** [Result_MD_Folder/TC-019457.md](Result_MD_Folder/TC-019457.md) · **Step-by-step guide:** [TC-019457-Manual-Validation.md](Manual%20Validation/TC-019457-Manual-Validation.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Prompt Code is not valid | Test data defect | `Q078` | [TD-TC-019457.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-019457.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type 'Q' = Recharge Card; Card Type '078' = see Appendix E. |
| D-09 | Table 030 (POS Condition Code) is missing | Test data defect | `tables sent: 005, 031` | [TD-TC-019457.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-019457.json#L27) → `Variable Information Data Segment` | Add Table 030 (10 digits, values from Appendix Q) for the certified terminal. |
| D-09 | The Credential on File indicators are missing | Test data defect | `tables sent: 005, 031` | [TD-TC-019457.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-019457.json#L27) → `Variable Information Data Segment` | Add Table 032 sub-table 08 = 'C' (Credential on File); Table 049 sub-table 02 (Transaction Initiation Indicator 'C' or 'M'); Table 056 sub-table 09 (MasterCard MIT/CIT category). |
| Q-03 | The quote cited for p.637 is not word-for-word in ATL105 | Citation issue | `spec_basis[0]` = p.637: "Transaction The Terminal Transaction Number should be unique for each Number Original Auth (aka Estimated Auth). This field should be sent with the same value for all subsequent transactions tied to this original" | test case record [test_cases.jsonl line 533](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L533) → `spec_basis[0]` | Quote the text exactly as it appears on the page. |
| Q-03 | The quote cited for p.417 is not word-for-word in ATL105 | Citation issue | `spec_basis[1]` = `p.417: "Terminal Identifier: AN max 22"` | test case record [test_cases.jsonl line 533](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L533) → `spec_basis[1]` | Quote the text exactly as it appears: "The Terminal Identifier must be assigned by and set up at BUYPASS.". |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5560925209376812` | [TD-TC-019457.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-019457.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `1028` | [TD-TC-019457.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-019457.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| S-01 | Expiry format for stored credentials is not stated | To confirm with BUYPASS / SME | `1028` | Card Discretionary Block Data (entry mode 10 steps) | Confirm the expiry format for entry mode 10 with BUYPASS. |
| C-07 | The 'different terminal' is a generated value not set up at BUYPASS | To confirm with BUYPASS / SME | `None` | [TD-TC-019457.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-019457.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Use a second real terminal of the same merchant. |
| N-01 | Terminal Identifier is empty | Intended violation of a negative test (correct) | `(empty)` | [TD-TC-019457.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-019457.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `Populate Terminal Identifier.`). |

<details><summary>Test data - actual, step 1: TD-TC-019457.json (click to expand)</summary>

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
      "AccountNumber": "5560925209376812",
      "CardDiscretionaryBlockData": "1028",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "194571",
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

<details open><summary>Test data - expected, step 1: TD-TC-019457.json (changed lines end with //)</summary>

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
      "AccountNumber": "5560925209376812",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "1028",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "194571",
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

<a id="tc-019466"></a>

### TC-019466 (BR18_TS26_TC1) - Account Number one byte over its documented maximum length (24)

**Test name:** BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS EMV Contactless Chip Balance Inquiry Account Number one byte over its documented maximum length (24) → declined. **What the test does:** step 1 sends `E078` (Balance Inquiry), expected Response Code `1`.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 541](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L541) · **Every field against ATL105:** [Result_MD_Folder/TC-019466.md](Result_MD_Folder/TC-019466.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Prompt Code is not valid | Test data defect | `E078` | [TD-TC-019466.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-019466.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type 'E' = Balance Inquiry; Card Type '078' = see Appendix E. |
| D-09 | The card data is empty (Card Discretionary Block Data) | Test data defect | `(empty)` | [TD-TC-019466.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-019466.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Fill in the data read from the card (entry mode 07 = contactless chip read) from the client's MasterCard Credit test card. Until the card profile is supplied, keep the test case blocked and write an explicit placeholder instead of an empty field. |
| Q-03 | The quote cited for p.363 is not word-for-word in ATL105 | Citation issue | `spec_basis[1]` = `p.363: "Account Number: ANS max 24"` | test case record [test_cases.jsonl line 541](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L541) → `spec_basis[1]` | Quote the text exactly as it appears on the page. |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-019466.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-019466.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=A6B8F3A2E155F563, 9F36=5ADE, 9F37=EEAD6AC0, 95=8000008000` | [TD-TC-019466.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-019466.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-04 | Contactless chip data reuses the contact tag set | Awaiting client input / run-time value | `22 tags, CVM 9F34 = 5E0302` | [TD-TC-019466.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-019466.json#L54) → `EMV Request Data Segment → EMVChipData` | Confirm the contactless chip data with a MasterCard contactless (M/Chip) kernel trace. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-019466.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-019466.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| N-01 | Account Number is not valid | Intended violation of a negative test (correct) | `AAAAAAAAAAAAAAAAAAAAAAAAA` | [TD-TC-019466.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-019466.json#L14) → `Standard Message Data Segment → AccountNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule).`). |

<details><summary>Test data - actual, step 1: TD-TC-019466.json (click to expand)</summary>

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
      "SequenceNumber": "194661",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601109C01319F02060000000000009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608A6B8F3A2E155F5639F2701809F3303E0F0C89F34035E03029F3501229F36025ADE9F3704EEAD6AC09F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-019466.json (changed lines end with //)</summary>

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
      "SequenceNumber": "194661",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601109C01319F02060000000000009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608A6B8F3A2E155F5639F2701809F3303E0F0C89F34035E03029F3501229F36025ADE9F3704EEAD6AC09F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<a id="tc-018845"></a>

### TC-018845 (BR18_TS1_TC15) - Running total / state: Purchase/Capture -> Purchase Reversal -> Totals Request

**Test name:** BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved. **What the test does:** step 1 sends `0078` (POS Purchase/Capture), expected Response Code `0`; step 2 sends `8078` (Purchase reversal), expected Response Code 0/2; step 3 sends `` (?), expected Response Code 5/6/B/D/N/W.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 14](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L14) · **Every field against ATL105:** [Result_MD_Folder/TC-018845.md](Result_MD_Folder/TC-018845.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Prompt Code is not valid | Test data defect | `0078` | [TD-TC-018845.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018845.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E. |
| D-11 | Prompt Code is not valid | Test data defect | `8078` | [TD-TC-018845.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018845.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '8' = Purchase reversal; Card Type '078' = see Appendix E. |
| D-01 | The totals do not match the transactions of the flow | Test data defect | `count 00001, amount 00000000, grand total 00000000` | [TD-TC-018845.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018845.step3.totals.json#L5) → `Totals Data Segment` | Leave out the CC bucket and send Grand Total 00000000 |
| C-04 | The test case does not state the expected Response Code | Test case issue to correct | `step 2 expected_response` = `null` | test case record [test_cases.jsonl line 14](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L14) → `step 2 expected_response` | State the expected Response Code for this transaction type (from BUYPASS or a reference run). |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-018845.step1.purchase.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018845.step1.purchase.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=08D0232B4177CEB0, 9F36=6AAD, 9F37=1610DD61, 95=8000008000` | [TD-TC-018845.step1.purchase.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018845.step1.purchase.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-05 | The device version fields of the Totals Request are generated values | Awaiting client input / run-time value | `TUU38T2M, IPALWIPW, N3069P5Y` | [TD-TC-018845.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018845.step3.totals.json#L5) → `Totals Data Segment` | Use the versions of the certified device that runs the test. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-018845.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018845.step1.purchase.json#L9), [TD-TC-018845.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018845.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5567103438558625` | [TD-TC-018845.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018845.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `31102013282280366110` | [TD-TC-018845.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018845.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5567103438558625` | [TD-TC-018845.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018845.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `3110` | [TD-TC-018845.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018845.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5567103438558625 / 3110` | [TD-TC-018845.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018845.step2.reversal.json#L14), [TD-TC-018845.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018845.step2.reversal.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5567103438558625=3110. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-018845.step1.purchase.json (click to expand)</summary>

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
      "AccountNumber": "5567103438558625",
      "CardDiscretionaryBlockData": "31102013282280366110",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "188451",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601119C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260808D0232B4177CEB09F2701809F3303E0F0C89F34035E03029F3501229F36026AAD9F37041610DD619F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-018845.step1.purchase.json (changed lines end with //)</summary>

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
      "AccountNumber": "5567103438558625",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "31102013282280366110",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "188451",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601119C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260808D0232B4177CEB09F2701809F3303E0F0C89F34035E03029F3501229F36026AAD9F37041610DD619F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-018845.step2.reversal.json (click to expand)</summary>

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
      "AccountNumber": "5567103438558625",
      "CardDiscretionaryBlockData": "3110",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "188451",
      "ApprovalNumber": "Y5MH0A",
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

<details open><summary>Test data - expected, step 2: TD-TC-018845.step2.reversal.json (changed lines end with //)</summary>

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
      "AccountNumber": "5567103438558625",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "3110",  // INFO: the wire message sends AccountNumber '=' this value: 5567103438558625=3110; I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "188451",
      "ApprovalNumber": "Y5MH0A",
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

<details><summary>Test data - actual, step 3: TD-TC-018845.step3.totals.json (click to expand)</summary>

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
      "HardwareVersion": "TUU38T2M",
      "SoftwareVersion": "IPALWIPW",
      "FirmwareVersion": "N3069P5Y",
      "SequenceNumber": "188452",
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

<details open><summary>Test data - expected, step 3: TD-TC-018845.step3.totals.json (changed lines end with //)</summary>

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
      "HardwareVersion": "TUU38T2M",
      "SoftwareVersion": "IPALWIPW",
      "FirmwareVersion": "N3069P5Y",
      "SequenceNumber": "188452",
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

<a id="tc-018862"></a>

### TC-018862 (BR18_TS2_TC16) - Running total / state: Purchase/Capture -> Purchase Reversal -> Totals Request

**Test name:** BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved. **What the test does:** step 1 sends `0078` (POS Purchase/Capture), expected Response Code `0`; step 2 sends `8078` (Purchase reversal), expected Response Code 0/2; step 3 sends `` (?), expected Response Code 5/6/B/D/N/W.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 30](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L30) · **Every field against ATL105:** [Result_MD_Folder/TC-018862.md](Result_MD_Folder/TC-018862.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Prompt Code is not valid | Test data defect | `0078` | [TD-TC-018862.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018862.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E. |
| D-11 | Prompt Code is not valid | Test data defect | `8078` | [TD-TC-018862.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018862.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '8' = Purchase reversal; Card Type '078' = see Appendix E. |
| D-01 | The totals do not match the transactions of the flow | Test data defect | `count 00001, amount 00000000, grand total 00000000` | [TD-TC-018862.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018862.step3.totals.json#L5) → `Totals Data Segment` | Leave out the CC bucket and send Grand Total 00000000 |
| C-04 | The test case does not state the expected Response Code | Test case issue to correct | `step 2 expected_response` = `null` | test case record [test_cases.jsonl line 30](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L30) → `step 2 expected_response` | State the expected Response Code for this transaction type (from BUYPASS or a reference run). |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-018862.step1.purchase.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018862.step1.purchase.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=538C089C4342CAA8, 9F36=87C9, 9F37=A45BFDD6, 95=8000008000` | [TD-TC-018862.step1.purchase.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018862.step1.purchase.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-04 | Contactless chip data reuses the contact tag set | Awaiting client input / run-time value | `22 tags, CVM 9F34 = 5E0302` | [TD-TC-018862.step1.purchase.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018862.step1.purchase.json#L54) → `EMV Request Data Segment → EMVChipData` | Confirm the contactless chip data with a MasterCard contactless (M/Chip) kernel trace. |
| I-05 | The device version fields of the Totals Request are generated values | Awaiting client input / run-time value | `T4XIQC8N, U3N9Q7NS, 6Y4EQCT2` | [TD-TC-018862.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018862.step3.totals.json#L5) → `Totals Data Segment` | Use the versions of the certified device that runs the test. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-018862.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018862.step1.purchase.json#L9), [TD-TC-018862.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018862.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5560948167084731` | [TD-TC-018862.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018862.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `28112013062556378210` | [TD-TC-018862.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018862.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5560948167084731` | [TD-TC-018862.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018862.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `2811` | [TD-TC-018862.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018862.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5560948167084731 / 2811` | [TD-TC-018862.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018862.step2.reversal.json#L14), [TD-TC-018862.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018862.step2.reversal.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5560948167084731=2811. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-018862.step1.purchase.json (click to expand)</summary>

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
      "AccountNumber": "5560948167084731",
      "CardDiscretionaryBlockData": "28112013062556378210",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "188621",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601199C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608538C089C4342CAA89F2701809F3303E0F0C89F34035E03029F3501229F360287C99F3704A45BFDD69F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-018862.step1.purchase.json (changed lines end with //)</summary>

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
      "AccountNumber": "5560948167084731",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "28112013062556378210",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "188621",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601199C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608538C089C4342CAA89F2701809F3303E0F0C89F34035E03029F3501229F360287C99F3704A45BFDD69F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-018862.step2.reversal.json (click to expand)</summary>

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
      "AccountNumber": "5560948167084731",
      "CardDiscretionaryBlockData": "2811",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "188621",
      "ApprovalNumber": "9VYSR9",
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

<details open><summary>Test data - expected, step 2: TD-TC-018862.step2.reversal.json (changed lines end with //)</summary>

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
      "AccountNumber": "5560948167084731",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "2811",  // INFO: the wire message sends AccountNumber '=' this value: 5560948167084731=2811; I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "188621",
      "ApprovalNumber": "9VYSR9",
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

<details><summary>Test data - actual, step 3: TD-TC-018862.step3.totals.json (click to expand)</summary>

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
      "HardwareVersion": "T4XIQC8N",
      "SoftwareVersion": "U3N9Q7NS",
      "FirmwareVersion": "6Y4EQCT2",
      "SequenceNumber": "188622",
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

<details open><summary>Test data - expected, step 3: TD-TC-018862.step3.totals.json (changed lines end with //)</summary>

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
      "HardwareVersion": "T4XIQC8N",
      "SoftwareVersion": "U3N9Q7NS",
      "FirmwareVersion": "6Y4EQCT2",
      "SequenceNumber": "188622",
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

<a id="tc-019078"></a>

### TC-019078 (BR18_TS11_TC34) - Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 Safeway Stored Value card (transaction not supported) -> declined

**Test name:** BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm). **What the test does:** step 1 sends `C078` (Mail/Phone Reversal), expected Response Code `1`.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 232](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L232) · **Every field against ATL105:** [Result_MD_Folder/TC-019078.md](Result_MD_Folder/TC-019078.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Prompt Code is not valid | Test data defect | `C078` | [TD-TC-019078.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-019078.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type 'C' = Mail/Phone Reversal; Card Type '078' = see Appendix E. |
| C-02 | The rule this negative test claims to break is not in ATL105 | Test case defect | `test_objective` = `Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 Safeway Stored Value card (transaction not supported) -> declined`; expected Response Code `1` | test case record [test_cases.jsonl line 232](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L232) → `test_objective` | Remove or rewrite the test around a rule ATL105 states. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-019078.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-019078.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5562041878020927` | [TD-TC-019078.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-019078.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `2811` | [TD-TC-019078.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-019078.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| N-01 | Approval Number is empty | Intended violation of a negative test (correct) | `(empty)` | [TD-TC-019078.json line 23](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-019078.json#L23) → `Standard Message Data Segment → ApprovalNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `Populate Approval Number.`). |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5562041878020927 / 2811` | [TD-TC-019078.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-019078.json#L14), [TD-TC-019078.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-019078.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5562041878020927=2811. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-019078.json (click to expand)</summary>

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
      "AccountNumber": "5562041878020927",
      "CardDiscretionaryBlockData": "2811",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "190781",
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

<details open><summary>Test data - expected, step 1: TD-TC-019078.json (changed lines end with //)</summary>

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
      "AccountNumber": "5562041878020927",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "2811",  // INFO: the wire message sends AccountNumber '=' this value: 5562041878020927=2811; I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "190781",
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

<a id="tc-018832"></a>

### TC-018832 (BR18_TS1_TC2) - Happy path: Purchase/Capture approved

**Test name:** BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved. **What the test does:** step 1 sends `0078` (POS Purchase/Capture), expected Response Code `0`.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 1](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L1) · **Every field against ATL105:** [Result_MD_Folder/TC-018832.md](Result_MD_Folder/TC-018832.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Prompt Code is not valid | Test data defect | `0078` | [TD-TC-018832.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018832.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E. |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-018832.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018832.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=EA3DFDF0485A28CE, 9F36=4942, 9F37=35335920, 95=8000008000` | [TD-TC-018832.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018832.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-018832.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018832.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5533154423091024` | [TD-TC-018832.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018832.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `32072017784093151510` | [TD-TC-018832.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018832.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |

<details><summary>Test data - actual, step 1: TD-TC-018832.json (click to expand)</summary>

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
      "AccountNumber": "5533154423091024",
      "CardDiscretionaryBlockData": "32072017784093151510",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "188321",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601199C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608EA3DFDF0485A28CE9F2701809F3303E0F0C89F34035E03029F3501229F360249429F3704353359209F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-018832.json (changed lines end with //)</summary>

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
      "AccountNumber": "5533154423091024",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "32072017784093151510",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "188321",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601199C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608EA3DFDF0485A28CE9F2701809F3303E0F0C89F34035E03029F3501229F360249429F3704353359209F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<a id="tc-018931"></a>

### TC-018931 (BR18_TS7_TC1) - Happy path: Purchase/Capture approved

**Test name:** BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS Credential on File Purchase/Capture → approved. **What the test does:** step 1 sends `0078` (POS Purchase/Capture), expected Response Code `0`.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 94](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L94) · **Every field against ATL105:** [Result_MD_Folder/TC-018931.md](Result_MD_Folder/TC-018931.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Prompt Code is not valid | Test data defect | `0078` | [TD-TC-018931.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018931.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E. |
| D-11 | The Credential on File indicators are missing | Test data defect | `tables sent: 005, 031, 030, 032, 049` | [TD-TC-018931.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018931.json#L27) → `Variable Information Data Segment` | Add Table 056 sub-table 09 (MasterCard MIT/CIT category). |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-018931.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018931.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5561497442423230` | [TD-TC-018931.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018931.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `1027` | [TD-TC-018931.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018931.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| S-01 | Expiry format for stored credentials is not stated | To confirm with BUYPASS / SME | `1027` | Card Discretionary Block Data (entry mode 10 steps) | Confirm the expiry format for entry mode 10 with BUYPASS. |

<details><summary>Test data - actual, step 1: TD-TC-018931.json (click to expand)</summary>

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
      "AccountNumber": "5561497442423230",
      "CardDiscretionaryBlockData": "1027",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "189311",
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

<details open><summary>Test data - expected, step 1: TD-TC-018931.json (changed lines end with //)</summary>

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
      "AccountNumber": "5561497442423230",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "1027",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "189311",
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

<a id="tc-018992"></a>

### TC-018992 (BR18_TS9_TC31) - Running total / state: Authorization Only approved -> Totals Request

**Test name:** BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only, then Totals Request (totals include it) → approved. **What the test does:** step 1 sends `3078` (POS Authorization Only), expected Response Code `2`; step 2 sends `` (?), expected Response Code 5/6/B/D/N/W.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 153](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L153) · **Every field against ATL105:** [Result_MD_Folder/TC-018992.md](Result_MD_Folder/TC-018992.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Prompt Code is not valid | Test data defect | `3078` | [TD-TC-018992.step1.auth-only.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018992.step1.auth-only.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '3' = POS Authorization Only; Card Type '078' = see Appendix E. |
| D-11 | Card Label (Totals) is not valid | Test data defect | `AO  ` | [TD-TC-018992.step2.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018992.step2.totals.json#L20) → `Totals Data Segment → CardLabel` | A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket. |
| D-01 | The totals do not match the transactions of the flow | Test data defect | `count 00001, amount 00001500, grand total 00000000` | [TD-TC-018992.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018992.step2.totals.json#L5) → `Totals Data Segment` | Leave out the AO bucket and send Grand Total 00000000 |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-018992.step1.auth-only.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018992.step1.auth-only.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=6DA56480D09138ED, 9F36=7246, 9F37=6AEAE37B, 95=8000008000` | [TD-TC-018992.step1.auth-only.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018992.step1.auth-only.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-05 | The device version fields of the Totals Request are generated values | Awaiting client input / run-time value | `G7ESPUTV, 4FWBEGIX, T7TMXXPC` | [TD-TC-018992.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018992.step2.totals.json#L5) → `Totals Data Segment` | Use the versions of the certified device that runs the test. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-018992.step1.auth-only.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018992.step1.auth-only.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5532382612088623` | [TD-TC-018992.step1.auth-only.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018992.step1.auth-only.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `29122018256053745610` | [TD-TC-018992.step1.auth-only.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018992.step1.auth-only.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |

<details><summary>Test data - actual, step 1: TD-TC-018992.step1.auth-only.json (click to expand)</summary>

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
      "AccountNumber": "5532382612088623",
      "CardDiscretionaryBlockData": "29122018256053745610",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "189921",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601159C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26086DA56480D09138ED9F2701809F3303E0F0C89F34035E03029F3501229F360272469F37046AEAE37B9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-018992.step1.auth-only.json (changed lines end with //)</summary>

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
      "AccountNumber": "5532382612088623",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "29122018256053745610",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "189921",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601159C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26086DA56480D09138ED9F2701809F3303E0F0C89F34035E03029F3501229F360272469F37046AEAE37B9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-018992.step2.totals.json (click to expand)</summary>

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
      "HardwareVersion": "G7ESPUTV",
      "SoftwareVersion": "4FWBEGIX",
      "FirmwareVersion": "T7TMXXPC",
      "SequenceNumber": "189922",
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

<details open><summary>Test data - expected, step 2: TD-TC-018992.step2.totals.json (changed lines end with //)</summary>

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
      "HardwareVersion": "G7ESPUTV",
      "SoftwareVersion": "4FWBEGIX",
      "FirmwareVersion": "T7TMXXPC",
      "SequenceNumber": "189922",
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

<a id="tc-019467"></a>

### TC-019467 (BR18_TS2_TC1) - Account Number exactly at its documented maximum length (24 bytes) is accepted

**Test name:** BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS EMV Contactless Chip Purchase/Capture Account Number exactly at its documented maximum length (24 bytes) is accepted → approved. **What the test does:** step 1 sends `0078` (POS Purchase/Capture), expected Response Code `0`.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 542](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L542) · **Every field against ATL105:** [Result_MD_Folder/TC-019467.md](Result_MD_Folder/TC-019467.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Prompt Code is not valid | Test data defect | `0078` | [TD-TC-019467.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-019467.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E. |
| D-15 | Account Number is not at its documented maximum length | Test data defect | `5562784312368143` | [TD-TC-019467.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-019467.json#L14) → `Standard Message Data Segment → AccountNumber` | A valid Account Number of exactly 24 characters, or drop the test if no such value can be approved. |
| Q-03 | The quote cited for p.363 is not word-for-word in ATL105 | Citation issue | `spec_basis[1]` = `p.363: "Account Number: ANS max 24"` | test case record [test_cases.jsonl line 542](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L542) → `spec_basis[1]` | Quote the text exactly as it appears on the page. |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-019467.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-019467.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=2313174135824EEB, 9F36=2875, 9F37=CA746176, 95=8000008000` | [TD-TC-019467.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-019467.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-04 | Contactless chip data reuses the contact tag set | Awaiting client input / run-time value | `22 tags, CVM 9F34 = 5E0302` | [TD-TC-019467.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-019467.json#L54) → `EMV Request Data Segment → EMVChipData` | Confirm the contactless chip data with a MasterCard contactless (M/Chip) kernel trace. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-019467.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-019467.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5562784312368143` | [TD-TC-019467.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-019467.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `28102015244691102110` | [TD-TC-019467.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-019467.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |

<details><summary>Test data - actual, step 1: TD-TC-019467.json (click to expand)</summary>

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
      "AccountNumber": "5562784312368143",
      "CardDiscretionaryBlockData": "28102015244691102110",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "194671",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601059C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26082313174135824EEB9F2701809F3303E0F0C89F34035E03029F3501229F360228759F3704CA7461769F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-019467.json (changed lines end with //)</summary>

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
      "AccountNumber": "5562784312368143",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.; D-15: A valid Account Number of exactly 24 characters, or drop the test if no such value can be approved.
      "CardDiscretionaryBlockData": "28102015244691102110",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "194671",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601059C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26082313174135824EEB9F2701809F3303E0F0C89F34035E03029F3501229F360228759F3704CA7461769F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<a id="tc-018977"></a>

### TC-018977 (BR18_TS9_TC16) - Single rule broken: Authorization Only -> Purchase/Capture with Sequence Number not matching the original -> declined

**Test name:** BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm). **What the test does:** step 1 sends `3078` (POS Authorization Only), expected Response Code `2`; step 2 sends `0078` (POS Purchase/Capture), expected Response Code `1`.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 138](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L138) · **Every field against ATL105:** [Result_MD_Folder/TC-018977.md](Result_MD_Folder/TC-018977.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Prompt Code is not valid | Test data defect | `3078` | [TD-TC-018977.step1.auth-only.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018977.step1.auth-only.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '3' = POS Authorization Only; Card Type '078' = see Appendix E. |
| D-09 | Prompt Code is not valid | Test data defect | `0078` | [TD-TC-018977.step2.completion.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018977.step2.completion.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E. |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-018977.step1.auth-only.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018977.step1.auth-only.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=8F1793FE1818C689, 9F36=E646, 9F37=CD5B53B1, 95=8000008000` | [TD-TC-018977.step1.auth-only.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018977.step1.auth-only.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-018977.step1.auth-only.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018977.step1.auth-only.json#L9), [TD-TC-018977.step2.completion.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018977.step2.completion.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5532980012828504` | [TD-TC-018977.step1.auth-only.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018977.step1.auth-only.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `31092010207498843110` | [TD-TC-018977.step1.auth-only.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018977.step1.auth-only.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5532980012828504` | [TD-TC-018977.step2.completion.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018977.step2.completion.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `3109` | [TD-TC-018977.step2.completion.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018977.step2.completion.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| S-05 | The completion of an EMV authorization carries no chip data | To confirm with BUYPASS / SME | `(absent)` | TD-TC-018977.step2.completion.json | Confirm with BUYPASS whether a completion of an EMV authorization is sent without Segment 130. |
| N-01 | Step 2: same sequence number as the original - check failed | Intended violation of a negative test (correct) | `000002` | [TD-TC-018977.step2.completion.json line 22](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018977.step2.completion.json#L22) → `Standard Message Data Segment → SequenceNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `189771`). |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5532980012828504 / 3109` | [TD-TC-018977.step2.completion.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018977.step2.completion.json#L14), [TD-TC-018977.step2.completion.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018977.step2.completion.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5532980012828504=3109. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-018977.step1.auth-only.json (click to expand)</summary>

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
      "AccountNumber": "5532980012828504",
      "CardDiscretionaryBlockData": "31092010207498843110",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "189771",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601209C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26088F1793FE1818C6899F2701809F3303E0F0C89F34035E03029F3501229F3602E6469F3704CD5B53B19F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-018977.step1.auth-only.json (changed lines end with //)</summary>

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
      "AccountNumber": "5532980012828504",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "31092010207498843110",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "189771",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601209C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26088F1793FE1818C6899F2701809F3303E0F0C89F34035E03029F3501229F3602E6469F3704CD5B53B19F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-018977.step2.completion.json (click to expand)</summary>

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
      "AccountNumber": "5532980012828504",
      "CardDiscretionaryBlockData": "3109",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",
      "ApprovalNumber": "2D1IRT",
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

<details open><summary>Test data - expected, step 2: TD-TC-018977.step2.completion.json (changed lines end with //)</summary>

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
      "AccountNumber": "5532980012828504",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "3109",  // INFO: the wire message sends AccountNumber '=' this value: 5532980012828504=3109; I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",  // N-01: different from step 1 ('189771') on purpose - the rule this negative test breaks; keep
      "ApprovalNumber": "2D1IRT",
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

<a id="tc-018991"></a>

### TC-018991 (BR18_TS9_TC30) - Running total / state: Authorization Only -> Purchase/Capture -> Totals Request

**Test name:** BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved. **What the test does:** step 1 sends `3078` (POS Authorization Only), expected Response Code `2`; step 2 sends `0078` (POS Purchase/Capture), expected Response Code `0`; step 3 sends `` (?), expected Response Code 5/6/B/D/N/W.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 152](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L152) · **Every field against ATL105:** [Result_MD_Folder/TC-018991.md](Result_MD_Folder/TC-018991.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Prompt Code is not valid | Test data defect | `3078` | [TD-TC-018991.step1.auth-only.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018991.step1.auth-only.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '3' = POS Authorization Only; Card Type '078' = see Appendix E. |
| D-11 | Prompt Code is not valid | Test data defect | `0078` | [TD-TC-018991.step2.completion.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018991.step2.completion.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E. |
| D-01 | The totals do not match the transactions of the flow | Test data defect | `count 00001, amount 00000000, grand total 00000000` | [TD-TC-018991.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018991.step3.totals.json#L5) → `Totals Data Segment` | Count 00001, amount 00001500, grand total 00001500 |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-018991.step1.auth-only.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018991.step1.auth-only.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=80BAD63CEF5B8139, 9F36=F1FD, 9F37=575431BD, 95=8000008000` | [TD-TC-018991.step1.auth-only.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018991.step1.auth-only.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-05 | The device version fields of the Totals Request are generated values | Awaiting client input / run-time value | `2PVTD2A0, 4U5XBUDI, K1HVWUIU` | [TD-TC-018991.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018991.step3.totals.json#L5) → `Totals Data Segment` | Use the versions of the certified device that runs the test. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-018991.step1.auth-only.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018991.step1.auth-only.json#L9), [TD-TC-018991.step2.completion.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018991.step2.completion.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5569670566065209` | [TD-TC-018991.step1.auth-only.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018991.step1.auth-only.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `28082015432196362110` | [TD-TC-018991.step1.auth-only.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018991.step1.auth-only.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5569670566065209` | [TD-TC-018991.step2.completion.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018991.step2.completion.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `2808` | [TD-TC-018991.step2.completion.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018991.step2.completion.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| S-05 | The completion of an EMV authorization carries no chip data | To confirm with BUYPASS / SME | `(absent)` | TD-TC-018991.step2.completion.json | Confirm with BUYPASS whether a completion of an EMV authorization is sent without Segment 130. |
| S-02 | The Authorization Only step has no AO bucket in the totals | To confirm with BUYPASS / SME | `CC  ` | [TD-TC-018991.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018991.step3.totals.json#L5) → `Totals Data Segment` | Confirm with BUYPASS whether the AO bucket is sent after the authorization is completed. |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5569670566065209 / 2808` | [TD-TC-018991.step2.completion.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018991.step2.completion.json#L14), [TD-TC-018991.step2.completion.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018991.step2.completion.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5569670566065209=2808. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-018991.step1.auth-only.json (click to expand)</summary>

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
      "AccountNumber": "5569670566065209",
      "CardDiscretionaryBlockData": "28082015432196362110",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "189911",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601189C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260880BAD63CEF5B81399F2701809F3303E0F0C89F34035E03029F3501229F3602F1FD9F3704575431BD9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-018991.step1.auth-only.json (changed lines end with //)</summary>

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
      "AccountNumber": "5569670566065209",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "28082015432196362110",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "189911",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601189C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260880BAD63CEF5B81399F2701809F3303E0F0C89F34035E03029F3501229F3602F1FD9F3704575431BD9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-018991.step2.completion.json (click to expand)</summary>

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
      "AccountNumber": "5569670566065209",
      "CardDiscretionaryBlockData": "2808",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "189911",
      "ApprovalNumber": "LX1DQ4",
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

<details open><summary>Test data - expected, step 2: TD-TC-018991.step2.completion.json (changed lines end with //)</summary>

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
      "AccountNumber": "5569670566065209",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "2808",  // INFO: the wire message sends AccountNumber '=' this value: 5569670566065209=2808; I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "189911",
      "ApprovalNumber": "LX1DQ4",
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

<details><summary>Test data - actual, step 3: TD-TC-018991.step3.totals.json (click to expand)</summary>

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
      "HardwareVersion": "2PVTD2A0",
      "SoftwareVersion": "4U5XBUDI",
      "FirmwareVersion": "K1HVWUIU",
      "SequenceNumber": "189912",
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

<details open><summary>Test data - expected, step 3: TD-TC-018991.step3.totals.json (changed lines end with //)</summary>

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
      "HardwareVersion": "2PVTD2A0",
      "SoftwareVersion": "4U5XBUDI",
      "FirmwareVersion": "K1HVWUIU",
      "SequenceNumber": "189912",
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

<a id="tc-019246"></a>

### TC-019246 (BR18_TS17_TC3) - Running total / state: Merchandise Return approved -> Totals Request

**Test name:** BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved. **What the test does:** step 1 sends `7078` (Merchandise return), expected Response Code 0/2; step 2 sends `` (?), expected Response Code 5/6/B/D/N/W.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 375](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L375) · **Every field against ATL105:** [Result_MD_Folder/TC-019246.md](Result_MD_Folder/TC-019246.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Prompt Code is not valid | Test data defect | `7078` | [TD-TC-019246.step1.return.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-019246.step1.return.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '7' = Merchandise return; Card Type '078' = see Appendix E. |
| C-04 | The test case does not state the expected Response Code | Test case issue to correct | `step 1 expected_response` = `null` | test case record [test_cases.jsonl line 375](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L375) → `step 1 expected_response` | State the expected Response Code for this transaction type (from BUYPASS or a reference run). |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-019246.step1.return.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-019246.step1.return.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=79B9C0922813B4B8, 9F36=D625, 9F37=11D589ED, 95=8000008000` | [TD-TC-019246.step1.return.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-019246.step1.return.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-05 | The device version fields of the Totals Request are generated values | Awaiting client input / run-time value | `THRCS8EH, ZRWHC61P, A5Q1XE3M` | [TD-TC-019246.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-019246.step2.totals.json#L5) → `Totals Data Segment` | Use the versions of the certified device that runs the test. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-019246.step1.return.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-019246.step1.return.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5567548092154352` | [TD-TC-019246.step1.return.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-019246.step1.return.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `28092019777368921910` | [TD-TC-019246.step1.return.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-019246.step1.return.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| S-06 | The totals do not match the transactions of the flow | To confirm with BUYPASS / SME | `count 00001, amount 00000000, grand total 00000000` | [TD-TC-019246.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-019246.step2.totals.json#L5) → `Totals Data Segment` | Confirm with BUYPASS how a negative net amount is reported in the Totals Request. |

<details><summary>Test data - actual, step 1: TD-TC-019246.step1.return.json (click to expand)</summary>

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
      "AccountNumber": "5567548092154352",
      "CardDiscretionaryBlockData": "28092019777368921910",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "192461",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601239C01209F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260879B9C0922813B4B89F2701809F3303E0F0C89F34035E03029F3501229F3602D6259F370411D589ED9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-019246.step1.return.json (changed lines end with //)</summary>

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
      "AccountNumber": "5567548092154352",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "28092019777368921910",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "192461",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601239C01209F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260879B9C0922813B4B89F2701809F3303E0F0C89F34035E03029F3501229F3602D6259F370411D589ED9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-019246.step2.totals.json (click to expand)</summary>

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
      "HardwareVersion": "THRCS8EH",
      "SoftwareVersion": "ZRWHC61P",
      "FirmwareVersion": "A5Q1XE3M",
      "SequenceNumber": "192462",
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

<details open><summary>Test data - expected, step 2: TD-TC-019246.step2.totals.json (changed lines end with //)</summary>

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
      "HardwareVersion": "THRCS8EH",
      "SoftwareVersion": "ZRWHC61P",
      "FirmwareVersion": "A5Q1XE3M",
      "SequenceNumber": "192462",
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

1. **Follow-on steps send the keyed card's expiry as MMYY instead of YYMM** - open [TC-018900](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L65) and read the test name and objective, then open [TD-TC-018900.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018900.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData`: actual `1031`; expected: `CardDiscretionaryBlockData` = `3110` - the expiry as YYMM (the original's MMYY `1031` with month and year swapped), as every follow-on transaction sends it.
2. **Other negative tests that break a second rule besides the one under test** - open [TC-018900](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L65) and read the test name and objective, then open [TD-TC-018900.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018900.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode`: actual `0078`; expected: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E.
3. **Totals Request does not match the transactions of the flow** - open [TC-018845](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L14) and read the test name and objective, then open [TD-TC-018845.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018845.step3.totals.json#L5) → `Totals Data Segment`: actual `count 00001, amount 00000000, grand total 00000000`; expected: Leave out the CC bucket and send Grand Total 00000000
4. **Negative tests whose premise is not in ATL105 - the expected decline is not justified** - open [TC-019078](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L232) and read the test name and objective, then open test case record [test_cases.jsonl line 232](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L232) → `test_objective`: actual `test_objective` = `Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 Safeway Stored Value card (transaction not supported) -> declined`; expected Response Code `1`; expected: Remove or rewrite the test around a rule ATL105 states.
5. **The Terminal Identifier is a generated placeholder, yet the test cases are marked ready** - open [TC-018900](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L65) and read the test name and objective, then open [TD-TC-018900.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018900.step1.purchase.json#L9), [TD-TC-018900.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018900.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier`: actual `JX41894821001`; expected: Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier.
6. **Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)** - open [TC-018845](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L14) and read the test name and objective, then open [TD-TC-018845.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018845.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode`: actual `0078`; expected: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E.
7. **Positive boundary test: the value is not at the documented limit or is not a valid value** - open [TC-019467](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L542) and read the test name and objective, then open [TD-TC-019467.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-019467.json#L14) → `Standard Message Data Segment → AccountNumber`: actual `5562784312368143`; expected: A valid Account Number of exactly 24 characters, or drop the test if no such value can be approved.
8. **'Different terminal' negative tests use a terminal BUYPASS does not know** - open [TC-019457](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L533) and read the test name and objective, then open [TD-TC-019457.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-019457.json#L9) → `Standard Message Data Segment → TerminalIdentifier`: actual `None`; expected: Use a second real terminal of the same merchant.
9. **EMV chip data is generated, not captured from a card or simulator** - open [TC-018833](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L2) and read the test name and objective, then open [TD-TC-018833.step1.purchase.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018833.step1.purchase.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum`: actual `2012091700000100000102171`; expected: Confirm the checksum of the host's current CA Public Key file before execution.
10. **Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value)** - open [TC-018900](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L65) and read the test name and objective, then open [TD-TC-018900.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018900.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber`: actual `5560917117356465`; expected: Client to supply the value; recalculate the segment length when it is filled in.
11. **Expiry format for stored credentials (entry mode 10) not stated** - open [TC-018932](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L95) and read the test name and objective, then open Card Discretionary Block Data (entry mode 10 steps): actual `0427`; expected: Confirm the expiry format for entry mode 10 with BUYPASS.
12. **Expected Response Code not stated for a step, or several codes accepted** - open [TC-018845](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L14) and read the test name and objective, then open test case record [test_cases.jsonl line 14](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L14) → `step 2 expected_response`: actual `step 2 expected_response` = `null`; expected: State the expected Response Code for this transaction type (from BUYPASS or a reference run).
13. **Totals Request device versions are generated placeholders** - open [TC-018845](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L14) and read the test name and objective, then open [TD-TC-018845.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018845.step3.totals.json#L5) → `Totals Data Segment`: actual `TUU38T2M, IPALWIPW, N3069P5Y`; expected: Use the versions of the certified device that runs the test.
14. **Other points to confirm** - open [TC-018977](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L138) and read the test name and objective, then open TD-TC-018977.step2.completion.json: actual `(absent)`; expected: Confirm with BUYPASS whether a completion of an EMV authorization is sent without Segment 130.
15. **Totals: Authorization Only (AO) bucket after the flow** - open [TC-018991](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L152) and read the test name and objective, then open [TD-TC-018991.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018991.step3.totals.json#L5) → `Totals Data Segment`: actual `CC  `; expected: Confirm with BUYPASS whether the AO bucket is sent after the authorization is completed.
16. **Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts** - open [TC-019246](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L375) and read the test name and objective, then open [TD-TC-019246.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-019246.step2.totals.json#L5) → `Totals Data Segment`: actual `count 00001, amount 00000000, grand total 00000000`; expected: Confirm with BUYPASS how a negative net amount is reported in the Totals Request.
17. **ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context** - open [TC-019457](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L533) and read the test name and objective, then open test case record [test_cases.jsonl line 533](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl#L533) → `spec_basis[0]`: actual `spec_basis[0]` = p.637: "Transaction The Terminal Transaction Number should be unique for each Number Original Auth (aka Estimated Auth). This field should be sent with the same value for all subsequent transactions tied to this original"; expected: Quote the text exactly as it appears on the page.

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

4 rule(s) of these segments / tables are new or updated in v2026-5 - the AI review checks each one against the test data ([ATL105_AI_Review_Worklist.md](ATL105_AI_Review_Worklist.md), part A):

- **VARINFO-RULE-196** (compendium p.263; spec pI-88) [new in v2026-5]: "Table 082 → TTN unique per Original (Estimated) Auth; identical value on all subsequent txns tied to that original until the IA series completes (new v2026-5) pI-88" - about info table I-082
- **VARINFO-RULE-167** (compendium p.262; spec pI-27) [new in v2026-5]: "Table 032 sub-table 11 → Reserved; not interpreted as Online Refund/Refund Authorization Indicator (new v2026-5) pI-27" - about info table I-032
- **ADDINFO-RULE-058** (compendium p.265; spec pK-30–pK-31) [new in v2026-5]: "Table 039 returned only when request had I-049/26; Table Length 001; value ∈ {1,2,3} (new v2026-5) pK-30–pK-31" - about info table I-049
- **ADDINFO-RULE-061** (compendium p.265; spec pK-33) [new in v2026-5]: "Table 045 Applied Special Service (length 001, numeric) returned only if I-049/27 = Y (new v2026-5) pK-33" - about info table I-049

Also new or updated, but about other card brands or networks only (not checked for a Safeway Stored Value run): CODE-RULE-063, ELEM-B-RULE-140, VARINFO-RULE-195, VARINFO-RULE-197, ADDINFO-RULE-046, ADDINFO-RULE-051, ADDINFO-RULE-060, ADDINFO-RULE-062, ADDINFO-RULE-063.

Retired in v2026-5 and never used as a basis: VARINFO-RULE-063, VARINFO-RULE-160 (Online Refund - Table 032 sub-table 11 and Appendix X are Reserved).

## AI review (Copilot) - recorded in the ATL105 knowledge base

<!-- ATL105-KB:AI-REVIEW:BEGIN -->
Run key `safeway_stored_value:main:20261130-170610-049ac3` - 25 result(s) recorded by the AI / SME review between 2026-11-30T18:10 and 2026-11-30T18:39: NEEDS_SME 8 · CONFIRMED 8 · REJECTED 7 · COMPLIANT 1 · NEW_DEFECT 1. Every rule id and quote was checked against the ATL105 v2026-5 compendium when it was recorded (`add-finding` refuses anything else); corrected results are replaced by their correction.

| # | Result id | Verdict | Test case | Defect id | Field | Observed | Expected | Compendium basis | Confidence | Rationale | By |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | `af42e9af` | **NEEDS_SME** | TC-018837 | NONE | Segment 111 -> Table 082 | `2740; awaiting_client_value` | Unique TTN per open original IA; retained across its series | VARINFO-RULE-196 | medium | Worklist main A1: Opened TD-TC-018837.json and its sidecar, which explicitly awaits a unique client/simulator transaction ID for Table 082. A single original request with a provisional value cannot establish terminal-wide uniqueness or retention across subsequent transactions of the series. | copilot |
| 2 | `94f1624d` | **COMPLIANT** | TC-018931 | NONE | Segment 111 -> Table 032 | `08001C` | Do not send or interpret sub-table 11 as a refund authorization indicator | VARINFO-RULE-167 | high | Worklist main A2: Opened TD-TC-018931.json and its sidecar; Table 032 carries sub-table(s) 08, not the reserved sub-table 11. | copilot |
| 3 | `8d21237a` | **NEEDS_SME** | TC-018931 | NONE | Request I-049/26; response K-039 | `I-049=021C; gating sub-table 26 absent; no captured response` | Check a returned Table 039 against its request gate | ADDINFO-RULE-058 | medium | Worklist main A3: Opened TD-TC-018931.json and its sidecar. The request lacks Table 049 sub-table 26, but no actual Segment 112 response is supplied; the response table's presence, value and length cannot be certified from a request. | copilot |
| 4 | `7b86b634` | **NEEDS_SME** | TC-018931 | NONE | Request I-049/27; response K-045 | `I-049=021C; gating sub-table 27 absent; no captured response` | Check a returned Table 045 against its request gate | ADDINFO-RULE-061 | medium | Worklist main A4: Opened TD-TC-018931.json and its sidecar. The request lacks Table 049 sub-table 27, but no actual Segment 112 response is supplied; the response table's presence, value and length cannot be certified from a request. | copilot |
| 5 | `107af7c5` | **CONFIRMED** | TC-018900 | D-16 (FIELD_12) | Step 2 Segment 100 -> CardDiscretionaryBlockData | `1031 (step 1 keyed MMYY 1031; Table 005=011)` | 3110 (expiry as YYMM in the follow-on) | - | medium | Worklist main C1: Opened TD-TC-018900.step1.purchase.json and TD-TC-018900.step2.reversal.json (line 15) with their sidecars. Step 2 is a follow-on of the keyed step 1 (expiry MMYY 1031) and repeats 1031, which read in the storage format YYMM is month 31 - not a valid month. The stored value card tr | copilot |
| 6 | `cda7e17c` | **REJECTED** | TC-018833 | D-09 (FIELD_78) | Segment 100 -> PromptCode -> CardType | `0078 (card type 078)` | An Appendix E-2b financial card type of the stored value card (SVC) family (078 is listed as '078 Phone Stored value'); not 020 Credit | - | high | Worklist main C2: Opened TD-TC-018833.step1.purchase.json. The validator expects card type 020 (Credit) on every request, but this is a Safeway Stored Value test and Appendix E-2b lists 078 as a financial Prompt Code card type of the stored value card (SVC) family; the 'not 020' finding is a framewo | copilot |
| 7 | `271d1290` | **CONFIRMED** | TC-018845 | D-01 (TOTALS_FLOW_MISMATCH) | Step 3 Segment 105 -> totals | `CC count 00001, amount 00000000, grand total 00000000` | bucket not sent, grand total 00000000 for this flow | CODE-RULE-052 | high | Worklist main C3: Opened all 3 requests and sidecars and recomputed the Section 9.2 effect of the financial legs (step1 type 0 purchase 1500; step2 type 8 reversal 1500): the expected card bucket is bucket not sent, grand total 00000000, but the totals request sends count 00001, amount 00000000, gra | copilot |
| 8 | `ff3c67e7` | **REJECTED** | TC-019078 | C-02 (X_NEG_PREMISE) | Test objective (negative premise) | `Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 Safeway Stored Value card (transaction not supported) -` | Keep the negative test: Mail/Phone Reversal is not a supported stored value card (SVC) transaction | - | high | Worklist main C4: Opened TD-TC-019078.json. The validator checks the premise against the credit card list of Section 10.1.2, but this is a test of Safeway Stored Value: the stored value card (SVC) list of supported transactions does not include Mail/Phone Reversal, so the negative premise is grounde | copilot |
| 9 | `09693044` | **REJECTED** | TC-018832 | D-11 (FIELD_78) | Segment 100 -> PromptCode -> CardType | `0078 (card type 078)` | An Appendix E-2b financial card type of the stored value card (SVC) family (078 is listed as '078 Phone Stored value'); not 020 Credit | - | high | Worklist main C5: Opened TD-TC-018832.json. The validator expects card type 020 (Credit) on every request, but this is a Safeway Stored Value test and Appendix E-2b lists 078 as a financial Prompt Code card type of the stored value card (SVC) family; the 'not 020' finding is a framework false positi | copilot |
| 10 | `8a100bf4` | **CONFIRMED** | TC-019467 | D-15 (X_BOUNDARY_NOT_AT_LIMIT) | Segment 100 -> AccountNumber | `5562784312368143 (16 characters)` | A valid value of exactly 24 characters | - | high | Worklist main C6: Opened TD-TC-019467.json and its sidecar. The positive boundary test claims the value is exactly at its documented maximum of 24, but the file sends 16 characters, so the boundary is not exercised; a declared stand-in must still meet the test's own format. | copilot |
| 11 | `44b84125` | **REJECTED** | TC-019457 | C-07 (X_NEG_RANDOM_TERMINAL) | Segment 100 -> TerminalIdentifier | `Segment 100 omitted; no TerminalIdentifier` | Do not infer a different generated terminal from an omitted segment | - | high | Worklist main C7: Opened TD-TC-019457.json. The negative objective (Required field Terminal Identifier omitted) does not set a different terminal; the finding's empty value comes from that design, not from an unregistered terminal. The recorded C-07 filter also treats the generated terminal as an en | copilot |
| 12 | `43675d6d` | **NEEDS_SME** | TC-018845 | C-04 (EXPECTED_RESPONSE_OPEN) | Expected Response Code | `? (FLAG)` | An operation-specific Response Code oracle | - | medium | Worklist main C8: Opened the test case definition, its request(s) and sidecar(s); the definition leaves the expected Response Code open (? (FLAG)). Keep the unresolved oracle for the SME rather than assert a code not supplied by verified evidence. Files opened: TD-TC-018845.step1.purchase.json, TD-T | copilot |
| 13 | `fea47a64` | **NEEDS_SME** | TC-018931 | S-01 (COF_EXPIRY_FORMAT) | Segment 100 -> CardDiscretionaryBlockData | `1027` | Clarify the expiry format for stored credentials | ELEM-A-RULE-036 | medium | Worklist main C9: Opened TD-TC-018931.json. The opened request uses stored-credential entry mode 10, not manual entry. The cited MMYY rule is conditional on manually keyed cards and cannot decide the stored-credential layout. | copilot |
| 14 | `02a6d92c` | **NEEDS_SME** | TC-018977 | S-05 (EMV_COMPLETION_NO_CHIP_DATA) | Step 2 -> Segment 130 | `(absent)` | BUYPASS-confirmed chip-data requirements for this EMV completion | - | medium | Worklist main C10: Opened the original EMV request, the completion and their sidecars. The completion carries no chip-data segment; the worklist supplies no compendium basis that decides this completion-specific requirement. Files opened: TD-TC-018977.step1.auth-only.json, TD-TC-018977.step2.complet | copilot |
| 15 | `f07dd3ac` | **NEEDS_SME** | TC-018991 | S-02 (TOTALS_AO_BUCKET) | Segment 105 -> AO bucket | `CC  ` | Clarify the AO bucket treatment after the flow | CODE-RULE-053 | medium | Worklist main C11: Opened the flow and its sidecars. The grand-total exclusion of AO is stated, but the rules read do not settle a separate AO bucket after this flow; the arithmetic finding of the same flow is reviewed separately and is not extended to this point. Files opened: TD-TC-018991.step1.au | copilot |
| 16 | `0d64090a` | **NEEDS_SME** | TC-019246 | S-06 (TOTALS_NEGATIVE_NET) | Segment 105 -> totals | `count 00001, amount 00000000, grand total 00000000` | BUYPASS-confirmed encoding of a negative amount after the return | CODE-RULE-052 | medium | Worklist main C12: Opened both requests and sidecars. The return reduces the dollar total, but no signed representation of a negative amount is established and the sidecar awaits the device totals. Files opened: TD-TC-019246.step1.return.json, TD-TC-019246.step2.totals.json. | copilot |
| 17 | `a9b5e3f2` | **CONFIRMED** | TC-018832 | I-12 (KB_DECLARED_STAND_IN) | Standard Message Data Segment -> AccountNumber | `5533154423091024` | Replace with the client value declared by the matching sidecar | - | high | Worklist main E1: Opened TD-TC-018832.json (line 14) and its test_data_meta sidecar; valueSubstitutions declares this exact wireKey and sentValue as awaiting_client_value. The comparison-only finding is awaiting input, not a test-data defect; unrelated format/content findings are not rejected. | copilot |
| 18 | `2781428b` | **CONFIRMED** | TC-018833 | I-12 (KB_DECLARED_STAND_IN) | Standard Message Data Segment -> AccountNumber | `5560892272868853` | Replace with the client value declared by the matching sidecar | - | high | Worklist main E2: Opened TD-TC-018833.step1.purchase.json (line 14) and its test_data_meta sidecar; valueSubstitutions declares this exact wireKey and sentValue as awaiting_client_value. The comparison-only finding is awaiting input, not a test-data defect; unrelated format/content findings are not  | copilot |
| 19 | `fe7c90b9` | **CONFIRMED** | TC-018900 | D-16 (FIELD_12) | Step 2 Segment 100 -> CardDiscretionaryBlockData | `1031 (step 1 keyed MMYY 1031; Table 005=011)` | 3110 (expiry as YYMM in the follow-on) | - | medium | Worklist main E3: Opened TD-TC-018900.step1.purchase.json and TD-TC-018900.step2.reversal.json (line 15) with their sidecars. Step 2 is a follow-on of the keyed step 1 (expiry MMYY 1031) and repeats 1031, which read in the storage format YYMM is month 31 - not a valid month. The stored value card tr | copilot |
| 20 | `829d56cc` | **CONFIRMED** | TC-019467 | D-15 (X_BOUNDARY_NOT_AT_LIMIT) | Segment 100 -> AccountNumber | `5562784312368143 (16 characters)` | A valid value of exactly 24 characters | - | high | Worklist main E4: Opened TD-TC-019467.json and its sidecar. The positive boundary test claims the value is exactly at its documented maximum of 24, but the file sends 16 characters, so the boundary is not exercised; a declared stand-in must still meet the test's own format. | copilot |
| 21 | `ed51b8d9` | **REJECTED** | TC-018932 | D-09 (COF_INDICATORS_MISSING) | Step 1 Segment 111 -> Table 056 sub-table 09 | `Table 005=101, 032=08001C, 049=021C; Table 056 not sent` | No Table 056 sub-table 09 for a Safeway Stored Value card; the COF indicators 032/08 and 049/02 are sent | - | high | Additional review of easy-read card P3 (COF_INDICATORS_MISSING, not in the worklist): opened TD-TC-018932.step1.purchase.json and its sidecar. The subsequent credential-on-file request already sends Table 032/08=C and Table 049/02=C. The only item the validator misses is Table 056 sub-table 09, the  | copilot |
| 22 | `7346a377` | **CONFIRMED** | TC-019457 | D-09 (TABLE_030_MISSING) | Step 1 Segment 111 -> Table 030 | `tables sent: 005, 031` | Table 030 (10 characters) for the certified terminal | VARINFO-RULE-044 | high | Additional review of easy-read card P4 (TABLE_030_MISSING, not in the worklist): opened TD-TC-019457.json and its sidecar. The step is a credential-on-file transaction (entry mode 10) and sends no Table 030; the negative objective ('Required field Terminal Identifier omitted') targets another rule,  | copilot |
| 23 | `0d3b7726` | **REJECTED** | TC-018931 | D-11 (COF_INDICATORS_MISSING) | Step 1 Segment 111 -> Table 056 sub-table 09 | `Table 005=101, 032=08001C, 049=021C; Table 056 not sent` | No Table 056 sub-table 09 for a Safeway Stored Value card; the COF indicators 032/08 and 049/02 are sent | - | high | Additional review of easy-read card P9 (COF_INDICATORS_MISSING, not in the worklist): opened TD-TC-018931.json and its sidecar. The subsequent credential-on-file request already sends Table 032/08=C and Table 049/02=C. The only item the validator misses is Table 056 sub-table 09, the MasterCard MIT/ | copilot |
| 24 | `b1b1d92b` | **REJECTED** | TC-018992 | D-11 (FIELD_105_13) | Step 2 Segment 105 -> CardLabel | `'AO'` | 'AO' (Section 9.2 category of this flow), as sent | - | high | Additional review of easy-read card P10 (FIELD_105_13, not in the worklist): opened TD-TC-018992.step1.auth-only.json, TD-TC-018992.step2.totals.json. The totals request (line 20) uses the 'AO' category and every financial step is an Authorization Only, which Section 9.2 groups under 'AO'. The valid | copilot |
| 25 | `02a4012a` | **NEW_DEFECT** | TC-018845 | NEW | Step 3 Segment 105 -> CardLabel | `'CC  '` | 'SV2 ' for the Safeway Stored Value transactions of this flow | - | high | Additional review (not in the worklist; corrects the earlier result, which was recorded under the validator id D-11 and so also labelled the unrelated D-11 findings of this test case): opened TD-TC-018845.step1.purchase.json, TD-TC-018845.step2.reversal.json, TD-TC-018845.step3.totals.json. The fina | copilot |

Quoted compendium text (word for word, with the source it was verified in):

- **VARINFO-RULE-196** (compendium p.263; spec pI-88) [result 1]: "TTN unique per Original (Estimated) Auth; identical value on all subsequent txns tied to that original until the IA series completes"
- **VARINFO-RULE-167** (compendium p.262; spec pI-27) [result 2]: "Table 032 sub-table 11 → Reserved"
- **ADDINFO-RULE-058** (compendium p.265; spec pK-30–pK-31) [result 3]: "Table 039 returned only when request had I-049/26"
- **ADDINFO-RULE-061** (compendium p.265; spec pK-33) [result 4]: "Table 045 Applied Special Service (length 001, numeric) returned only if I-049/27 = Y"
- **ATL105 2026-3, PDF p.129** [result 5]: "followed by the 4-digit expiration date (Storage format:  YYMM)"
- **compendium p.275** [result 6]: "078 Phone Stored value"
- **CODE-RULE-052** (compendium p.292; spec p9-8) [result 7]: "Local totals: Purchase +count/+amount; Reversal −count/−amount; Merchandise Return +count/−amount"
- **ATL105 2026-3, PDF p.126** [result 8]: "The following point-of-sale transactions are supported for SVC processing:"
- **compendium p.275** [result 9]: "078 Phone Stored value"
- **ELEM-A-RULE-036** (compendium p.80; spec p13-32) [result 13]: "Manually keyed card → expiration date MMYY in No. 12"
- **CODE-RULE-053** (compendium p.292; spec p9-8) [result 15]: "Grand total excludes AO, SV1, SV3, SV4, HD"
- **CODE-RULE-052** (compendium p.292; spec p9-8) [result 16]: "Merchandise Return +count/−amount"
- **ATL105 2026-3, PDF p.129** [result 19]: "followed by the 4-digit expiration date (Storage format:  YYMM)"
- **ATL105 2026-3, PDF p.142** [result 21]: "used to indicate category and subcategory data for Cardholder initiated transaction (CIT) and Merchant initiated transactions (MIT) for MasterCard card type"
- **VARINFO-RULE-044** (compendium p.258; spec pI-19) [result 22]: "EMV, internet (mCommerce, eCommerce, In-App) or COF txn → Table 030 present, 10 chars"
- **ATL105 2026-3, PDF p.142** [result 23]: "used to indicate category and subcategory data for Cardholder initiated transaction (CIT) and Merchant initiated transactions (MIT) for MasterCard card type"
- **ATL105 2026-3, PDF p.69** [result 24]: "AO Authorization only"
- **ATL105 2026-3, PDF p.69** [result 25]: "SV2 Stored value card (POS/CAT)—Purchase/Capture; Merchandise Return"
<!-- ATL105-KB:AI-REVIEW:END -->

<a id="appendix"></a>

## Appendix - run files checked, documents and how this sheet was produced

The run's `MANIFEST.json` lists 1,882 files with their SHA-256; 1,882 of them are in the folder. Files these test cases use:

| File | SHA-256 | Same as MANIFEST.json |
|---|---|---|
| [test_cases/test_cases.jsonl](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_cases/test_cases.jsonl) | `16d7d9425b69aebf…` | yes |
| [test_data/TD-TC-018900.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018900.step1.purchase.json) | `c60972f9acb59af3…` | yes |
| [test_data/TD-TC-018900.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018900.step2.reversal.json) | `b1cc789a9c1d666f…` | yes |
| [test_data/TD-TC-018916.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018916.step1.purchase.json) | `c739d761e668c945…` | yes |
| [test_data/TD-TC-018916.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018916.step2.reversal.json) | `4d178629ff4a7170…` | yes |
| [test_data/TD-TC-018833.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018833.step1.purchase.json) | `eade777c93f7e572…` | yes |
| [test_data/TD-TC-018833.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018833.step2.reversal.json) | `dc7a2107615ac98b…` | yes |
| [test_data/TD-TC-018932.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018932.step1.purchase.json) | `4a7fe221ea9024ad…` | yes |
| [test_data/TD-TC-018932.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018932.step2.reversal.json) | `a3f8eb299ffbd86a…` | yes |
| [test_data/TD-TC-019457.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-019457.json) | `dbd0d24ec28f3a86…` | yes |
| [test_data/TD-TC-019466.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-019466.json) | `15263649de17ef3c…` | yes |
| [test_data/TD-TC-018845.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018845.step1.purchase.json) | `c287380879b2a1fd…` | yes |
| [test_data/TD-TC-018845.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018845.step2.reversal.json) | `82c9ba5a5dee0b5a…` | yes |
| [test_data/TD-TC-018845.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018845.step3.totals.json) | `1a2cc16648012408…` | yes |
| [test_data/TD-TC-018862.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018862.step1.purchase.json) | `1b491e8bb04129a6…` | yes |
| [test_data/TD-TC-018862.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018862.step2.reversal.json) | `75040e9187e1db15…` | yes |
| [test_data/TD-TC-018862.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018862.step3.totals.json) | `cc39de8189fae51b…` | yes |
| [test_data/TD-TC-019078.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-019078.json) | `ac1280ab5caf4102…` | yes |
| [test_data/TD-TC-018832.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018832.json) | `e68e306e9846f321…` | yes |
| [test_data/TD-TC-018931.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018931.json) | `1c43303cf6fd5475…` | yes |
| [test_data/TD-TC-018992.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018992.step1.auth-only.json) | `3b35bc2987b3ca05…` | yes |
| [test_data/TD-TC-018992.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018992.step2.totals.json) | `4bd3fec8018fe42d…` | yes |
| [test_data/TD-TC-019467.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-019467.json) | `74f4e4140ce5c345…` | yes |
| [test_data/TD-TC-018977.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018977.step1.auth-only.json) | `f02f38f982063db6…` | yes |
| [test_data/TD-TC-018977.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018977.step2.completion.json) | `60ab9189bcc3c5d4…` | yes |
| [test_data/TD-TC-018991.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018991.step1.auth-only.json) | `32d29c3c426499fb…` | yes |
| [test_data/TD-TC-018991.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018991.step2.completion.json) | `fa01de00ea899315…` | yes |
| [test_data/TD-TC-018991.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-018991.step3.totals.json) | `67b5aee7a4ef8746…` | yes |
| [test_data/TD-TC-019246.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-019246.step1.return.json) | `8e738947a2041beb…` | yes |
| [test_data/TD-TC-019246.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/safeway_stored_value/test_data/TD-TC-019246.step2.totals.json) | `bf6bdd91a42af566…` | yes |

The other 876 test data files of the run were read as well, for the checks across test cases (Sequence Number per terminal, identical requests).

| Document | What it is |
|---|---|
| [Result_MD_Folder/ATL105-TD-Validation-Summary.md](Result_MD_Folder/ATL105-TD-Validation-Summary.md) | Summary: every finding with the ATL105 section, PDF page, printed page and exact text, how to check it by hand and the fix |
| [Result_MD_Folder/TC-018900.md](Result_MD_Folder/TC-018900.md) | BR18_TS5_TC2: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-018916.md](Result_MD_Folder/TC-018916.md) | BR18_TS6_TC2: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-018833.md](Result_MD_Folder/TC-018833.md) | BR18_TS1_TC3: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-018932.md](Result_MD_Folder/TC-018932.md) | BR18_TS7_TC2: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-019457.md](Result_MD_Folder/TC-019457.md) | BR18_TS61_TC1: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-019466.md](Result_MD_Folder/TC-019466.md) | BR18_TS26_TC1: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-018845.md](Result_MD_Folder/TC-018845.md) | BR18_TS1_TC15: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-018862.md](Result_MD_Folder/TC-018862.md) | BR18_TS2_TC16: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-019078.md](Result_MD_Folder/TC-019078.md) | BR18_TS11_TC34: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-018832.md](Result_MD_Folder/TC-018832.md) | BR18_TS1_TC2: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-018931.md](Result_MD_Folder/TC-018931.md) | BR18_TS7_TC1: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-018992.md](Result_MD_Folder/TC-018992.md) | BR18_TS9_TC31: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-019467.md](Result_MD_Folder/TC-019467.md) | BR18_TS2_TC1: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-018977.md](Result_MD_Folder/TC-018977.md) | BR18_TS9_TC16: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-018991.md](Result_MD_Folder/TC-018991.md) | BR18_TS9_TC30: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-019246.md](Result_MD_Folder/TC-019246.md) | BR18_TS17_TC3: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Manual Validation/TC-018900-Manual-Validation.md](Manual%20Validation/TC-018900-Manual-Validation.md) | BR18_TS5_TC2: step-by-step manual validation guide with the ATL105 extracts |
| [Manual Validation/TC-018916-Manual-Validation.md](Manual%20Validation/TC-018916-Manual-Validation.md) | BR18_TS6_TC2: step-by-step manual validation guide with the ATL105 extracts |
| [Manual Validation/TC-018833-Manual-Validation.md](Manual%20Validation/TC-018833-Manual-Validation.md) | BR18_TS1_TC3: step-by-step manual validation guide with the ATL105 extracts |
| [Manual Validation/TC-018932-Manual-Validation.md](Manual%20Validation/TC-018932-Manual-Validation.md) | BR18_TS7_TC2: step-by-step manual validation guide with the ATL105 extracts |
| [Manual Validation/TC-019457-Manual-Validation.md](Manual%20Validation/TC-019457-Manual-Validation.md) | BR18_TS61_TC1: step-by-step manual validation guide with the ATL105 extracts |

Produced with (from `core-auth-ai-validation-framework/regression-artifact-validator`): `python knowledge_base/atl105_kb.py validate-run --run C:\Users\F5QGZOJ\Downloads\65_BR_dump_27_11\safeway_stored_value --out "C:\Users\F5QGZOJ\OneDrive - Fiserv Corp\Desktop\TestAISol\core-auth-ai-validation-framework\regression-artifact-validator\65_BR_dump_27_11_output\safeway_stored_value" --label 65BR-27-11 --compare-to mastercard_Credit_27_11_24:main:20261127-171107-62a3bc`. The validator ran on all 542 test cases of the run; this sheet covers the test cases above.

