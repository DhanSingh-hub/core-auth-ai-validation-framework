# Bank of America/Deluxe EBT run 65BR-27-11: defect demo sheet for the BA review

> <!-- ATL105-KB:EASY-READ --> **Easier to read:** [Bank_of_America_Deluxe_EBT_Defect_Sheet_Easy_Read.md](Bank_of_America_Deluxe_EBT_Defect_Sheet_Easy_Read.md) lists only the defects, each with one example test case - test data, where the issue is, actual and expected value, what is wrong, and the ATL105 2026-3 PDF page to check it by hand. This sheet keeps the full technical detail.

## Purpose and scope

This sheet validates the AI-generated run `bank_of_america_deluxe_ebt` (main run, 365 test cases) with the ATL105 validator and the ATL105 v2026-5 knowledge base. It shows what changed since the previous recorded run, every defect the validator finds with all affected test cases, and the actual and expected test data of representative test cases. Every finding was produced by the ATL105 validator from the test case definitions and their test data files, every ATL105 text quoted here was found word for word on its PDF page, and every compendium rule cited was checked against the knowledge base.

| Item | Value |
|---|---|
| Run | [bank_of_america_deluxe_ebt](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/) - MasterCard Credit run of 27 Nov 2026, build `atl105-full-generated-980e0013ed` (only this run was used; its files were checked against the run's own MANIFEST.json - see the appendix) |
| Specification | BUYPASS Platform ATL105 Message Format Specifications, release 2026-4 (October 09, 2026) - the attached `BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-4 (1).pdf` |
| Test cases | [TC-035323](#tc-035323), [TC-035356](#tc-035356), [TC-035178](#tc-035178), [TC-035389](#tc-035389), [TC-035449](#tc-035449), [TC-035458](#tc-035458), [TC-035276](#tc-035276), [TC-035575](#tc-035575), [TC-035166](#tc-035166), [TC-035194](#tc-035194), [TC-035277](#tc-035277), [TC-035378](#tc-035378), [TC-035179](#tc-035179), [TC-035450](#tc-035450) |
| AI result | FAIL 14 |
| Readiness | 14 `pending_sme` |

- **TC** = test case: what the test says it will exercise (`test_cases.jsonl`, one test case per line).
- **TD** = test data: the request prepared for transmission to the host (`test_data/TD-TC-....json`).
- **DS** = data segment (Segment 100, 111, ...); **on the wire** = actually included in the transmitted request.
- **Element** = ATL105 data element (Chapter 13); **Table** = Variable Information table in Segment 111 (Appendix I).
- **FAIL** = must be fixed; **BLOCKED** = cannot run until a client or run-time value is supplied; **REVIEW** = to correct or to confirm with BUYPASS.

These are composition defects in the delivered test cases and test data, found by reading them against ATL105 - not observed production failures. No host transactions were executed for this review.

## What changed since the 27-11 run

The same validator (same ATL105 rules) was run on the 27-11 run (`mastercard_Credit_27_11_24`, 839 test cases, 1,440 test data files: FAIL 34 · BLOCKED 804 · REVIEW 1) and on this run (365 test cases, 589 test data files: FAIL 363 · BLOCKED 1 · REVIEW 1), so the counts below can be compared. Both runs are recorded in the ATL105 knowledge base (run keys `mastercard_Credit_27_11_24:main:20261127-171107-62a3bc` and `bank_of_america_deluxe_ebt:main:20261130-174119-c36584`). A regenerated run changes test case ids, names and scenario numbers, so the defects are compared by kind.

### Defects the BA logged in earlier runs

| Logged defect | Defect id | What this run does | Status |
|---|---|---|---|
| BA review 19-11-2026 (GST) - Tax Type 1 = GST claimed but not sent (logged on the 16-11 run; still open in the 20-11 run, now on Purchase/Capture) | C-10 | no C-10 for 'Tax Type 1 = GST' in this run | **Not found in this run** - confirm it is fixed |
| BA review 16/19-11-2026 (Table 048 not sent, AI-team register N17-01) - Table 048 MasterCard Authentication Data claimed but not sent; fixed in the 20-11 run (now sent) | C-10 | no C-10 for 'Table 048' in this run | **Not found in this run** - confirm it is fixed |
| BA review 16/19-11-2026 (Table 048) - now sent, scope to confirm - Table 048 is now sent, but on POS purchases; ATL105 applies it to e-commerce 3-D Secure - confirm with BUYPASS | C-12 | no C-12 in this run | **Not found in this run** - confirm it is fixed |
| BA review 19-11-2026 (AVS Table 003 missing) - AVS information expected but no Table 003 sent; fixed in the 20-11 run (Table 003 waits for the client's AVS card data) | C-11 | no C-11 in this run | **Not found in this run** - confirm it is fixed |
| AI-team register N17-03 (Approval Number on an original Authorization Only) - Approval Number sent on an original Authorization Only; fixed in the 20-11 run | D-02 | no D-02 in this run | **Not found in this run** - confirm it is fixed |
| BA review 19-11-2026 (Segment 108) - Negative test premise not in ATL105 (Segment 108 left out although not required, TC-038607); that test is gone in 20-11, the defect type remains | C-02 | 2 test case(s) still have C-02 | **Still open** |
| BA review 19-11-2026 (AVS Table 003 missing) - fixed: Table 003 now waits for client data - AVS tests now carry Table 003 in Segment 111 with the client's AVS data still to supply; the tests are correctly not ready | I-03 | no I-03 for 'Table 003' in this run | **Not found in this run** - confirm it is fixed |

### Every defect kind - 27-11 run against this run (test cases with the finding)

| Id | Defect | Kind | 27-11 (839 TCs) | this run (365 TCs) | Change |
|---|---|---|---:|---:|---|
| D-01 | Totals Request: card bucket count/amount does not match the transactions of the flow | Test data defect | 28 | 8 | fewer |
| D-09 | A negative test breaks more than the one rule it is meant to break | Test data defect | 3 | 88 | more |
| D-11 | Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator) | Test data defect | 11 | 275 | more |
| D-13 | Card read from the chip / stripe, but Card Discretionary Block Data holds only an MMYY expiry instead of the Track 2 data after the '=' | Test data defect | 4 | 0 | **fixed** |
| D-16 | Follow-on step sends the keyed card's MMYY expiry instead of YYMM | Test data defect | 0 | 53 | **new** |
| C-02 | Negative test premise contradicts ATL105 (the rule it claims to break does not exist) | Test case defect | 0 | 2 | **new** |
| C-04 | Expected Response Code not stated for a step, or several codes accepted | Test case issue to correct | 299 | 150 | fewer |
| Q-02 | Quote is on a different page than cited | Citation issue | 1 | 0 | **fixed** |
| Q-03 | Quote is not word-for-word | Citation issue | 44 | 33 | fewer |
| Q-04 | Citation or device checkpoint from an unrelated section or document | Citation issue | 51 | 1 | fewer |
| I-01 | Terminal Identifier is a generated placeholder | Awaiting client input / run-time value | 838 | 364 | fewer |
| I-04 | EMV chip data is generated, not from a card / simulator | Awaiting client input / run-time value | 243 | 113 | fewer |
| I-05 | Totals Request device versions are generated placeholders | Awaiting client input / run-time value | 74 | 40 | fewer |
| I-12 | Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value) | Awaiting client input / run-time value | 102 | 364 | more |
| C-07 | 'Different terminal' negative uses a generated terminal that is not set up at BUYPASS | To confirm with BUYPASS / SME | 49 | 26 | fewer |
| S-01 | Expiry format for stored credentials (entry mode 10) not stated | To confirm with BUYPASS / SME | 95 | 37 | fewer |
| S-02 | Totals: Authorization Only (AO) bucket after the flow | To confirm with BUYPASS / SME | 10 | 0 | **fixed** |
| S-05 | Other points to confirm | To confirm with BUYPASS / SME | 86 | 0 | **fixed** |
| S-06 | Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts | To confirm with BUYPASS / SME | 8 | 8 | same |

New in this run: **C-02**, **D-16**. Gone: D-13, Q-02, S-02, S-05.

### Declared stand-in values

This run declares its run-time links and client values in `test_data_meta/<file>.meta.json` (`valueSubstitutions`), as its DELIVERY_CONTRACT.md describes: the test data carries a format-valid stand-in and the sidecar names what replaces it. 1,458 findings of checks that only compare the declared stand-in with the test case's placeholder (or with the original step) are reported as I-11 (run-time link) or I-12 (client value) - awaiting values, not defects (decision recorded in the knowledge base); each keeps the validator's own text. 67 findings on declared fields are kept as they are, because their check (format, presence, structure or test design) does not depend on the substituted value. The AI review checks one example of each kind ([ATL105_AI_Review_Worklist.md](ATL105_AI_Review_Worklist.md), part E).

| Validator finding | Rule | Declared as | Reported as | Findings |
|---|---|---|---|---:|
| D-06 | `X_TD_DIFFERS_FROM_TC` | awaiting_client_value | I-12 | 988 |
| D-09 | `X_TD_DIFFERS_FROM_TC` | awaiting_client_value | I-12 | 470 |
| D-16 | `FIELD_12` | awaiting_client_value | D-16 (kept) | 67 |

## Defects in this sheet

**In the run** = test cases of the whole run (365) with the defect; **shown** = test cases of this sheet. Each defect section lists every affected test case of the run.

| Defect | In the run | Shown | Kind | Defect id | Priority |
|---|---:|---:|---|---|---|
| [1. Follow-on steps send the keyed card's expiry as MMYY instead of YYMM](#d1) | 53 | 3 | Test data defect | D-16 (new in this run (0 test cases in 27-11)) | High |
| [2. Other negative tests that break a second rule besides the one under test](#d2) | 88 | 7 | Test data defect | D-09 (also in 27-11 (3 test cases)) | High |
| [3. Totals Request does not match the transactions of the flow](#d3) | 8 | 2 | Test data defect | D-01 (also in 27-11 (28 test cases)) | High |
| [4. Negative tests whose premise is not in ATL105 - the expected decline is not justified](#d4) | 2 | 2 | Test case defect | C-02 (BA review 19-11-2026 (Segment 108); new in this run (0 test cases in 27-11)) | High |
| [5. The Terminal Identifier is a generated placeholder, yet the test cases are marked ready](#d5) | 364 | 14 | Awaiting client input / run-time value | I-01 (also in 27-11 (838 test cases)) | High |
| [6. Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)](#d6) | 275 | 7 | Test data defect | D-11 (also in 27-11 (11 test cases)) | High |
| [7. 'Different terminal' negative tests use a terminal BUYPASS does not know](#d7) | 26 | 1 | To confirm with BUYPASS / SME | C-07 (also in 27-11 (49 test cases)) | Medium |
| [8. EMV chip data is generated, not captured from a card or simulator](#d8) | 113 | 8 | Awaiting client input / run-time value | I-04 (also in 27-11 (243 test cases)) | Medium |
| [9. Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value)](#d9) | 364 | 14 | Awaiting client input / run-time value | I-12 (also in 27-11 (102 test cases)) | Medium |
| [10. Expiry format for stored credentials (entry mode 10) not stated](#d10) | 37 | 2 | To confirm with BUYPASS / SME | S-01 (also in 27-11 (95 test cases)) | Medium |
| [11. Expected Response Code not stated for a step, or several codes accepted](#d11) | 150 | 4 | Test case issue to correct | C-04 (also in 27-11 (299 test cases)) | Medium |
| [12. Totals Request device versions are generated placeholders](#d12) | 40 | 4 | Awaiting client input / run-time value | I-05 (also in 27-11 (74 test cases)) | Medium |
| [13. Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts](#d13) | 8 | 1 | To confirm with BUYPASS / SME | S-06 (also in 27-11 (8 test cases)) | Medium |
| [14. ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context](#d14) | 34 | 1 | Citation issue | Q-03 (also in 27-11 (95 test cases)) | Low |

<a id="d1"></a>

## Defect 1: Follow-on steps send the keyed card's expiry as MMYY instead of YYMM

**Priority:** High · **Kind:** Test data defect · **Test cases:** 3 shown (53 in the run) · **Defect id:** D-16 (new in this run (0 test cases in 27-11))

<details><summary>All 53 test cases of the run with this defect (click to expand)</summary>

[TC-035323](#tc-035323), [TC-035324](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L143), [TC-035325](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L144), [TC-035326](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L145), [TC-035331](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L149), [TC-035332](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L150), [TC-035333](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L151), [TC-035334](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L152), [TC-035335](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L153), [TC-035336](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L154), [TC-035337](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L155), [TC-035338](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L156), [TC-035356](#tc-035356), [TC-035357](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L170), [TC-035358](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L171), [TC-035359](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L172), [TC-035364](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L176), [TC-035365](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L177), [TC-035366](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L178), [TC-035367](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L179), [TC-035368](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L180), [TC-035369](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L181), [TC-035370](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L182), [TC-035371](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L183), [TC-035389](#tc-035389), [TC-035390](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L197), [TC-035391](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L198), [TC-035392](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L199), [TC-035396](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L203), [TC-035397](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L204), [TC-035398](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L205), [TC-035399](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L206), [TC-035400](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L207), [TC-035401](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L208), [TC-035402](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L209), [TC-035403](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L210), [TC-035480](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L274), [TC-035481](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L275), [TC-035482](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L276), [TC-035483](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L277), [TC-035484](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L278), [TC-035488](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L281), [TC-035489](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L282), [TC-035490](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L283), [TC-035491](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L284), [TC-035492](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L285), [TC-035496](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L288), [TC-035497](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L289), [TC-035498](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L290), [TC-035499](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L291), [TC-035500](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L292), [TC-035555](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L337), [TC-035557](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L339)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-035323](#tc-035323) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L142)) | `pending_sme` | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-035323.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035323.step1.purchase.json), [TD-TC-035323.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035323.step2.reversal.json) |
| [TC-035356](#tc-035356) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L169)) | `pending_sme` | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-035356.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035356.step1.purchase.json), [TD-TC-035356.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035356.step2.reversal.json) |
| [TC-035389](#tc-035389) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L196)) | `pending_sme` | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-035389.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035389.step1.purchase.json), [TD-TC-035389.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035389.step2.reversal.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-035323 | 2 | [TD-TC-035323.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035323.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `0928` | Card Discretionary Block Data is not valid |
| TC-035356 | 2 | [TD-TC-035356.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035356.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `1230` | Card Discretionary Block Data is not valid |
| TC-035389 | 2 | [TD-TC-035389.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035389.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `0632` | Card Discretionary Block Data is not valid |

### Expected behavior

- `CardDiscretionaryBlockData` = `2809` - the expiry as YYMM (the original's MMYY `0928` with month and year swapped), as every follow-on transaction sends it.

### Why this is a defect

- Note: test_data_meta/TD-TC-035323.step2.reversal.meta.json declares CardDiscretionaryBlockData as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '0928' (September 2028). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '2809'; the file repeats '0928', which read as YYMM is month '28' - not a valid month.
- Note: test_data_meta/TD-TC-035356.step2.reversal.meta.json declares CardDiscretionaryBlockData as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '1230' (December 2030). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '3012'; the file repeats '1230', which read as YYMM is month '30' - not a valid month.
- Note: test_data_meta/TD-TC-035389.step2.reversal.meta.json declares CardDiscretionaryBlockData as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '0632' (June 2032). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '3206'; the file repeats '0632', which read as YYMM is month '32' - not a valid month.

**BA explanation:** "A reversal, time-out reversal, cancellation or void is built from the card data stored with the original transaction, and ATL105 sends that card data as Account Number = YYMM. These follow-on steps copy the keyed MMYY expiry of the original (for example 0131 = January 2031), which read as YYMM is month 31. The follow-on can be rejected or not matched for a reason the test does not intend."

### Acceptance criteria

- Every follow-on step of a keyed original (Table 005 entry mode 01) sends the expiry as YYMM: month and year of the original's MMYY swapped (0131 -> 3101).
- The Segment 100 length does not change (4 characters either way).
- A regression check compares the follow-on expiry with the original's MMYY.

**Specification reference (ATL105, word for word):**

- Section 10.1.8.2 Track Support Requirements, PDF p.94 (printed 10-15): "The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date (Storage format – YYMM)." ([ATL105 text line 4564](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L4564))
- Section 10.1.1.2 Track Support, PDF p.81 (printed 10-2): "All follow-up transactions should use truncated Track 2 or truncated Track 2 facsimile." ([ATL105 text line 4062](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L4062))

**Test data excerpt - [TC-035323](#tc-035323), step 2, `TD-TC-035323.step2.reversal.json` (selected fields, actual then expected):**

```jsonc
// actual - line 15
"CardDiscretionaryBlockData": "0928",
// expected
"CardDiscretionaryBlockData": "2809",  // INFO: the wire message sends AccountNumber '=' this value: 5560910391128189=0928; D-16: expiry as YYMM - the original's MMYY 0928 with month and year swapped (follow-on transaction, Section 10.1.8.2); I-12: Client to supply the value; recalculate the segment length when it is filled in.
```

<a id="d2"></a>

## Defect 2: Other negative tests that break a second rule besides the one under test

**Priority:** High · **Kind:** Test data defect · **Test cases:** 7 shown (88 in the run) · **Defect id:** D-09 (also in 27-11 (3 test cases))

<details><summary>All 88 test cases of the run with this defect (click to expand)</summary>

[TC-035178](#tc-035178), [TC-035179](#tc-035179), [TC-035180](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L15), [TC-035181](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L16), [TC-035188](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L23), [TC-035189](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L24), [TC-035215](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L49), [TC-035216](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L50), [TC-035217](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L51), [TC-035218](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L52), [TC-035226](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L60), [TC-035227](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L61), [TC-035251](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L82), [TC-035252](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L83), [TC-035253](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L84), [TC-035254](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L85), [TC-035261](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L91), [TC-035262](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L92), [TC-035276](#tc-035276), [TC-035290](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L115), [TC-035291](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L116), [TC-035292](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L117), [TC-035293](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L118), [TC-035300](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L124), [TC-035301](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L125), [TC-035323](#tc-035323), [TC-035324](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L143), [TC-035325](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L144), [TC-035326](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L145), [TC-035333](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L151), [TC-035334](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L152), [TC-035356](#tc-035356), [TC-035357](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L170), [TC-035358](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L171), [TC-035359](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L172), [TC-035366](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L178), [TC-035367](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L179), [TC-035389](#tc-035389), [TC-035390](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L197), [TC-035391](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L198), [TC-035392](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L199), [TC-035398](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L205), [TC-035399](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L206), [TC-035422](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L224), [TC-035423](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L225), [TC-035424](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L226), [TC-035425](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L227), [TC-035432](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L233), [TC-035433](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L234), [TC-035445](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L243), [TC-035446](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L244), [TC-035448](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L246), [TC-035454](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L251), [TC-035455](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L252), [TC-035457](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L254), [TC-035464](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L260), [TC-035465](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L261), [TC-035467](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L263), [TC-035472](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L267), [TC-035473](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L268), [TC-035475](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L270), [TC-035480](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L274), [TC-035481](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L275), [TC-035483](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L277), [TC-035488](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L281), [TC-035489](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L282), [TC-035491](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L284), [TC-035496](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L288), [TC-035497](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L289), [TC-035499](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L291), [TC-035504](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L295), [TC-035505](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L296), [TC-035507](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L298), [TC-035545](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L327), [TC-035548](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L330), [TC-035551](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L333), [TC-035553](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L335), [TC-035555](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L337), [TC-035557](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L339), [TC-035559](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L341), [TC-035574](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L356), [TC-035575](#tc-035575), [TC-035576](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L358), [TC-035577](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L359), [TC-035578](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L360), [TC-035579](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L361), [TC-035580](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L362), [TC-035585](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L365)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-035323](#tc-035323) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L142)) | `pending_sme` | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-035323.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035323.step1.purchase.json), [TD-TC-035323.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035323.step2.reversal.json) |
| [TC-035356](#tc-035356) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L169)) | `pending_sme` | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-035356.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035356.step1.purchase.json), [TD-TC-035356.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035356.step2.reversal.json) |
| [TC-035178](#tc-035178) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L13)) | `pending_sme` | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-035178.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035178.step1.purchase.json), [TD-TC-035178.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035178.step2.reversal.json) |
| [TC-035389](#tc-035389) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L196)) | `pending_sme` | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-035389.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035389.step1.purchase.json), [TD-TC-035389.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035389.step2.reversal.json) |
| [TC-035276](#tc-035276) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L103)) | `pending_sme` | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm) | Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 Bank of America/Deluxe EBT card (transaction not supported) -> declined | [TD-TC-035276.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035276.json) |
| [TC-035575](#tc-035575) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L357)) | `pending_sme` | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture EBT Data Segment omitted where requires it → declined | EBT Data Segment (segment 103) omitted where p.407 requires it | [TD-TC-035575.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035575.json) |
| [TC-035179](#tc-035179) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L14)) | `pending_sme` | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Terminal Identifier not matching the original -> declined | [TD-TC-035179.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035179.step1.purchase.json), [TD-TC-035179.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035179.step2.reversal.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-035323 | 1 | [TD-TC-035323.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035323.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | `0073` | Prompt Code is not valid |
| TC-035323 | 2 | [TD-TC-035323.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035323.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | `8073` | Prompt Code is not valid |
| TC-035356 | 1 | [TD-TC-035356.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035356.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | `0073` | Prompt Code is not valid |
| TC-035356 | 2 | [TD-TC-035356.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035356.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | `8073` | Prompt Code is not valid |
| TC-035178 | 1 | [TD-TC-035178.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035178.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | `0073` | Prompt Code is not valid |
| TC-035178 | 2 | [TD-TC-035178.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035178.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | `8073` | Prompt Code is not valid |
| TC-035389 | 1 | [TD-TC-035389.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035389.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | `0073` | Prompt Code is not valid |
| TC-035389 | 1 | [TD-TC-035389.step1.purchase.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035389.step1.purchase.json#L27) → `Variable Information Data Segment` | `tables sent: 005, 031, 030, 032, 049` | The Credential on File indicators are missing |
| TC-035389 | 2 | [TD-TC-035389.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035389.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | `8073` | Prompt Code is not valid |
| TC-035389 | 2 | [TD-TC-035389.step2.reversal.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035389.step2.reversal.json#L27) → `Variable Information Data Segment` | `tables sent: 005, 031, 030, 032, 049` | The Credential on File indicators are missing |
| TC-035276 | 1 | [TD-TC-035276.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035276.json#L10) → `Standard Message Data Segment → PromptCode` | `C073` | Prompt Code is not valid |
| TC-035575 | 1 | [TD-TC-035575.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035575.json#L10) → `Standard Message Data Segment → PromptCode` | `0073` | Prompt Code is not valid |
| TC-035179 | 1 | [TD-TC-035179.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035179.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | `0073` | Prompt Code is not valid |
| TC-035179 | 2 | [TD-TC-035179.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035179.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | `8073` | Prompt Code is not valid |

### Expected behavior

- A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '073' = see Appendix E.
- A value that meets: Transaction Type '8' = Purchase reversal; Card Type '073' = see Appendix E.
- Add Table 056 sub-table 09 (MasterCard MIT/CIT category).
- A value that meets: Transaction Type 'C' = Mail/Phone Reversal; Card Type '073' = see Appendix E.

### Why this is a defect

- '0073' has Card Type '073', not 020 (Credit).
- Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category).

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
- Appendix G. Valid Transaction Type Codes, PDF p.546 (printed Appendix G-2): "C Mail/Phone Reversal Mail/Telephone reversal/void" ([ATL105 text line 29437](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L29437))

**Test data excerpt - [TC-035323](#tc-035323), step 1, `TD-TC-035323.step1.purchase.json` (selected fields, actual then expected):**

```jsonc
// actual - line 10
"PromptCode": {
// expected
"PromptCode": {  // D-09: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '073' = see Appendix E.
```

<a id="d3"></a>

## Defect 3: Totals Request does not match the transactions of the flow

**Priority:** High · **Kind:** Test data defect · **Test cases:** 2 shown (8 in the run) · **Defect id:** D-01 (also in 27-11 (28 test cases))

<details><summary>All 8 test cases of the run with this defect (click to expand)</summary>

[TC-035449](#tc-035449), [TC-035458](#tc-035458), [TC-035468](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L264), [TC-035476](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L271), [TC-035484](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L278), [TC-035492](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L285), [TC-035500](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L292), [TC-035508](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L299)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-035449](#tc-035449) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L247)) | `pending_sme` | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return -> Void of a Merchandise Return -> Totals Request | [TD-TC-035449.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035449.step1.return.json), [TD-TC-035449.step2.void-return.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035449.step2.void-return.json), [TD-TC-035449.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035449.step3.totals.json) |
| [TC-035458](#tc-035458) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L255)) | `pending_sme` | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return -> Void of a Merchandise Return -> Totals Request | [TD-TC-035458.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035458.step1.return.json), [TD-TC-035458.step2.void-return.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035458.step2.void-return.json), [TD-TC-035458.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035458.step3.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-035449 | 3 | [TD-TC-035449.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035449.step3.totals.json#L5) → `Totals Data Segment` | `count 00001, amount 00000000, grand total 00000000` | The totals do not match the transactions of the flow |
| TC-035458 | 3 | [TD-TC-035458.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035458.step3.totals.json#L5) → `Totals Data Segment` | `count 00001, amount 00000000, grand total 00000000` | The totals do not match the transactions of the flow |

### Expected behavior

- Leave out the EF bucket and send Grand Total 00000000

### Why this is a defect

- Section 9.2 counts each approved transaction into its card bucket: step 1 return $15.00: count +1, amount -$15.00; step 2 void return $15.00: count -1, amount +$15.00. The EF bucket nets to count 0 and amount 0 (so it is not sent at all), but the file has count 00001 and amount 00000000.

**BA explanation:** "The totals at the end of the flow must add up the approved transactions of the same test (Section 9.2). The files send counts and amounts that do not match the steps, so a totals test cannot pass for the right reason."

### Acceptance criteria

- Card bucket count/amount and Grand Total are computed from the approved steps of the flow; an Authorization Only goes to the AO bucket; a bucket with net count 0 is not sent.

**Specification reference (ATL105, word for word):**

- Section 9.2 Local Totals, PDF p.72 (printed 9-8): "A Purchase/Capture increases the count and dollar amount of the corresponding category as well as the grand total." ([ATL105 text line 3729](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L3729))
- Section 9.2 Local Totals, PDF p.72 (printed 9-8): "A Reversal decreases the count and dollar amount of the corresponding category as well as the grand total." ([ATL105 text line 3731](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L3731))
- Section 9.2 Local Totals, PDF p.72 (printed 9-8): "A Merchandise Return increases the count and decreases the dollar amount for the corresponding category as well as the grand total." ([ATL105 text line 3733](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L3733))
- Section 9.2 Local Totals, PDF p.72 (printed 9-8): "The grand total includes all transactions except the non-financial transactions grouped in the following categories: • AO—Authorization only" ([ATL105 text line 3719](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L3719))
- Section 12.6 Totals Data Segment, PDF p.237 (printed 12-20): "Field Nos. 15–17 are sent up to a maximum of 18 times—once for each of the following card types—in the order shown and only when data occurs for a card type." ([ATL105 text line 13692](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L13692))

**Test data excerpt - [TC-035449](#tc-035449), step 3, `TD-TC-035449.step3.totals.json` (selected fields, actual then expected):**

```jsonc
// actual - line 5
"Totals Data Segment": {
// expected
"Totals Data Segment": {  // I-05: Use the versions of the certified device that runs the test.; D-01: Leave out the EF bucket and send Grand Total 00000000
```

<a id="d4"></a>

## Defect 4: Negative tests whose premise is not in ATL105 - the expected decline is not justified

**Priority:** High · **Kind:** Test case defect · **Test cases:** 2 shown (2 in the run) · **Defect id:** C-02 (BA review 19-11-2026 (Segment 108); new in this run (0 test cases in 27-11))

<details><summary>All 2 test cases of the run with this defect (click to expand)</summary>

[TC-035276](#tc-035276), [TC-035575](#tc-035575)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-035276](#tc-035276) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L103)) | `pending_sme` | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm) | Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 Bank of America/Deluxe EBT card (transaction not supported) -> declined | [TD-TC-035276.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035276.json) |
| [TC-035575](#tc-035575) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L357)) | `pending_sme` | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture EBT Data Segment omitted where requires it → declined | EBT Data Segment (segment 103) omitted where p.407 requires it | [TD-TC-035575.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035575.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-035276 | - | test case record [test_cases.jsonl line 103](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L103) → `test_objective` | `test_objective` = `Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 Bank of America/Deluxe EBT card (transaction not supported) -> declined`; expected Response Code `1` | The rule this negative test claims to break is not in ATL105 |
| TC-035575 | - | test case record [test_cases.jsonl line 357](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L357) → `test_objective` | `test_objective` = `EBT Data Segment (segment 103) omitted where p.407 requires it`; expected Response Code `1`; `spec_basis[0]` = p.407: "001-61 Fleet Data Segment (No. 101) 001-381 Product Code Data Segment (No. 102) 001-3334 EBT Data Segment (No. 103)" | The rule this negative test claims to break is not in ATL105 |

### Expected behavior

- Remove or rewrite the test around a rule ATL105 states.
- Remove the test or rewrite it around a rule ATL105 states.

### Why this is a defect

- ATL105 Section 10.1.2 lists Mail/Phone Reversal among the point-of-sale transactions supported for credit card processing.
- PDF p.407 (printed 13-67) mentions the segment but does not make it required. The test case's own citation for p.407 (spec_basis, ATL105) reads "001-61 Fleet Data Segment (No. 101) 001-381 Product Code Data Segment (No. 102) 001-3334 EBT Data Segment (No. 103)" - it says nothing about EBT Data Segment. Section 11.1 lists Segment 103 as conditional (C): it is sent only when the transaction needs its data, and nothing in this MasterCard Credit test needs it - so leaving it out is correct and BUYPASS has no reason to decline.

**BA explanation:** "A negative test must break a rule ATL105 states. These tests send a field ATL105 makes Required whenever its segment is sent (Payment Tender Type in Segment 108, Service Level in Segment 102), call a supported transaction 'not supported' (Mail/Phone Reversal), or leave out a conditional segment that the cited page does not require - and the pages they cite are about something else."

### Acceptance criteria

- Cite the ATL105 rule the test breaks, word for word on the cited page - or remove the test.
- A 'field sent where the spec forbids it' test names the rule that forbids the field; a 'segment omitted' test uses a scenario where ATL105 requires the segment.
- A regression check fails negative tests whose premise is contradicted by Section 11.1 / 12.x.

**Specification reference (ATL105, word for word):**

- Section 10.1.2 Supported Transaction Types, PDF p.83 (printed 10-4): "The following point-of-sale transactions are supported for credit card processing: Purchase/Capture Purchase Reversal Authorization Only Merchandise Return Time-out Reversal Mail/Phone Purchase Mail/Phone Authorization Only Mail/Phone Reversal" ([ATL105 text line 4095](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L4095))
- Section 11.1 Financial Transactions (Data Section No. 3), PDF p.168 (printed 11-5): "All Financial Transaction Requests contain none, one, or more of the following data segments in Field Nos. 4–9." ([ATL105 text line 7950](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L7950))

**Test data excerpt - [TC-035276](#tc-035276), step 1, `TD-TC-035276.json` (selected fields, actual then expected):**

```jsonc
// actual - line 2
"Financial Transaction Request": {
// expected
"Financial Transaction Request": {  // C-02: no change to the request - what must change is the test (its premise and the expected decline); see the finding
```

<a id="d5"></a>

## Defect 5: The Terminal Identifier is a generated placeholder, yet the test cases are marked ready

**Priority:** High · **Kind:** Awaiting client input / run-time value · **Test cases:** 14 shown (364 in the run) · **Defect id:** I-01 (also in 27-11 (838 test cases))

<details><summary>All 364 test cases of the run with this defect (click to expand)</summary>

[TC-035166](#tc-035166), [TC-035167](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L2), [TC-035168](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L3), [TC-035169](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L4), [TC-035170](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L5), [TC-035171](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L6), [TC-035172](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L7), [TC-035173](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L8), [TC-035174](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L9), [TC-035175](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L10), [TC-035176](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L11), [TC-035177](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L12), [TC-035178](#tc-035178), [TC-035179](#tc-035179), [TC-035180](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L15), [TC-035181](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L16), [TC-035182](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L17), [TC-035183](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L18), [TC-035184](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L19), [TC-035185](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L20), [TC-035186](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L21), [TC-035187](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L22), [TC-035188](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L23), [TC-035189](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L24), [TC-035190](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L25), [TC-035191](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L26), [TC-035192](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L27), [TC-035193](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L28), [TC-035194](#tc-035194), [TC-035195](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L30), [TC-035196](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L31), [TC-035197](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L32), [TC-035198](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L33), [TC-035199](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L34), [TC-035200](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L35), [TC-035202](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L36), [TC-035203](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L37), [TC-035204](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L38), [TC-035205](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L39), [TC-035206](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L40), [TC-035207](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L41), [TC-035208](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L42), [TC-035209](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L43), [TC-035210](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L44), [TC-035211](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L45), [TC-035212](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L46), [TC-035213](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L47), [TC-035214](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L48), [TC-035215](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L49), [TC-035216](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L50), [TC-035217](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L51), [TC-035218](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L52), [TC-035219](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L53), [TC-035220](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L54), [TC-035221](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L55), [TC-035222](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L56), [TC-035223](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L57), [TC-035224](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L58), [TC-035225](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L59), [TC-035226](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L60), [TC-035227](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L61), [TC-035228](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L62), [TC-035229](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L63), [TC-035230](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L64), [TC-035231](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L65), [TC-035232](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L66), [TC-035233](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L67), [TC-035234](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L68), [TC-035235](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L69), [TC-035236](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L70), [TC-035238](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L71), [TC-035239](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L72), [TC-035240](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L73), [TC-035242](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L74), [TC-035243](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L75), [TC-035244](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L76), [TC-035245](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L77), [TC-035247](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L78), [TC-035248](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L79), [TC-035249](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L80), [TC-035250](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L81), [TC-035251](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L82), [TC-035252](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L83), [TC-035253](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L84), [TC-035254](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L85), [TC-035255](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L86), [TC-035257](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L87), [TC-035258](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L88), [TC-035259](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L89), [TC-035260](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L90), [TC-035261](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L91), [TC-035262](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L92), [TC-035263](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L93), [TC-035264](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L94), [TC-035265](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L95), [TC-035266](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L96), [TC-035267](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L97), [TC-035269](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L98), [TC-035270](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L99), [TC-035273](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L100), [TC-035274](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L101), [TC-035275](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L102), [TC-035276](#tc-035276), [TC-035277](#tc-035277), [TC-035278](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L105), [TC-035279](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L106), [TC-035281](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L107), [TC-035282](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L108), [TC-035283](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L109), [TC-035284](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L110), [TC-035286](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L111), [TC-035287](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L112), [TC-035288](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L113), [TC-035289](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L114), [TC-035290](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L115), [TC-035291](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L116), [TC-035292](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L117), [TC-035293](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L118), [TC-035294](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L119), [TC-035296](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L120), [TC-035297](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L121), [TC-035298](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L122), [TC-035299](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L123), [TC-035300](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L124), [TC-035301](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L125), [TC-035302](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L126), [TC-035303](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L127), [TC-035304](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L128), [TC-035305](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L129), [TC-035306](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L130), [TC-035308](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L131), [TC-035309](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L132), [TC-035312](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L133), [TC-035314](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L134), [TC-035315](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L135), [TC-035316](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L136), [TC-035317](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L137), [TC-035319](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L138), [TC-035320](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L139), [TC-035321](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L140), [TC-035322](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L141), [TC-035323](#tc-035323), [TC-035324](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L143), [TC-035325](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L144), [TC-035326](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L145), [TC-035327](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L146), [TC-035329](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L147), [TC-035330](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L148), [TC-035331](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L149), [TC-035332](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L150), [TC-035333](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L151), [TC-035334](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L152), [TC-035335](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L153), [TC-035336](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L154), [TC-035337](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L155), [TC-035338](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L156), [TC-035339](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L157), [TC-035341](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L158), [TC-035342](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L159), [TC-035345](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L160), [TC-035347](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L161), [TC-035348](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L162), [TC-035349](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L163), [TC-035350](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L164), [TC-035352](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L165), [TC-035353](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L166), [TC-035354](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L167), [TC-035355](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L168), [TC-035356](#tc-035356), [TC-035357](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L170), [TC-035358](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L171), [TC-035359](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L172), [TC-035360](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L173), [TC-035362](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L174), [TC-035363](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L175), [TC-035364](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L176), [TC-035365](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L177), [TC-035366](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L178), [TC-035367](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L179), [TC-035368](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L180), [TC-035369](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L181), [TC-035370](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L182), [TC-035371](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L183), [TC-035372](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L184), [TC-035374](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L185), [TC-035375](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L186), [TC-035378](#tc-035378), [TC-035380](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L188), [TC-035381](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L189), [TC-035382](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L190), [TC-035383](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L191), [TC-035385](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L192), [TC-035386](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L193), [TC-035387](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L194), [TC-035388](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L195), [TC-035389](#tc-035389), [TC-035390](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L197), [TC-035391](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L198), [TC-035392](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L199), [TC-035393](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L200), [TC-035394](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L201), [TC-035395](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L202), [TC-035396](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L203), [TC-035397](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L204), [TC-035398](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L205), [TC-035399](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L206), [TC-035400](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L207), [TC-035401](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L208), [TC-035402](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L209), [TC-035403](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L210), [TC-035404](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L211), [TC-035405](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L212), [TC-035406](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L213), [TC-035410](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L214), [TC-035411](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L215), [TC-035413](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L216), [TC-035414](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L217), [TC-035415](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L218), [TC-035416](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L219), [TC-035418](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L220), [TC-035419](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L221), [TC-035420](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L222), [TC-035421](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L223), [TC-035422](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L224), [TC-035423](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L225), [TC-035424](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L226), [TC-035425](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L227), [TC-035426](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L228), [TC-035428](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L229), [TC-035429](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L230), [TC-035430](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L231), [TC-035431](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L232), [TC-035432](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L233), [TC-035433](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L234), [TC-035434](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L235), [TC-035435](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L236), [TC-035436](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L237), [TC-035437](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L238), [TC-035438](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L239), [TC-035440](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L240), [TC-035441](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L241), [TC-035444](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L242), [TC-035445](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L243), [TC-035446](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L244), [TC-035447](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L245), [TC-035448](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L246), [TC-035449](#tc-035449), [TC-035450](#tc-035450), [TC-035451](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L249), [TC-035453](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L250) and 114 more - every one is in [Defects_in_the_run.csv](Defects_in_the_run.csv)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-035323](#tc-035323) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L142)) | `pending_sme` | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-035323.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035323.step1.purchase.json), [TD-TC-035323.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035323.step2.reversal.json) |
| [TC-035356](#tc-035356) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L169)) | `pending_sme` | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-035356.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035356.step1.purchase.json), [TD-TC-035356.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035356.step2.reversal.json) |
| [TC-035178](#tc-035178) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L13)) | `pending_sme` | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-035178.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035178.step1.purchase.json), [TD-TC-035178.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035178.step2.reversal.json) |
| [TC-035389](#tc-035389) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L196)) | `pending_sme` | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-035389.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035389.step1.purchase.json), [TD-TC-035389.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035389.step2.reversal.json) |
| [TC-035449](#tc-035449) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L247)) | `pending_sme` | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return -> Void of a Merchandise Return -> Totals Request | [TD-TC-035449.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035449.step1.return.json), [TD-TC-035449.step2.void-return.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035449.step2.void-return.json), [TD-TC-035449.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035449.step3.totals.json) |
| [TC-035458](#tc-035458) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L255)) | `pending_sme` | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return -> Void of a Merchandise Return -> Totals Request | [TD-TC-035458.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035458.step1.return.json), [TD-TC-035458.step2.void-return.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035458.step2.void-return.json), [TD-TC-035458.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035458.step3.totals.json) |
| [TC-035276](#tc-035276) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L103)) | `pending_sme` | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm) | Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 Bank of America/Deluxe EBT card (transaction not supported) -> declined | [TD-TC-035276.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035276.json) |
| [TC-035575](#tc-035575) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L357)) | `pending_sme` | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture EBT Data Segment omitted where requires it → declined | EBT Data Segment (segment 103) omitted where p.407 requires it | [TD-TC-035575.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035575.json) |
| [TC-035166](#tc-035166) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L1)) | `pending_sme` | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved | Happy path: Purchase/Capture approved | [TD-TC-035166.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035166.json) |
| [TC-035194](#tc-035194) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L29)) | `pending_sme` | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture approved -> Totals Request | [TD-TC-035194.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035194.step1.purchase.json), [TD-TC-035194.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035194.step2.totals.json) |
| [TC-035277](#tc-035277) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L104)) | `pending_sme` | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → approved | Happy path: Cancellation as described on p.85 (support to confirm) | [TD-TC-035277.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035277.json) |
| [TC-035378](#tc-035378) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L187)) | `pending_sme` | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Credential on File Purchase/Capture → approved | Happy path: Purchase/Capture approved | [TD-TC-035378.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035378.json) |
| + 2 more: [TC-035179](#tc-035179), [TC-035450](#tc-035450) | | | | |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-035323 | - | [TD-TC-035323.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035323.step1.purchase.json#L9), [TD-TC-035323.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035323.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-035356 | - | [TD-TC-035356.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035356.step1.purchase.json#L9), [TD-TC-035356.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035356.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-035178 | - | [TD-TC-035178.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035178.step1.purchase.json#L9), [TD-TC-035178.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035178.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-035389 | - | [TD-TC-035389.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035389.step1.purchase.json#L9), [TD-TC-035389.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035389.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-035449 | - | [TD-TC-035449.step1.return.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035449.step1.return.json#L9), [TD-TC-035449.step2.void-return.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035449.step2.void-return.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-035458 | - | [TD-TC-035458.step1.return.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035458.step1.return.json#L9), [TD-TC-035458.step2.void-return.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035458.step2.void-return.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-035276 | - | [TD-TC-035276.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035276.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-035575 | - | [TD-TC-035575.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035575.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-035166 | - | [TD-TC-035166.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035166.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-035194 | - | [TD-TC-035194.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035194.step1.purchase.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-035277 | - | [TD-TC-035277.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035277.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-035378 | - | [TD-TC-035378.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035378.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-035179 | - | [TD-TC-035179.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035179.step1.purchase.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-035450 | - | [TD-TC-035450.step1.return.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035450.step1.return.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |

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

**Test data excerpt - [TC-035323](#tc-035323), step 1, `TD-TC-035323.step1.purchase.json` (selected fields, actual then expected):**

```jsonc
// actual - line 7
"SegmentLength": "108",
// expected
"SegmentLength": "108",  // I-01: recalculate: 095 + length of the real Terminal Identifier
// actual - line 9
"TerminalIdentifier": "JX41894821001",
// expected
"TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
```

<a id="d6"></a>

## Defect 6: Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)

**Priority:** High · **Kind:** Test data defect · **Test cases:** 7 shown (275 in the run) · **Defect id:** D-11 (also in 27-11 (11 test cases))

<details><summary>All 275 test cases of the run with this defect (click to expand)</summary>

[TC-035166](#tc-035166), [TC-035167](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L2), [TC-035168](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L3), [TC-035169](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L4), [TC-035170](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L5), [TC-035171](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L6), [TC-035172](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L7), [TC-035173](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L8), [TC-035174](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L9), [TC-035175](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L10), [TC-035176](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L11), [TC-035177](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L12), [TC-035182](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L17), [TC-035183](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L18), [TC-035184](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L19), [TC-035185](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L20), [TC-035186](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L21), [TC-035187](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L22), [TC-035190](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L25), [TC-035191](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L26), [TC-035192](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L27), [TC-035193](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L28), [TC-035194](#tc-035194), [TC-035195](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L30), [TC-035196](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L31), [TC-035197](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L32), [TC-035198](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L33), [TC-035199](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L34), [TC-035200](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L35), [TC-035202](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L36), [TC-035203](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L37), [TC-035204](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L38), [TC-035205](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L39), [TC-035206](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L40), [TC-035207](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L41), [TC-035208](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L42), [TC-035209](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L43), [TC-035210](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L44), [TC-035211](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L45), [TC-035212](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L46), [TC-035213](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L47), [TC-035214](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L48), [TC-035219](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L53), [TC-035220](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L54), [TC-035221](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L55), [TC-035222](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L56), [TC-035223](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L57), [TC-035224](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L58), [TC-035225](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L59), [TC-035228](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L62), [TC-035229](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L63), [TC-035230](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L64), [TC-035231](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L65), [TC-035232](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L66), [TC-035233](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L67), [TC-035234](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L68), [TC-035235](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L69), [TC-035236](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L70), [TC-035238](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L71), [TC-035239](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L72), [TC-035240](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L73), [TC-035242](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L74), [TC-035243](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L75), [TC-035244](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L76), [TC-035245](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L77), [TC-035247](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L78), [TC-035248](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L79), [TC-035249](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L80), [TC-035250](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L81), [TC-035255](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L86), [TC-035257](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L87), [TC-035258](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L88), [TC-035259](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L89), [TC-035260](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L90), [TC-035263](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L93), [TC-035264](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L94), [TC-035265](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L95), [TC-035266](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L96), [TC-035267](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L97), [TC-035269](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L98), [TC-035270](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L99), [TC-035273](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L100), [TC-035274](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L101), [TC-035275](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L102), [TC-035277](#tc-035277), [TC-035278](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L105), [TC-035279](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L106), [TC-035281](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L107), [TC-035282](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L108), [TC-035283](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L109), [TC-035284](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L110), [TC-035286](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L111), [TC-035287](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L112), [TC-035288](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L113), [TC-035289](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L114), [TC-035294](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L119), [TC-035296](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L120), [TC-035297](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L121), [TC-035298](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L122), [TC-035299](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L123), [TC-035302](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L126), [TC-035303](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L127), [TC-035304](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L128), [TC-035305](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L129), [TC-035306](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L130), [TC-035308](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L131), [TC-035309](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L132), [TC-035312](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L133), [TC-035314](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L134), [TC-035315](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L135), [TC-035316](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L136), [TC-035317](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L137), [TC-035319](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L138), [TC-035320](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L139), [TC-035321](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L140), [TC-035322](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L141), [TC-035327](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L146), [TC-035329](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L147), [TC-035330](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L148), [TC-035331](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L149), [TC-035332](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L150), [TC-035335](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L153), [TC-035336](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L154), [TC-035337](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L155), [TC-035338](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L156), [TC-035339](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L157), [TC-035341](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L158), [TC-035342](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L159), [TC-035345](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L160), [TC-035347](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L161), [TC-035348](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L162), [TC-035349](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L163), [TC-035350](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L164), [TC-035352](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L165), [TC-035353](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L166), [TC-035354](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L167), [TC-035355](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L168), [TC-035360](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L173), [TC-035362](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L174), [TC-035363](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L175), [TC-035364](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L176), [TC-035365](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L177), [TC-035368](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L180), [TC-035369](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L181), [TC-035370](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L182), [TC-035371](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L183), [TC-035372](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L184), [TC-035374](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L185), [TC-035375](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L186), [TC-035378](#tc-035378), [TC-035380](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L188), [TC-035381](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L189), [TC-035382](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L190), [TC-035383](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L191), [TC-035385](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L192), [TC-035386](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L193), [TC-035387](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L194), [TC-035388](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L195), [TC-035393](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L200), [TC-035394](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L201), [TC-035395](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L202), [TC-035396](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L203), [TC-035397](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L204), [TC-035400](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L207), [TC-035401](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L208), [TC-035402](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L209), [TC-035403](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L210), [TC-035404](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L211), [TC-035405](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L212), [TC-035406](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L213), [TC-035410](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L214), [TC-035411](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L215), [TC-035413](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L216), [TC-035414](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L217), [TC-035415](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L218), [TC-035416](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L219), [TC-035418](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L220), [TC-035419](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L221), [TC-035420](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L222), [TC-035421](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L223), [TC-035426](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L228), [TC-035428](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L229), [TC-035429](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L230), [TC-035430](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L231), [TC-035431](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L232), [TC-035434](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L235), [TC-035435](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L236), [TC-035436](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L237), [TC-035437](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L238), [TC-035438](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L239), [TC-035440](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L240), [TC-035441](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L241), [TC-035444](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L242), [TC-035447](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L245), [TC-035449](#tc-035449), [TC-035450](#tc-035450), [TC-035451](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L249), [TC-035453](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L250), [TC-035456](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L253), [TC-035458](#tc-035458), [TC-035459](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L256), [TC-035460](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L257), [TC-035462](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L258), [TC-035463](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L259), [TC-035466](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L262), [TC-035468](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L264), [TC-035469](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L265), [TC-035471](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L266), [TC-035474](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L269), [TC-035476](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L271), [TC-035477](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L272), [TC-035479](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L273), [TC-035482](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L276), [TC-035484](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L278), [TC-035485](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L279), [TC-035487](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L280), [TC-035490](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L283), [TC-035492](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L285), [TC-035493](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L286), [TC-035495](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L287), [TC-035498](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L290), [TC-035500](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L292), [TC-035501](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L293), [TC-035503](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L294), [TC-035506](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L297), [TC-035508](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L299), [TC-035509](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L300), [TC-035511](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L301), [TC-035512](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L302), [TC-035513](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L303), [TC-035515](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L304), [TC-035516](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L305), [TC-035517](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L306), [TC-035519](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L307), [TC-035520](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L308), [TC-035522](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L309), [TC-035523](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L310), [TC-035525](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L311), [TC-035526](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L312), [TC-035528](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L313), [TC-035529](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L314), [TC-035531](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L315), [TC-035532](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L316), [TC-035534](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L317), [TC-035535](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L318), [TC-035537](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L319), [TC-035538](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L320), [TC-035539](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L321), [TC-035540](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L322), [TC-035541](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L323) and 25 more - every one is in [Defects_in_the_run.csv](Defects_in_the_run.csv)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-035449](#tc-035449) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L247)) | `pending_sme` | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return -> Void of a Merchandise Return -> Totals Request | [TD-TC-035449.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035449.step1.return.json), [TD-TC-035449.step2.void-return.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035449.step2.void-return.json), [TD-TC-035449.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035449.step3.totals.json) |
| [TC-035458](#tc-035458) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L255)) | `pending_sme` | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return -> Void of a Merchandise Return -> Totals Request | [TD-TC-035458.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035458.step1.return.json), [TD-TC-035458.step2.void-return.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035458.step2.void-return.json), [TD-TC-035458.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035458.step3.totals.json) |
| [TC-035166](#tc-035166) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L1)) | `pending_sme` | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved | Happy path: Purchase/Capture approved | [TD-TC-035166.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035166.json) |
| [TC-035194](#tc-035194) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L29)) | `pending_sme` | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture approved -> Totals Request | [TD-TC-035194.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035194.step1.purchase.json), [TD-TC-035194.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035194.step2.totals.json) |
| [TC-035277](#tc-035277) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L104)) | `pending_sme` | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → approved | Happy path: Cancellation as described on p.85 (support to confirm) | [TD-TC-035277.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035277.json) |
| [TC-035378](#tc-035378) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L187)) | `pending_sme` | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Credential on File Purchase/Capture → approved | Happy path: Purchase/Capture approved | [TD-TC-035378.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035378.json) |
| [TC-035450](#tc-035450) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L248)) | `pending_sme` | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return approved -> Totals Request | [TD-TC-035450.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035450.step1.return.json), [TD-TC-035450.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035450.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-035449 | 1 | [TD-TC-035449.step1.return.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035449.step1.return.json#L10) → `Standard Message Data Segment → PromptCode` | `7073` | Prompt Code is not valid |
| TC-035449 | 2 | [TD-TC-035449.step2.void-return.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035449.step2.void-return.json#L10) → `Standard Message Data Segment → PromptCode` | `U073` | Prompt Code is not valid |
| TC-035449 | 3 | [TD-TC-035449.step3.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035449.step3.totals.json#L20) → `Totals Data Segment → CardLabel` | `EF  ` | Card Label (Totals) is not valid |
| TC-035458 | 1 | [TD-TC-035458.step1.return.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035458.step1.return.json#L10) → `Standard Message Data Segment → PromptCode` | `7073` | Prompt Code is not valid |
| TC-035458 | 2 | [TD-TC-035458.step2.void-return.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035458.step2.void-return.json#L10) → `Standard Message Data Segment → PromptCode` | `U073` | Prompt Code is not valid |
| TC-035458 | 3 | [TD-TC-035458.step3.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035458.step3.totals.json#L20) → `Totals Data Segment → CardLabel` | `EF  ` | Card Label (Totals) is not valid |
| TC-035166 | 1 | [TD-TC-035166.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035166.json#L10) → `Standard Message Data Segment → PromptCode` | `0073` | Prompt Code is not valid |
| TC-035194 | 1 | [TD-TC-035194.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035194.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | `0073` | Prompt Code is not valid |
| TC-035194 | 2 | [TD-TC-035194.step2.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035194.step2.totals.json#L20) → `Totals Data Segment → CardLabel` | `EF  ` | Card Label (Totals) is not valid |
| TC-035277 | 1 | [TD-TC-035277.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035277.json#L10) → `Standard Message Data Segment → PromptCode` | `S073` | Prompt Code is not valid |
| TC-035277 | 1 | [TD-TC-035277.json line 23](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035277.json#L23) → `Standard Message Data Segment → ApprovalNumber` | `(empty)` | Approval Number is empty |
| TC-035378 | 1 | [TD-TC-035378.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035378.json#L10) → `Standard Message Data Segment → PromptCode` | `0073` | Prompt Code is not valid |
| TC-035378 | 1 | [TD-TC-035378.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035378.json#L27) → `Variable Information Data Segment` | `tables sent: 005, 031, 030, 032, 049` | The Credential on File indicators are missing |
| TC-035450 | 1 | [TD-TC-035450.step1.return.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035450.step1.return.json#L10) → `Standard Message Data Segment → PromptCode` | `7073` | Prompt Code is not valid |
| TC-035450 | 2 | [TD-TC-035450.step2.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035450.step2.totals.json#L20) → `Totals Data Segment → CardLabel` | `EF  ` | Card Label (Totals) is not valid |

### Expected behavior

- A value that meets: Transaction Type '7' = Merchandise return; Card Type '073' = see Appendix E.
- A value that meets: Transaction Type 'U' = Void of a Merchandise Return; Card Type '073' = see Appendix E.
- A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.
- A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '073' = see Appendix E.
- A value that meets: Transaction Type 'S' = Cancellation; Card Type '073' = see Appendix E.
- Populate Approval Number.
- Add Table 056 sub-table 09 (MasterCard MIT/CIT category).

### Why this is a defect

- '7073' has Card Type '073', not 020 (Credit).
- 'EF  ' is not the CC bucket of a MasterCard Credit card.
- The field is empty, but the Approval Number is required on a cancellation.
- Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category).

### Acceptance criteria

- Correct the value as stated in the finding.

**Specification reference (ATL105, word for word):**

- Element 78 Prompt Code (Chapter 13), PDF p.400 (printed 13-60): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." ([ATL105 text line 23036](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L23036))
- Appendix G. Valid Transaction Type Codes, PDF p.546 (printed Appendix G-2): "7 Merchandise return Merchandise return/refund" ([ATL105 text line 29430](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L29430))
- Appendix E. Valid Card Type Codes, PDF p.521 (printed Appendix E-4): "020 Credit Credit" ([ATL105 text line 28502](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L28502))
- Appendix G. Valid Transaction Type Codes, PDF p.546 (printed Appendix G-2): "U Void of a Merchandise Return Void of a merchandise return" ([ATL105 text line 29452](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L29452))
- Element 13 Card Label (Chapter 13), PDF p.372 (printed 13-32): "Fixed length of four alphanumeric characters; left-aligned and space-filled" ([ATL105 text line 21792](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L21792))
- Section 12.6 Totals Data Segment, PDF p.237 (printed 12-20): "Field Nos. 15–17 are sent up to a maximum of 18 times—once for each of the following card types—in the order shown and only when data occurs for a card type." ([ATL105 text line 13692](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L13692))
- Appendix G. Valid Transaction Type Codes, PDF p.545 (printed Appendix G-1): "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" ([ATL105 text line 29405](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L29405))
- Appendix G. Valid Transaction Type Codes, PDF p.546 (printed Appendix G-2): "S Cancellation Cancels a stored value card, credit Authorization Only transaction, and debit Authorization Only transaction." ([ATL105 text line 29448](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L29448))
- Section 10.1.2.2 Authorization Only Reversal Transaction, PDF p.85 (printed 10-6): "Element No. 5 (Approval Number)—present in the original transaction—must be present and identical in the Authorization Only Reversal transaction." ([ATL105 text line 4184](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L4184))
- Element 5 Approval Number (Chapter 13), PDF p.368 (printed 13-28): "Fixed length of six alphanumeric characters; space-filled" ([ATL105 text line 21567](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L21567))
- Appendix I. Variable Information Data Layouts - POS Additional Information (Table 032), Sub Table 08, PDF p.575 (printed Appendix I-26): "It is merchant’s responsibility to send the indicator as Initial (“I”) or Subsequent Credential on File (“C”) from the terminal for all COF transactions (Authorization, Completion, Cancellation, Reversal etc.)." ([ATL105 text line 30662](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L30662))
- Appendix I. Variable Information Data Layouts - Merchant Supplementary Data (Table 049), Sub Table 02, PDF p.589 (printed Appendix I-40): "This field is required for all subsequent Credential on File transactions." ([ATL105 text line 31460](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L31460))
- Section 10.13.2.4.2 Stored Credential Use Cases, PDF p.144 (printed 10-65): "Table ID 56 (Stored Credentials Transaction Additional Data), Sub Table ID 09 (MIT/CIT category and subcategory data) used to indicate category and subcategory data for Cardholder initiated transaction (CIT) and Merchant initiated transactions (MIT) for MasterCard card type." ([ATL105 text line 6708](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L6708))
- Appendix J. Valid Point-of-Service Entry Mode Codes, PDF p.638 (printed Appendix J-1): "10 Credential on file" ([ATL105 text line 34760](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L34760))

**Test data excerpt - [TC-035449](#tc-035449), step 1, `TD-TC-035449.step1.return.json` (selected fields, actual then expected):**

```jsonc
// actual - line 10
"PromptCode": {
// expected
"PromptCode": {  // D-11: A value that meets: Transaction Type '7' = Merchandise return; Card Type '073' = see Appendix E.
```

<a id="d7"></a>

## Defect 7: 'Different terminal' negative tests use a terminal BUYPASS does not know

**Priority:** Medium · **Kind:** To confirm with BUYPASS / SME · **Test cases:** 1 shown (26 in the run) · **Defect id:** C-07 (also in 27-11 (49 test cases))

<details><summary>All 26 test cases of the run with this defect (click to expand)</summary>

[TC-035179](#tc-035179), [TC-035181](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L16), [TC-035216](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L50), [TC-035218](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L52), [TC-035252](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L83), [TC-035254](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L85), [TC-035291](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L116), [TC-035293](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L118), [TC-035324](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L143), [TC-035326](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L145), [TC-035357](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L170), [TC-035359](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L172), [TC-035390](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L197), [TC-035392](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L199), [TC-035423](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L225), [TC-035425](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L227), [TC-035446](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L244), [TC-035455](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L252), [TC-035465](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L261), [TC-035473](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L268), [TC-035481](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L275), [TC-035489](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L282), [TC-035497](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L289), [TC-035505](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L296), [TC-035577](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L359), [TC-035584](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L364)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-035179](#tc-035179) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L14)) | `pending_sme` | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Terminal Identifier not matching the original -> declined | [TD-TC-035179.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035179.step1.purchase.json), [TD-TC-035179.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035179.step2.reversal.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-035179 | 2 | [TD-TC-035179.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035179.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821002` | The 'different terminal' is a generated value not set up at BUYPASS |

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

**Test data excerpt - [TC-035179](#tc-035179), step 2, `TD-TC-035179.step2.reversal.json` (selected fields, actual then expected):**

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

<a id="d8"></a>

## Defect 8: EMV chip data is generated, not captured from a card or simulator

**Priority:** Medium · **Kind:** Awaiting client input / run-time value · **Test cases:** 8 shown (113 in the run) · **Defect id:** I-04 (also in 27-11 (243 test cases))

<details><summary>All 113 test cases of the run with this defect (click to expand)</summary>

[TC-035166](#tc-035166), [TC-035167](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L2), [TC-035168](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L3), [TC-035169](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L4), [TC-035170](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L5), [TC-035171](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L6), [TC-035172](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L7), [TC-035173](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L8), [TC-035174](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L9), [TC-035175](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L10), [TC-035176](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L11), [TC-035177](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L12), [TC-035178](#tc-035178), [TC-035179](#tc-035179), [TC-035180](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L15), [TC-035181](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L16), [TC-035182](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L17), [TC-035183](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L18), [TC-035184](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L19), [TC-035185](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L20), [TC-035186](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L21), [TC-035187](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L22), [TC-035188](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L23), [TC-035189](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L24), [TC-035190](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L25), [TC-035191](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L26), [TC-035192](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L27), [TC-035193](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L28), [TC-035194](#tc-035194), [TC-035195](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L30), [TC-035196](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L31), [TC-035197](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L32), [TC-035198](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L33), [TC-035199](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L34), [TC-035200](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L35), [TC-035202](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L36), [TC-035203](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L37), [TC-035204](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L38), [TC-035205](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L39), [TC-035206](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L40), [TC-035207](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L41), [TC-035208](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L42), [TC-035209](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L43), [TC-035210](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L44), [TC-035211](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L45), [TC-035212](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L46), [TC-035213](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L47), [TC-035214](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L48), [TC-035215](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L49), [TC-035216](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L50), [TC-035217](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L51), [TC-035218](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L52), [TC-035219](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L53), [TC-035220](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L54), [TC-035221](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L55), [TC-035222](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L56), [TC-035223](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L57), [TC-035224](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L58), [TC-035225](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L59), [TC-035226](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L60), [TC-035227](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L61), [TC-035228](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L62), [TC-035229](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L63), [TC-035230](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L64), [TC-035231](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L65), [TC-035232](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L66), [TC-035233](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L67), [TC-035234](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L68), [TC-035235](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L69), [TC-035236](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L70), [TC-035238](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L71), [TC-035444](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L242), [TC-035445](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L243), [TC-035446](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L244), [TC-035447](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L245), [TC-035448](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L246), [TC-035449](#tc-035449), [TC-035450](#tc-035450), [TC-035451](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L249), [TC-035453](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L250), [TC-035454](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L251), [TC-035455](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L252), [TC-035456](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L253), [TC-035457](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L254), [TC-035458](#tc-035458), [TC-035459](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L256), [TC-035460](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L257), [TC-035511](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L301), [TC-035512](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L302), [TC-035513](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L303), [TC-035515](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L304), [TC-035516](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L305), [TC-035517](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L306), [TC-035537](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L319), [TC-035538](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L320), [TC-035544](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L326), [TC-035545](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L327), [TC-035546](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L328), [TC-035547](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L329), [TC-035548](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L330), [TC-035549](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L331), [TC-035560](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L342), [TC-035561](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L343), [TC-035567](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L349), [TC-035568](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L350), [TC-035574](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L356), [TC-035575](#tc-035575), [TC-035576](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L358), [TC-035577](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L359), [TC-035578](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L360), [TC-035579](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L361), [TC-035580](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L362), [TC-035583](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L363)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-035178](#tc-035178) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L13)) | `pending_sme` | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-035178.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035178.step1.purchase.json), [TD-TC-035178.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035178.step2.reversal.json) |
| [TC-035449](#tc-035449) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L247)) | `pending_sme` | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return -> Void of a Merchandise Return -> Totals Request | [TD-TC-035449.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035449.step1.return.json), [TD-TC-035449.step2.void-return.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035449.step2.void-return.json), [TD-TC-035449.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035449.step3.totals.json) |
| [TC-035458](#tc-035458) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L255)) | `pending_sme` | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return -> Void of a Merchandise Return -> Totals Request | [TD-TC-035458.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035458.step1.return.json), [TD-TC-035458.step2.void-return.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035458.step2.void-return.json), [TD-TC-035458.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035458.step3.totals.json) |
| [TC-035575](#tc-035575) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L357)) | `pending_sme` | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture EBT Data Segment omitted where requires it → declined | EBT Data Segment (segment 103) omitted where p.407 requires it | [TD-TC-035575.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035575.json) |
| [TC-035166](#tc-035166) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L1)) | `pending_sme` | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved | Happy path: Purchase/Capture approved | [TD-TC-035166.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035166.json) |
| [TC-035194](#tc-035194) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L29)) | `pending_sme` | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture approved -> Totals Request | [TD-TC-035194.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035194.step1.purchase.json), [TD-TC-035194.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035194.step2.totals.json) |
| [TC-035179](#tc-035179) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L14)) | `pending_sme` | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Terminal Identifier not matching the original -> declined | [TD-TC-035179.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035179.step1.purchase.json), [TD-TC-035179.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035179.step2.reversal.json) |
| [TC-035450](#tc-035450) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L248)) | `pending_sme` | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return approved -> Totals Request | [TD-TC-035450.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035450.step1.return.json), [TD-TC-035450.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035450.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-035178 | - | [TD-TC-035178.step1.purchase.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035178.step1.purchase.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-035178 | - | [TD-TC-035178.step1.purchase.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035178.step1.purchase.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=7D310221FEAC0F9D, 9F36=FEE2, 9F37=6EEC0EFD, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-035449 | - | [TD-TC-035449.step1.return.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035449.step1.return.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-035449 | - | [TD-TC-035449.step1.return.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035449.step1.return.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=FFBA3A518DE9B7B1, 9F36=8FF6, 9F37=61267A00, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-035458 | - | [TD-TC-035458.step1.return.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035458.step1.return.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-035458 | - | [TD-TC-035458.step1.return.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035458.step1.return.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=D5E93437A12E22C3, 9F36=49FA, 9F37=AF62AB2D, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-035458 | - | [TD-TC-035458.step1.return.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035458.step1.return.json#L54) → `EMV Request Data Segment → EMVChipData` | `22 tags, CVM 9F34 = 5E0302` | Contactless chip data reuses the contact tag set |
| TC-035575 | - | [TD-TC-035575.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035575.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-035575 | - | [TD-TC-035575.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035575.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=C96AD053157201A1, 9F36=06F6, 9F37=F4CE6A03, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-035166 | - | [TD-TC-035166.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035166.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-035166 | - | [TD-TC-035166.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035166.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=6AB0BB2AE64DD225, 9F36=C5F4, 9F37=BFEECCC7, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-035194 | - | [TD-TC-035194.step1.purchase.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035194.step1.purchase.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-035194 | - | [TD-TC-035194.step1.purchase.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035194.step1.purchase.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=22A773F4A26B2A05, 9F36=28C8, 9F37=D0A6899C, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-035179 | - | [TD-TC-035179.step1.purchase.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035179.step1.purchase.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-035179 | - | [TD-TC-035179.step1.purchase.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035179.step1.purchase.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=F846C8D7EA98F21D, 9F36=99A3, 9F37=3016D04B, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-035450 | - | [TD-TC-035450.step1.return.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035450.step1.return.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-035450 | - | [TD-TC-035450.step1.return.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035450.step1.return.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=CEA9BDF50F331D30, 9F36=8305, 9F37=72EF4021, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |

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

<a id="d9"></a>

## Defect 9: Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value)

**Priority:** Medium · **Kind:** Awaiting client input / run-time value · **Test cases:** 14 shown (364 in the run) · **Defect id:** I-12 (also in 27-11 (102 test cases))

<details><summary>All 364 test cases of the run with this defect (click to expand)</summary>

[TC-035166](#tc-035166), [TC-035167](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L2), [TC-035168](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L3), [TC-035169](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L4), [TC-035170](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L5), [TC-035171](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L6), [TC-035172](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L7), [TC-035173](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L8), [TC-035174](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L9), [TC-035175](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L10), [TC-035176](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L11), [TC-035177](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L12), [TC-035178](#tc-035178), [TC-035179](#tc-035179), [TC-035180](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L15), [TC-035181](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L16), [TC-035182](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L17), [TC-035183](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L18), [TC-035184](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L19), [TC-035185](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L20), [TC-035186](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L21), [TC-035187](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L22), [TC-035188](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L23), [TC-035189](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L24), [TC-035190](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L25), [TC-035191](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L26), [TC-035192](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L27), [TC-035193](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L28), [TC-035194](#tc-035194), [TC-035195](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L30), [TC-035196](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L31), [TC-035197](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L32), [TC-035198](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L33), [TC-035199](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L34), [TC-035200](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L35), [TC-035202](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L36), [TC-035203](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L37), [TC-035204](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L38), [TC-035205](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L39), [TC-035206](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L40), [TC-035207](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L41), [TC-035208](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L42), [TC-035209](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L43), [TC-035210](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L44), [TC-035211](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L45), [TC-035212](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L46), [TC-035213](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L47), [TC-035214](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L48), [TC-035215](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L49), [TC-035216](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L50), [TC-035217](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L51), [TC-035218](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L52), [TC-035219](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L53), [TC-035220](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L54), [TC-035221](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L55), [TC-035222](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L56), [TC-035223](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L57), [TC-035224](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L58), [TC-035225](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L59), [TC-035226](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L60), [TC-035227](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L61), [TC-035228](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L62), [TC-035229](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L63), [TC-035230](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L64), [TC-035231](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L65), [TC-035232](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L66), [TC-035233](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L67), [TC-035234](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L68), [TC-035235](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L69), [TC-035236](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L70), [TC-035238](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L71), [TC-035239](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L72), [TC-035240](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L73), [TC-035242](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L74), [TC-035243](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L75), [TC-035244](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L76), [TC-035245](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L77), [TC-035247](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L78), [TC-035248](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L79), [TC-035249](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L80), [TC-035250](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L81), [TC-035251](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L82), [TC-035252](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L83), [TC-035253](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L84), [TC-035254](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L85), [TC-035255](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L86), [TC-035257](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L87), [TC-035258](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L88), [TC-035259](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L89), [TC-035260](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L90), [TC-035261](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L91), [TC-035262](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L92), [TC-035263](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L93), [TC-035264](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L94), [TC-035265](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L95), [TC-035266](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L96), [TC-035267](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L97), [TC-035269](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L98), [TC-035270](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L99), [TC-035273](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L100), [TC-035274](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L101), [TC-035275](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L102), [TC-035276](#tc-035276), [TC-035277](#tc-035277), [TC-035278](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L105), [TC-035279](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L106), [TC-035281](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L107), [TC-035282](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L108), [TC-035283](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L109), [TC-035284](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L110), [TC-035286](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L111), [TC-035287](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L112), [TC-035288](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L113), [TC-035289](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L114), [TC-035290](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L115), [TC-035291](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L116), [TC-035292](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L117), [TC-035293](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L118), [TC-035294](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L119), [TC-035296](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L120), [TC-035297](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L121), [TC-035298](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L122), [TC-035299](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L123), [TC-035300](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L124), [TC-035301](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L125), [TC-035302](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L126), [TC-035303](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L127), [TC-035304](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L128), [TC-035305](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L129), [TC-035306](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L130), [TC-035308](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L131), [TC-035309](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L132), [TC-035312](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L133), [TC-035314](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L134), [TC-035315](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L135), [TC-035316](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L136), [TC-035317](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L137), [TC-035319](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L138), [TC-035320](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L139), [TC-035321](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L140), [TC-035322](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L141), [TC-035323](#tc-035323), [TC-035324](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L143), [TC-035325](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L144), [TC-035326](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L145), [TC-035327](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L146), [TC-035329](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L147), [TC-035330](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L148), [TC-035331](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L149), [TC-035332](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L150), [TC-035333](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L151), [TC-035334](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L152), [TC-035335](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L153), [TC-035336](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L154), [TC-035337](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L155), [TC-035338](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L156), [TC-035339](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L157), [TC-035341](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L158), [TC-035342](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L159), [TC-035345](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L160), [TC-035347](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L161), [TC-035348](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L162), [TC-035349](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L163), [TC-035350](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L164), [TC-035352](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L165), [TC-035353](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L166), [TC-035354](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L167), [TC-035355](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L168), [TC-035356](#tc-035356), [TC-035357](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L170), [TC-035358](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L171), [TC-035359](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L172), [TC-035360](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L173), [TC-035362](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L174), [TC-035363](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L175), [TC-035364](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L176), [TC-035365](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L177), [TC-035366](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L178), [TC-035367](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L179), [TC-035368](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L180), [TC-035369](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L181), [TC-035370](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L182), [TC-035371](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L183), [TC-035372](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L184), [TC-035374](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L185), [TC-035375](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L186), [TC-035378](#tc-035378), [TC-035380](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L188), [TC-035381](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L189), [TC-035382](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L190), [TC-035383](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L191), [TC-035385](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L192), [TC-035386](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L193), [TC-035387](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L194), [TC-035388](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L195), [TC-035389](#tc-035389), [TC-035390](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L197), [TC-035391](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L198), [TC-035392](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L199), [TC-035393](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L200), [TC-035394](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L201), [TC-035395](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L202), [TC-035396](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L203), [TC-035397](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L204), [TC-035398](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L205), [TC-035399](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L206), [TC-035400](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L207), [TC-035401](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L208), [TC-035402](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L209), [TC-035403](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L210), [TC-035404](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L211), [TC-035405](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L212), [TC-035406](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L213), [TC-035410](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L214), [TC-035411](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L215), [TC-035413](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L216), [TC-035414](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L217), [TC-035415](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L218), [TC-035416](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L219), [TC-035418](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L220), [TC-035419](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L221), [TC-035420](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L222), [TC-035421](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L223), [TC-035422](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L224), [TC-035423](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L225), [TC-035424](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L226), [TC-035425](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L227), [TC-035426](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L228), [TC-035428](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L229), [TC-035429](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L230), [TC-035430](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L231), [TC-035431](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L232), [TC-035432](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L233), [TC-035433](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L234), [TC-035434](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L235), [TC-035435](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L236), [TC-035436](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L237), [TC-035437](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L238), [TC-035438](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L239), [TC-035440](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L240), [TC-035441](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L241), [TC-035444](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L242), [TC-035445](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L243), [TC-035446](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L244), [TC-035447](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L245), [TC-035448](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L246), [TC-035449](#tc-035449), [TC-035450](#tc-035450), [TC-035451](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L249), [TC-035453](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L250) and 114 more - every one is in [Defects_in_the_run.csv](Defects_in_the_run.csv)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-035323](#tc-035323) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L142)) | `pending_sme` | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-035323.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035323.step1.purchase.json), [TD-TC-035323.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035323.step2.reversal.json) |
| [TC-035356](#tc-035356) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L169)) | `pending_sme` | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-035356.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035356.step1.purchase.json), [TD-TC-035356.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035356.step2.reversal.json) |
| [TC-035178](#tc-035178) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L13)) | `pending_sme` | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-035178.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035178.step1.purchase.json), [TD-TC-035178.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035178.step2.reversal.json) |
| [TC-035389](#tc-035389) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L196)) | `pending_sme` | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-035389.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035389.step1.purchase.json), [TD-TC-035389.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035389.step2.reversal.json) |
| [TC-035449](#tc-035449) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L247)) | `pending_sme` | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return -> Void of a Merchandise Return -> Totals Request | [TD-TC-035449.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035449.step1.return.json), [TD-TC-035449.step2.void-return.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035449.step2.void-return.json), [TD-TC-035449.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035449.step3.totals.json) |
| [TC-035458](#tc-035458) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L255)) | `pending_sme` | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return -> Void of a Merchandise Return -> Totals Request | [TD-TC-035458.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035458.step1.return.json), [TD-TC-035458.step2.void-return.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035458.step2.void-return.json), [TD-TC-035458.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035458.step3.totals.json) |
| [TC-035276](#tc-035276) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L103)) | `pending_sme` | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm) | Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 Bank of America/Deluxe EBT card (transaction not supported) -> declined | [TD-TC-035276.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035276.json) |
| [TC-035575](#tc-035575) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L357)) | `pending_sme` | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture EBT Data Segment omitted where requires it → declined | EBT Data Segment (segment 103) omitted where p.407 requires it | [TD-TC-035575.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035575.json) |
| [TC-035166](#tc-035166) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L1)) | `pending_sme` | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved | Happy path: Purchase/Capture approved | [TD-TC-035166.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035166.json) |
| [TC-035194](#tc-035194) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L29)) | `pending_sme` | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture approved -> Totals Request | [TD-TC-035194.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035194.step1.purchase.json), [TD-TC-035194.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035194.step2.totals.json) |
| [TC-035277](#tc-035277) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L104)) | `pending_sme` | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → approved | Happy path: Cancellation as described on p.85 (support to confirm) | [TD-TC-035277.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035277.json) |
| [TC-035378](#tc-035378) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L187)) | `pending_sme` | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Credential on File Purchase/Capture → approved | Happy path: Purchase/Capture approved | [TD-TC-035378.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035378.json) |
| + 2 more: [TC-035179](#tc-035179), [TC-035450](#tc-035450) | | | | |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-035323 | 1 | [TD-TC-035323.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035323.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | `5560910391128189` | Declared stand-in (awaiting_client_value): Account Number |
| TC-035323 | 1 | [TD-TC-035323.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035323.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `0928` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-035323 | 1 | [TD-TC-035323.step1.purchase.json line 16](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035323.step1.purchase.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | `2801BBB04EE0D2F865FE550755F94021D4E7` | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data |
| TC-035323 | 2 | [TD-TC-035323.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035323.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | `5560910391128189` | Declared stand-in (awaiting_client_value): Account Number |
| TC-035323 | 2 | [TD-TC-035323.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035323.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `0928` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-035356 | 1 | [TD-TC-035356.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035356.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | `5560958292057452` | Declared stand-in (awaiting_client_value): Account Number |
| TC-035356 | 1 | [TD-TC-035356.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035356.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `1230` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-035356 | 1 | [TD-TC-035356.step1.purchase.json line 16](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035356.step1.purchase.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | `D2B411EC8B6E42A5F2C86D706A80B0A0DE5D` | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data |
| TC-035356 | 2 | [TD-TC-035356.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035356.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | `5560958292057452` | Declared stand-in (awaiting_client_value): Account Number |
| TC-035356 | 2 | [TD-TC-035356.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035356.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `1230` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-035178 | 1 | [TD-TC-035178.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035178.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | `5533050302624366` | Declared stand-in (awaiting_client_value): Account Number |
| TC-035178 | 1 | [TD-TC-035178.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035178.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `27012012214821665010` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-035178 | 1 | [TD-TC-035178.step1.purchase.json line 16](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035178.step1.purchase.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | `55AE774ED96A24495AC23598EFBACC2CA77A` | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data |
| TC-035178 | 2 | [TD-TC-035178.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035178.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | `5533050302624366` | Declared stand-in (awaiting_client_value): Account Number |
| TC-035178 | 2 | [TD-TC-035178.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035178.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `2701` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-035389 | 1 | [TD-TC-035389.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035389.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | `5560990705976192` | Declared stand-in (awaiting_client_value): Account Number |
| TC-035389 | 1 | [TD-TC-035389.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035389.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `0632` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-035389 | 1 | [TD-TC-035389.step1.purchase.json line 16](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035389.step1.purchase.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | `0466F3CB2115A099D25A69710FF59BF98F64` | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data |
| TC-035389 | 2 | [TD-TC-035389.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035389.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | `5560990705976192` | Declared stand-in (awaiting_client_value): Account Number |
| TC-035389 | 2 | [TD-TC-035389.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035389.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `0632` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-035449 | 1 | [TD-TC-035449.step1.return.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035449.step1.return.json#L14) → `Standard Message Data Segment → AccountNumber` | `5565060648201655` | Declared stand-in (awaiting_client_value): Account Number |
| TC-035449 | 1 | [TD-TC-035449.step1.return.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035449.step1.return.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `31032010811816140010` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-035449 | 1 | [TD-TC-035449.step1.return.json line 16](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035449.step1.return.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | `A1C9D6F67A0D83724D7589DADBF39F316DE7` | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data |
| TC-035449 | 2 | [TD-TC-035449.step2.void-return.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035449.step2.void-return.json#L14) → `Standard Message Data Segment → AccountNumber` | `5565060648201655` | Declared stand-in (awaiting_client_value): Account Number |
| + 10 more with the same kind of finding: [TC-035449](#tc-035449), [TC-035458](#tc-035458), [TC-035276](#tc-035276), [TC-035575](#tc-035575), [TC-035166](#tc-035166), [TC-035194](#tc-035194), [TC-035277](#tc-035277), [TC-035378](#tc-035378), [TC-035179](#tc-035179), [TC-035450](#tc-035450) | | | | |

### Expected behavior

- Client to supply the value; recalculate the segment length when it is filled in.

### Why it matters

- Declared stand-in: test_data_meta/TD-TC-035323.step1.purchase.meta.json lists AccountNumber = '5560910391128189' as awaiting_client_value. The validator reported D-09 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5560910391128189'.
- Declared stand-in: test_data_meta/TD-TC-035323.step1.purchase.meta.json lists CardDiscretionaryBlockData = '0928' as awaiting_client_value (replaced by data read from the card (p.371) of the client's test card, together with its Account Number). The validator reported D-09 X_TD_DIFFERS_FROM_TC: Card Discretionary Block Data is sent although the test case omits it - The test case leaves Card Discretionary Block Data out (method awaiting_client_value), but the file sends '0928'.
- Declared stand-in: test_data_meta/TD-TC-035323.step1.purchase.meta.json lists EncryptedPINBlockData = '2801BBB04EE0D2F865FE550755F94021D4E7' as awaiting_client_value (replaced by DUKPT PIN block from the client's EBT test card and key; not required for a completion (p.382)). The validator reported D-09 X_TD_DIFFERS_FROM_TC: Encrypted PIN Block Data is sent although the test case omits it - The test case leaves Encrypted PIN Block Data out (method awaiting_client_value), but the file sends '2801BBB04EE0D2F865FE550755F94021D4E7'.
- Declared stand-in: test_data_meta/TD-TC-035323.step2.reversal.meta.json lists AccountNumber = '5560910391128189' as awaiting_client_value. The validator reported D-09 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5560910391128189'.
- Declared stand-in: test_data_meta/TD-TC-035323.step2.reversal.meta.json lists CardDiscretionaryBlockData = '0928' as awaiting_client_value (replaced by expiration date YYMM (follow-on, p.105) of the client's test card, together with its Account Number). The validator reported D-09 X_TD_DIFFERS_FROM_TC: Card Discretionary Block Data is sent although the test case omits it - The test case leaves Card Discretionary Block Data out (method awaiting_client_value), but the file sends '0928'.
- Declared stand-in: test_data_meta/TD-TC-035356.step1.purchase.meta.json lists EncryptedPINBlockData = 'D2B411EC8B6E42A5F2C86D706A80B0A0DE5D' as awaiting_client_value (replaced by DUKPT PIN block from the client's EBT test card and key; not required for a completion (p.382)). The validator reported D-09 X_TD_DIFFERS_FROM_TC: Encrypted PIN Block Data is sent although the test case omits it - The test case leaves Encrypted PIN Block Data out (method awaiting_client_value), but the file sends 'D2B411EC8B6E42A5F2C86D706A80B0A0DE5D'.
- Declared stand-in: test_data_meta/TD-TC-035178.step1.purchase.meta.json lists EncryptedPINBlockData = '55AE774ED96A24495AC23598EFBACC2CA77A' as awaiting_client_value (replaced by DUKPT PIN block from the client's EBT test card and key; not required for a completion (p.382)). The validator reported D-09 X_TD_DIFFERS_FROM_TC: Encrypted PIN Block Data is sent although the test case omits it - The test case leaves Encrypted PIN Block Data out (method awaiting_client_value), but the file sends '55AE774ED96A24495AC23598EFBACC2CA77A'.
- Declared stand-in: test_data_meta/TD-TC-035389.step1.purchase.meta.json lists EncryptedPINBlockData = '0466F3CB2115A099D25A69710FF59BF98F64' as awaiting_client_value (replaced by DUKPT PIN block from the client's EBT test card and key; not required for a completion (p.382)). The validator reported D-09 X_TD_DIFFERS_FROM_TC: Encrypted PIN Block Data is sent although the test case omits it - The test case leaves Encrypted PIN Block Data out (method awaiting_client_value), but the file sends '0466F3CB2115A099D25A69710FF59BF98F64'.
- Declared stand-in: test_data_meta/TD-TC-035449.step1.return.meta.json lists AccountNumber = '5565060648201655' as awaiting_client_value. The validator reported D-06 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5565060648201655'.
- Declared stand-in: test_data_meta/TD-TC-035449.step1.return.meta.json lists CardDiscretionaryBlockData = '31032010811816140010' as awaiting_client_value (replaced by data read from the card (p.371) of the client's test card, together with its Account Number). The validator reported D-06 X_TD_DIFFERS_FROM_TC: Card Discretionary Block Data is sent although the test case omits it - The test case leaves Card Discretionary Block Data out (method awaiting_client_value), but the file sends '31032010811816140010'.
- Declared stand-in: test_data_meta/TD-TC-035449.step1.return.meta.json lists EncryptedPINBlockData = 'A1C9D6F67A0D83724D7589DADBF39F316DE7' as awaiting_client_value (replaced by DUKPT PIN block from the client's EBT test card and key; not required for a completion (p.382)). The validator reported D-06 X_TD_DIFFERS_FROM_TC: Encrypted PIN Block Data is sent although the test case omits it - The test case leaves Encrypted PIN Block Data out (method awaiting_client_value), but the file sends 'A1C9D6F67A0D83724D7589DADBF39F316DE7'.
- Declared stand-in: test_data_meta/TD-TC-035449.step2.void-return.meta.json lists AccountNumber = '5565060648201655' as awaiting_client_value. The validator reported D-06 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5565060648201655'.
- Declared stand-in: test_data_meta/TD-TC-035449.step2.void-return.meta.json lists CardDiscretionaryBlockData = '3103' as awaiting_client_value (replaced by expiration date YYMM (follow-on, p.105) of the client's test card, together with its Account Number). The validator reported D-06 X_TD_DIFFERS_FROM_TC: Card Discretionary Block Data is sent although the test case omits it - The test case leaves Card Discretionary Block Data out (method awaiting_client_value), but the file sends '3103'.
- Declared stand-in: test_data_meta/TD-TC-035458.step1.return.meta.json lists EncryptedPINBlockData = 'B133DB142A2A9D7A78C9718A0E056917D443' as awaiting_client_value (replaced by DUKPT PIN block from the client's EBT test card and key; not required for a completion (p.382)). The validator reported D-06 X_TD_DIFFERS_FROM_TC: Encrypted PIN Block Data is sent although the test case omits it - The test case leaves Encrypted PIN Block Data out (method awaiting_client_value), but the file sends 'B133DB142A2A9D7A78C9718A0E056917D443'.
- Declared stand-in: test_data_meta/TD-TC-035276.meta.json lists AccountNumber = '5564056782972771' as awaiting_client_value. The validator reported D-09 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5564056782972771'.
- Declared stand-in: test_data_meta/TD-TC-035276.meta.json lists CardDiscretionaryBlockData = '2910' as awaiting_client_value (replaced by expiration date YYMM (follow-on, p.105) of the client's test card, together with its Account Number). The validator reported D-09 X_TD_DIFFERS_FROM_TC: Card Discretionary Block Data is sent although the test case omits it - The test case leaves Card Discretionary Block Data out (method awaiting_client_value), but the file sends '2910'.
- Declared stand-in: test_data_meta/TD-TC-035575.meta.json lists CardDiscretionaryBlockData = '28122014390422312110' as awaiting_client_value (replaced by data read from the card (p.371) of the client's test card, together with its Account Number). The validator reported D-09 X_TD_DIFFERS_FROM_TC: Card Discretionary Block Data is sent although the test case omits it - The test case leaves Card Discretionary Block Data out (method awaiting_client_value), but the file sends '28122014390422312110'.
- Declared stand-in: test_data_meta/TD-TC-035575.meta.json lists EncryptedPINBlockData = '5244D61B4B117ABBCCAC2704AB8268C3FEDD' as awaiting_client_value (replaced by DUKPT PIN block from the client's EBT test card and key; not required for a completion (p.382)). The validator reported D-09 X_TD_DIFFERS_FROM_TC: Encrypted PIN Block Data is sent although the test case omits it - The test case leaves Encrypted PIN Block Data out (method awaiting_client_value), but the file sends '5244D61B4B117ABBCCAC2704AB8268C3FEDD'.
- Declared stand-in: test_data_meta/TD-TC-035166.meta.json lists EncryptedPINBlockData = '868F9352EB677F590007AF3F6D7494D49520' as awaiting_client_value (replaced by DUKPT PIN block from the client's EBT test card and key; not required for a completion (p.382)). The validator reported D-06 X_TD_DIFFERS_FROM_TC: Encrypted PIN Block Data is sent although the test case omits it - The test case leaves Encrypted PIN Block Data out (method awaiting_client_value), but the file sends '868F9352EB677F590007AF3F6D7494D49520'.
- Declared stand-in: test_data_meta/TD-TC-035194.step1.purchase.meta.json lists EncryptedPINBlockData = '06A6CAE03E7DE2C7D03ED7643F1503876691' as awaiting_client_value (replaced by DUKPT PIN block from the client's EBT test card and key; not required for a completion (p.382)). The validator reported D-06 X_TD_DIFFERS_FROM_TC: Encrypted PIN Block Data is sent although the test case omits it - The test case leaves Encrypted PIN Block Data out (method awaiting_client_value), but the file sends '06A6CAE03E7DE2C7D03ED7643F1503876691'.
- Declared stand-in: test_data_meta/TD-TC-035378.meta.json lists EncryptedPINBlockData = 'C36403EC7BF1CF0D6D9A3D12DC3884298337' as awaiting_client_value (replaced by DUKPT PIN block from the client's EBT test card and key; not required for a completion (p.382)). The validator reported D-06 X_TD_DIFFERS_FROM_TC: Encrypted PIN Block Data is sent although the test case omits it - The test case leaves Encrypted PIN Block Data out (method awaiting_client_value), but the file sends 'C36403EC7BF1CF0D6D9A3D12DC3884298337'.
- Declared stand-in: test_data_meta/TD-TC-035179.step1.purchase.meta.json lists EncryptedPINBlockData = '4C6DF78D1E01CC61972A7EBFD75EF0FEDDDE' as awaiting_client_value (replaced by DUKPT PIN block from the client's EBT test card and key; not required for a completion (p.382)). The validator reported D-09 X_TD_DIFFERS_FROM_TC: Encrypted PIN Block Data is sent although the test case omits it - The test case leaves Encrypted PIN Block Data out (method awaiting_client_value), but the file sends '4C6DF78D1E01CC61972A7EBFD75EF0FEDDDE'.
- Declared stand-in: test_data_meta/TD-TC-035450.step1.return.meta.json lists EncryptedPINBlockData = '26F4907DBEFE3623BB1C997424CB5AEB6796' as awaiting_client_value (replaced by DUKPT PIN block from the client's EBT test card and key; not required for a completion (p.382)). The validator reported D-06 X_TD_DIFFERS_FROM_TC: Encrypted PIN Block Data is sent although the test case omits it - The test case leaves Encrypted PIN Block Data out (method awaiting_client_value), but the file sends '26F4907DBEFE3623BB1C997424CB5AEB6796'.

### Acceptance criteria

- Client to supply the value; recalculate the segment length when it is filled in.

**Test data excerpt - [TC-035323](#tc-035323), step 1, `TD-TC-035323.step1.purchase.json` (selected fields, actual then expected):**

```jsonc
// actual - line 14
"AccountNumber": "5560910391128189",
// expected
"AccountNumber": "5560910391128189",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
// actual - line 15
"CardDiscretionaryBlockData": "0928",
// expected
"CardDiscretionaryBlockData": "0928",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
// actual - line 16
"EncryptedPINBlockData": "2801BBB04EE0D2F865FE550755F94021D4E7",
// expected
"EncryptedPINBlockData": "2801BBB04EE0D2F865FE550755F94021D4E7",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
```

<a id="d10"></a>

## Defect 10: Expiry format for stored credentials (entry mode 10) not stated

**Priority:** Medium · **Kind:** To confirm with BUYPASS / SME · **Test cases:** 2 shown (37 in the run) · **Defect id:** S-01 (also in 27-11 (95 test cases))

<details><summary>All 37 test cases of the run with this defect (click to expand)</summary>

[TC-035378](#tc-035378), [TC-035380](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L188), [TC-035381](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L189), [TC-035382](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L190), [TC-035383](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L191), [TC-035385](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L192), [TC-035386](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L193), [TC-035387](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L194), [TC-035388](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L195), [TC-035389](#tc-035389), [TC-035390](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L197), [TC-035391](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L198), [TC-035392](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L199), [TC-035393](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L200), [TC-035394](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L201), [TC-035395](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L202), [TC-035396](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L203), [TC-035397](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L204), [TC-035398](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L205), [TC-035399](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L206), [TC-035400](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L207), [TC-035401](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L208), [TC-035402](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L209), [TC-035403](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L210), [TC-035404](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L211), [TC-035405](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L212), [TC-035406](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L213), [TC-035410](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L214), [TC-035495](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L287), [TC-035496](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L288), [TC-035497](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L289), [TC-035498](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L290), [TC-035499](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L291), [TC-035500](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L292), [TC-035501](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L293), [TC-035531](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L315), [TC-035532](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L316)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-035389](#tc-035389) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L196)) | `pending_sme` | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-035389.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035389.step1.purchase.json), [TD-TC-035389.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035389.step2.reversal.json) |
| [TC-035378](#tc-035378) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L187)) | `pending_sme` | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Credential on File Purchase/Capture → approved | Happy path: Purchase/Capture approved | [TD-TC-035378.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035378.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-035389 | - | Card Discretionary Block Data (entry mode 10 steps) | `0632` | Expiry format for stored credentials is not stated |
| TC-035378 | - | Card Discretionary Block Data (entry mode 10 steps) | `0431` | Expiry format for stored credentials is not stated |

### Expected behavior

- Confirm the expiry format for entry mode 10 with BUYPASS.

### Why it matters

- The stored-credential steps send the expiry as MMYY, the format for manually entered cards. ATL105 also says that card data the merchant stored is sent as Account Number = YYMM. Entry mode 10 uses stored credentials, and the spec does not say which of the two applies.

### Acceptance criteria

- Confirm with BUYPASS.

**Specification reference (ATL105, word for word):**

- Element 12 Card Discretionary Block Data (Chapter 13), PDF p.372 (printed 13-32): "For a card whose number has been manually entered, the expiration date is in MMYY format" ([ATL105 text line 21761](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L21761))
- Section 10.1.8.2 Track Support Requirements, PDF p.94 (printed 10-15): "The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date (Storage format – YYMM)." ([ATL105 text line 4564](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L4564))

<a id="d11"></a>

## Defect 11: Expected Response Code not stated for a step, or several codes accepted

**Priority:** Medium · **Kind:** Test case issue to correct · **Test cases:** 4 shown (150 in the run) · **Defect id:** C-04 (also in 27-11 (299 test cases))

<details><summary>All 150 test cases of the run with this defect (click to expand)</summary>

[TC-035186](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L21), [TC-035187](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L22), [TC-035188](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L23), [TC-035190](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L25), [TC-035191](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L26), [TC-035192](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L27), [TC-035193](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L28), [TC-035224](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L58), [TC-035225](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L59), [TC-035226](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L60), [TC-035228](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L62), [TC-035229](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L63), [TC-035230](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L64), [TC-035231](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L65), [TC-035239](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L72), [TC-035259](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L89), [TC-035260](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L90), [TC-035261](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L91), [TC-035263](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L93), [TC-035264](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L94), [TC-035265](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L95), [TC-035266](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L96), [TC-035277](#tc-035277), [TC-035278](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L105), [TC-035298](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L122), [TC-035299](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L123), [TC-035300](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L124), [TC-035302](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L126), [TC-035303](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L127), [TC-035304](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L128), [TC-035305](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L129), [TC-035331](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L149), [TC-035332](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L150), [TC-035333](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L151), [TC-035335](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L153), [TC-035336](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L154), [TC-035337](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L155), [TC-035338](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L156), [TC-035364](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L176), [TC-035365](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L177), [TC-035366](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L178), [TC-035368](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L180), [TC-035369](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L181), [TC-035370](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L182), [TC-035371](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L183), [TC-035396](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L203), [TC-035397](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L204), [TC-035398](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L205), [TC-035400](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L207), [TC-035401](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L208), [TC-035402](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L209), [TC-035403](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L210), [TC-035430](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L231), [TC-035431](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L232), [TC-035432](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L233), [TC-035434](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L235), [TC-035435](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L236), [TC-035436](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L237), [TC-035437](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L238), [TC-035444](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L242), [TC-035445](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L243), [TC-035446](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L244), [TC-035447](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L245), [TC-035448](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L246), [TC-035449](#tc-035449), [TC-035450](#tc-035450), [TC-035451](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L249), [TC-035453](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L250), [TC-035454](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L251), [TC-035455](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L252), [TC-035456](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L253), [TC-035457](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L254), [TC-035458](#tc-035458), [TC-035459](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L256), [TC-035460](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L257), [TC-035462](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L258), [TC-035463](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L259), [TC-035464](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L260), [TC-035465](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L261), [TC-035466](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L262), [TC-035467](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L263), [TC-035468](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L264), [TC-035469](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L265), [TC-035471](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L266), [TC-035472](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L267), [TC-035473](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L268), [TC-035474](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L269), [TC-035475](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L270), [TC-035476](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L271), [TC-035477](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L272), [TC-035479](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L273), [TC-035480](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L274), [TC-035481](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L275), [TC-035482](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L276), [TC-035483](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L277), [TC-035484](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L278), [TC-035485](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L279), [TC-035487](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L280), [TC-035488](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L281), [TC-035489](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L282), [TC-035490](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L283), [TC-035491](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L284), [TC-035492](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L285), [TC-035493](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L286), [TC-035495](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L287), [TC-035496](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L288), [TC-035497](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L289), [TC-035498](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L290), [TC-035499](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L291), [TC-035500](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L292), [TC-035501](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L293), [TC-035503](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L294), [TC-035504](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L295), [TC-035505](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L296), [TC-035506](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L297), [TC-035507](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L298), [TC-035508](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L299), [TC-035509](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L300), [TC-035511](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L301), [TC-035512](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L302), [TC-035513](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L303), [TC-035515](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L304), [TC-035516](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L305), [TC-035517](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L306), [TC-035519](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L307), [TC-035520](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L308), [TC-035522](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L309), [TC-035523](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L310), [TC-035525](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L311), [TC-035526](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L312), [TC-035528](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L313), [TC-035529](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L314), [TC-035531](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L315), [TC-035532](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L316), [TC-035534](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L317), [TC-035535](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L318), [TC-035545](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L327), [TC-035548](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L330), [TC-035551](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L333), [TC-035553](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L335), [TC-035555](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L337), [TC-035557](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L339), [TC-035559](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L341), [TC-035560](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L342), [TC-035561](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L343), [TC-035562](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L344), [TC-035563](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L345), [TC-035564](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L346), [TC-035565](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L347), [TC-035566](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L348)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-035449](#tc-035449) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L247)) | `pending_sme` | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return -> Void of a Merchandise Return -> Totals Request | [TD-TC-035449.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035449.step1.return.json), [TD-TC-035449.step2.void-return.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035449.step2.void-return.json), [TD-TC-035449.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035449.step3.totals.json) |
| [TC-035458](#tc-035458) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L255)) | `pending_sme` | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return -> Void of a Merchandise Return -> Totals Request | [TD-TC-035458.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035458.step1.return.json), [TD-TC-035458.step2.void-return.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035458.step2.void-return.json), [TD-TC-035458.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035458.step3.totals.json) |
| [TC-035277](#tc-035277) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L104)) | `pending_sme` | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → approved | Happy path: Cancellation as described on p.85 (support to confirm) | [TD-TC-035277.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035277.json) |
| [TC-035450](#tc-035450) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L248)) | `pending_sme` | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return approved -> Totals Request | [TD-TC-035450.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035450.step1.return.json), [TD-TC-035450.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035450.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-035449 | - | test case record [test_cases.jsonl line 247](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L247) → `step 1 expected_response` | `step 1 expected_response` = `null` | The test case does not state the expected Response Code |
| TC-035458 | - | test case record [test_cases.jsonl line 255](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L255) → `step 1 expected_response` | `step 1 expected_response` = `null` | The test case does not state the expected Response Code |
| TC-035277 | - | test case record [test_cases.jsonl line 104](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L104) → `expected_response.response_code (step 1)` | `expected_response.response_code (step 1)` = `null` | The test case accepts several Response Codes instead of one |
| TC-035450 | - | test case record [test_cases.jsonl line 248](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L248) → `step 1 expected_response` | `step 1 expected_response` = `null` | The test case does not state the expected Response Code |

### Expected behavior

- State the expected Response Code for this transaction type (from BUYPASS or a reference run).
- State the one expected Response Code for this transaction type (from BUYPASS or a reference run).

### Why it matters

- The expected response is left open ('?'), so a run cannot pass or fail on the Response Code. Element 83 has a separate approval code for each kind of transaction.
- The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the cancellation step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns.

### Acceptance criteria

- State the expected Response Code (from BUYPASS or a reference run).

**Specification reference (ATL105, word for word):**

- Element 83 Response Code (Chapter 13), PDF p.404 (printed 13-64): "0 Approved—Purchase/Capture" ([ATL105 text line 23207](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L23207))
- Element 83 Response Code (Chapter 13), PDF p.404 (printed 13-64): "2 Approved—Authorization only" ([ATL105 text line 23210](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L23210))

<a id="d12"></a>

## Defect 12: Totals Request device versions are generated placeholders

**Priority:** Medium · **Kind:** Awaiting client input / run-time value · **Test cases:** 4 shown (40 in the run) · **Defect id:** I-05 (also in 27-11 (74 test cases))

<details><summary>All 40 test cases of the run with this defect (click to expand)</summary>

[TC-035193](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L28), [TC-035194](#tc-035194), [TC-035231](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L65), [TC-035232](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L66), [TC-035266](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L96), [TC-035267](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L97), [TC-035305](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L129), [TC-035306](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L130), [TC-035338](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L156), [TC-035339](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L157), [TC-035371](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L183), [TC-035372](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L184), [TC-035403](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L210), [TC-035404](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L211), [TC-035437](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L238), [TC-035438](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L239), [TC-035449](#tc-035449), [TC-035450](#tc-035450), [TC-035458](#tc-035458), [TC-035459](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L256), [TC-035468](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L264), [TC-035469](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L265), [TC-035476](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L271), [TC-035477](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L272), [TC-035484](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L278), [TC-035485](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L279), [TC-035492](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L285), [TC-035493](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L286), [TC-035500](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L292), [TC-035501](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L293), [TC-035508](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L299), [TC-035509](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L300), [TC-035512](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L302), [TC-035516](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L305), [TC-035520](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L308), [TC-035523](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L310), [TC-035526](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L312), [TC-035529](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L314), [TC-035532](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L316), [TC-035535](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L318)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-035449](#tc-035449) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L247)) | `pending_sme` | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return -> Void of a Merchandise Return -> Totals Request | [TD-TC-035449.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035449.step1.return.json), [TD-TC-035449.step2.void-return.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035449.step2.void-return.json), [TD-TC-035449.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035449.step3.totals.json) |
| [TC-035458](#tc-035458) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L255)) | `pending_sme` | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return -> Void of a Merchandise Return -> Totals Request | [TD-TC-035458.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035458.step1.return.json), [TD-TC-035458.step2.void-return.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035458.step2.void-return.json), [TD-TC-035458.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035458.step3.totals.json) |
| [TC-035194](#tc-035194) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L29)) | `pending_sme` | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture approved -> Totals Request | [TD-TC-035194.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035194.step1.purchase.json), [TD-TC-035194.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035194.step2.totals.json) |
| [TC-035450](#tc-035450) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L248)) | `pending_sme` | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return approved -> Totals Request | [TD-TC-035450.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035450.step1.return.json), [TD-TC-035450.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035450.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-035449 | 3 | [TD-TC-035449.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035449.step3.totals.json#L5) → `Totals Data Segment` | `6JI9MNHO, 66W1PDM8, QOM2JO7A` | The device version fields of the Totals Request are generated values |
| TC-035458 | 3 | [TD-TC-035458.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035458.step3.totals.json#L5) → `Totals Data Segment` | `Q9LA42P7, SUZJ70JA, SMJXE7AA` | The device version fields of the Totals Request are generated values |
| TC-035194 | 2 | [TD-TC-035194.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035194.step2.totals.json#L5) → `Totals Data Segment` | `6XFMQP3D, 3U6ATXGM, HIW1Y2C8` | The device version fields of the Totals Request are generated values |
| TC-035450 | 2 | [TD-TC-035450.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035450.step2.totals.json#L5) → `Totals Data Segment` | `AT8E81SA, EE1MFV0K, N41DVHE7` | The device version fields of the Totals Request are generated values |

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

**Test data excerpt - [TC-035449](#tc-035449), step 3, `TD-TC-035449.step3.totals.json` (selected fields, actual then expected):**

```jsonc
// actual - line 5
"Totals Data Segment": {
// expected
"Totals Data Segment": {  // I-05: Use the versions of the certified device that runs the test.; D-01: Leave out the EF bucket and send Grand Total 00000000
```

<a id="d13"></a>

## Defect 13: Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts

**Priority:** Medium · **Kind:** To confirm with BUYPASS / SME · **Test cases:** 1 shown (8 in the run) · **Defect id:** S-06 (also in 27-11 (8 test cases))

<details><summary>All 8 test cases of the run with this defect (click to expand)</summary>

[TC-035450](#tc-035450), [TC-035459](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L256), [TC-035469](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L265), [TC-035477](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L272), [TC-035485](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L279), [TC-035493](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L286), [TC-035501](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L293), [TC-035509](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L300)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-035450](#tc-035450) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L248)) | `pending_sme` | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return approved -> Totals Request | [TD-TC-035450.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035450.step1.return.json), [TD-TC-035450.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035450.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-035450 | 2 | [TD-TC-035450.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035450.step2.totals.json#L5) → `Totals Data Segment` | `count 00001, amount 00000000, grand total 00000000` | The totals do not match the transactions of the flow |

### Expected behavior

- Confirm with BUYPASS how a negative net amount is reported in the Totals Request.

### Why it matters

- Section 9.2: a Merchandise Return increases the count and decreases the dollar amount, so the card bucket nets to count 00001 and amount -$15.00. Card Type Total Amount (Element 15) is a fixed-length unsigned 8-digit amount and ATL105 does not say how a negative net amount is sent; the file sends 00000000.

### Acceptance criteria

- Confirm with BUYPASS how a negative net amount is reported in the Totals Request.

**Specification reference (ATL105, word for word):**

- Section 9.2 Local Totals, PDF p.72 (printed 9-8): "A Merchandise Return increases the count and decreases the dollar amount for the corresponding category as well as the grand total." ([ATL105 text line 3733](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L3733))
- Element 15 Card Type Total Amount (Chapter 13), PDF p.374 (printed 13-34): "Fixed length of eight digits with two assumed decimal places" ([ATL105 text line 21868](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L21868))

**Test data excerpt - [TC-035450](#tc-035450), step 2, `TD-TC-035450.step2.totals.json` (selected fields, actual then expected):**

```jsonc
// actual - line 5
"Totals Data Segment": {
// expected
"Totals Data Segment": {  // I-05: Use the versions of the certified device that runs the test.; S-06: Confirm with BUYPASS how a negative net amount is reported in the Totals Request.
```

<a id="d14"></a>

## Defect 14: ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context

**Priority:** Low · **Kind:** Citation issue · **Test cases:** 1 shown (34 in the run) · **Defect id:** Q-03 (also in 27-11 (95 test cases))

<details><summary>All 34 test cases of the run with this defect (click to expand)</summary>

[TC-035167](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L2), [TC-035173](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L8), [TC-035174](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L9), [TC-035182](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L17), [TC-035204](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L38), [TC-035210](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L44), [TC-035211](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L45), [TC-035219](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L53), [TC-035240](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L73), [TC-035247](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L78), [TC-035255](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L86), [TC-035279](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L106), [TC-035286](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L111), [TC-035294](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L119), [TC-035312](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L133), [TC-035319](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L138), [TC-035327](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L146), [TC-035345](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L160), [TC-035352](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L165), [TC-035360](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L173), [TC-035378](#tc-035378), [TC-035385](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L192), [TC-035393](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L200), [TC-035411](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L215), [TC-035418](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L220), [TC-035426](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L228), [TC-035574](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L356), [TC-035576](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L358), [TC-035577](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L359), [TC-035578](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L360), [TC-035579](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L361), [TC-035580](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L362), [TC-035583](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L363), [TC-035585](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L365)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-035378](#tc-035378) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L187)) | `pending_sme` | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Credential on File Purchase/Capture → approved | Happy path: Purchase/Capture approved | [TD-TC-035378.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035378.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-035378 | - | test case record [test_cases.jsonl line 187](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L187) → `spec_basis[7]` | `spec_basis[7]` = `p.153: "stored credential POS Entry Mode value of '10'"` | The quote cited for p.153 is not word-for-word in ATL105 |

### Expected behavior

- Quote the text exactly as it appears on the page.

### Why it matters

- The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form.

**BA explanation:** "Some quotes the generator wrote into the test cases cite the wrong page, give no page, or are not ATL105 text. They do not change the request, but a reviewer following the citation will not find the rule."

### Acceptance criteria

- Every spec_basis quote is ATL105 text, word for word, on the cited page and about this transaction.

<a id="not-defects"></a>

## Not defects (shown so they are not raised again)

One row per kind of finding with its first example; each test case section below lists its own.

| Kind | Finding (first example) | Test cases | Actual | Where | Why it is correct |
|---|---|---|---|---|---|
| Information | Join Account Number and expiry with '=' in the wire message | [TC-035323](#tc-035323), [TC-035356](#tc-035356), [TC-035178](#tc-035178), [TC-035389](#tc-035389), [TC-035449](#tc-035449), [TC-035458](#tc-035458), [TC-035276](#tc-035276), [TC-035277](#tc-035277), [TC-035179](#tc-035179) | `5560910391128189 / 0928` | [TD-TC-035323.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035323.step2.reversal.json#L14), [TD-TC-035323.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035323.step2.reversal.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5560910391128189=0928. No change in the test data. |
| Intended violation of a negative test (correct) | Step 2: same sequence number as the original - check failed | [TC-035323](#tc-035323), [TC-035356](#tc-035356), [TC-035178](#tc-035178), [TC-035389](#tc-035389) | `000002` | [TD-TC-035323.step2.reversal.json line 22](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035323.step2.reversal.json#L22) → `Standard Message Data Segment → SequenceNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `353231`). |
| Intended violation of a negative test (correct) | Approval Number is empty | [TC-035276](#tc-035276) | `(empty)` | [TD-TC-035276.json line 23](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035276.json#L23) → `Standard Message Data Segment → ApprovalNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `Populate Approval Number.`). |
| Intended violation of a negative test (correct) | Step 2: same terminal as the original - check failed | [TC-035179](#tc-035179) | `JX41894821002` | [TD-TC-035179.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035179.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `JX41894821001`). |

<a id="test-data"></a>

## Test data - actual and expected, per test case

For each test case: its findings (actual value, where it is, what it should be), the test data as delivered (click to expand) and the expected test data - the same file with every change; each changed line ends with a `//` comment naming the defect id. Values in `<...>` must come from the client, BUYPASS or the previous response.

<a id="tc-035323"></a>

### TC-035323 (BR58_TS5_TC10) - Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined

**Test name:** BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm). **What the test does:** step 1 sends `0073` (POS Purchase/Capture), expected Response Code `0`; step 2 sends `8073` (Purchase reversal), expected Response Code `1`.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 142](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L142) · **Every field against ATL105:** [Result_MD_Folder/TC-035323.md](Result_MD_Folder/TC-035323.md) · **Step-by-step guide:** [TC-035323-Manual-Validation.md](Manual%20Validation/TC-035323-Manual-Validation.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Prompt Code is not valid | Test data defect | `0073` | [TD-TC-035323.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035323.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '073' = see Appendix E. |
| D-09 | Prompt Code is not valid | Test data defect | `8073` | [TD-TC-035323.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035323.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '8' = Purchase reversal; Card Type '073' = see Appendix E. |
| D-16 | Card Discretionary Block Data is not valid | Test data defect | `0928` | [TD-TC-035323.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035323.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `CardDiscretionaryBlockData` = `2809` - the expiry as YYMM (the original's MMYY `0928` with month and year swapped), as every follow-on transaction sends it. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-035323.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035323.step1.purchase.json#L9), [TD-TC-035323.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035323.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5560910391128189` | [TD-TC-035323.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035323.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `0928` | [TD-TC-035323.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035323.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data | Awaiting client input / run-time value | `2801BBB04EE0D2F865FE550755F94021D4E7` | [TD-TC-035323.step1.purchase.json line 16](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035323.step1.purchase.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5560910391128189` | [TD-TC-035323.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035323.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `0928` | [TD-TC-035323.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035323.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| N-01 | Step 2: same sequence number as the original - check failed | Intended violation of a negative test (correct) | `000002` | [TD-TC-035323.step2.reversal.json line 22](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035323.step2.reversal.json#L22) → `Standard Message Data Segment → SequenceNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `353231`). |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5560910391128189 / 0928` | [TD-TC-035323.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035323.step2.reversal.json#L14), [TD-TC-035323.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035323.step2.reversal.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5560910391128189=0928. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-035323.step1.purchase.json (click to expand)</summary>

```json
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "108",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "073"
      },
      "AccountNumber": "5560910391128189",
      "CardDiscretionaryBlockData": "0928",
      "EncryptedPINBlockData": "2801BBB04EE0D2F865FE550755F94021D4E7",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "353231",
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

<details open><summary>Test data - expected, step 1: TD-TC-035323.step1.purchase.json (changed lines end with //)</summary>

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "108",  // I-01: recalculate: 095 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {  // D-09: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '073' = see Appendix E.
        "TransactionType": "0",
        "CardType": "073"
      },
      "AccountNumber": "5560910391128189",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "0928",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "2801BBB04EE0D2F865FE550755F94021D4E7",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "353231",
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

<details><summary>Test data - actual, step 2: TD-TC-035323.step2.reversal.json (click to expand)</summary>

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
        "CardType": "073"
      },
      "AccountNumber": "5560910391128189",
      "CardDiscretionaryBlockData": "0928",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",
      "ApprovalNumber": "DDALFL",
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

<details open><summary>Test data - expected, step 2: TD-TC-035323.step2.reversal.json (changed lines end with //)</summary>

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
      "PromptCode": {  // D-09: A value that meets: Transaction Type '8' = Purchase reversal; Card Type '073' = see Appendix E.
        "TransactionType": "8",
        "CardType": "073"
      },
      "AccountNumber": "5560910391128189",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "2809",  // INFO: the wire message sends AccountNumber '=' this value: 5560910391128189=0928; D-16: expiry as YYMM - the original's MMYY 0928 with month and year swapped (follow-on transaction, Section 10.1.8.2); I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",  // N-01: different from step 1 ('353231') on purpose - the rule this negative test breaks; keep
      "ApprovalNumber": "DDALFL",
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

<a id="tc-035356"></a>

### TC-035356 (BR58_TS6_TC10) - Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined

**Test name:** BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm). **What the test does:** step 1 sends `0073` (POS Purchase/Capture), expected Response Code `0`; step 2 sends `8073` (Purchase reversal), expected Response Code `1`.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 169](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L169) · **Every field against ATL105:** [Result_MD_Folder/TC-035356.md](Result_MD_Folder/TC-035356.md) · **Step-by-step guide:** [TC-035356-Manual-Validation.md](Manual%20Validation/TC-035356-Manual-Validation.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Prompt Code is not valid | Test data defect | `0073` | [TD-TC-035356.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035356.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '073' = see Appendix E. |
| D-09 | Prompt Code is not valid | Test data defect | `8073` | [TD-TC-035356.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035356.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '8' = Purchase reversal; Card Type '073' = see Appendix E. |
| D-16 | Card Discretionary Block Data is not valid | Test data defect | `1230` | [TD-TC-035356.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035356.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `CardDiscretionaryBlockData` = `3012` - the expiry as YYMM (the original's MMYY `1230` with month and year swapped), as every follow-on transaction sends it. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-035356.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035356.step1.purchase.json#L9), [TD-TC-035356.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035356.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5560958292057452` | [TD-TC-035356.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035356.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `1230` | [TD-TC-035356.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035356.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data | Awaiting client input / run-time value | `D2B411EC8B6E42A5F2C86D706A80B0A0DE5D` | [TD-TC-035356.step1.purchase.json line 16](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035356.step1.purchase.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5560958292057452` | [TD-TC-035356.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035356.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `1230` | [TD-TC-035356.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035356.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| N-01 | Step 2: same sequence number as the original - check failed | Intended violation of a negative test (correct) | `000002` | [TD-TC-035356.step2.reversal.json line 22](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035356.step2.reversal.json#L22) → `Standard Message Data Segment → SequenceNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `353561`). |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5560958292057452 / 1230` | [TD-TC-035356.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035356.step2.reversal.json#L14), [TD-TC-035356.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035356.step2.reversal.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5560958292057452=1230. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-035356.step1.purchase.json (click to expand)</summary>

```json
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "108",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "073"
      },
      "AccountNumber": "5560958292057452",
      "CardDiscretionaryBlockData": "1230",
      "EncryptedPINBlockData": "D2B411EC8B6E42A5F2C86D706A80B0A0DE5D",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "353561",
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

<details open><summary>Test data - expected, step 1: TD-TC-035356.step1.purchase.json (changed lines end with //)</summary>

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "108",  // I-01: recalculate: 095 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {  // D-09: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '073' = see Appendix E.
        "TransactionType": "0",
        "CardType": "073"
      },
      "AccountNumber": "5560958292057452",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "1230",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "D2B411EC8B6E42A5F2C86D706A80B0A0DE5D",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "353561",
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

<details><summary>Test data - actual, step 2: TD-TC-035356.step2.reversal.json (click to expand)</summary>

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
        "CardType": "073"
      },
      "AccountNumber": "5560958292057452",
      "CardDiscretionaryBlockData": "1230",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",
      "ApprovalNumber": "1PF6ZH",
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

<details open><summary>Test data - expected, step 2: TD-TC-035356.step2.reversal.json (changed lines end with //)</summary>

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
      "PromptCode": {  // D-09: A value that meets: Transaction Type '8' = Purchase reversal; Card Type '073' = see Appendix E.
        "TransactionType": "8",
        "CardType": "073"
      },
      "AccountNumber": "5560958292057452",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "3012",  // INFO: the wire message sends AccountNumber '=' this value: 5560958292057452=1230; D-16: expiry as YYMM - the original's MMYY 1230 with month and year swapped (follow-on transaction, Section 10.1.8.2); I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",  // N-01: different from step 1 ('353561') on purpose - the rule this negative test breaks; keep
      "ApprovalNumber": "1PF6ZH",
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

<a id="tc-035178"></a>

### TC-035178 (BR58_TS1_TC16) - Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined

**Test name:** BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm). **What the test does:** step 1 sends `0073` (POS Purchase/Capture), expected Response Code `0`; step 2 sends `8073` (Purchase reversal), expected Response Code `1`.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 13](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L13) · **Every field against ATL105:** [Result_MD_Folder/TC-035178.md](Result_MD_Folder/TC-035178.md) · **Step-by-step guide:** [TC-035178-Manual-Validation.md](Manual%20Validation/TC-035178-Manual-Validation.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Prompt Code is not valid | Test data defect | `0073` | [TD-TC-035178.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035178.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '073' = see Appendix E. |
| D-09 | Prompt Code is not valid | Test data defect | `8073` | [TD-TC-035178.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035178.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '8' = Purchase reversal; Card Type '073' = see Appendix E. |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-035178.step1.purchase.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035178.step1.purchase.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=7D310221FEAC0F9D, 9F36=FEE2, 9F37=6EEC0EFD, 95=8000008000` | [TD-TC-035178.step1.purchase.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035178.step1.purchase.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-035178.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035178.step1.purchase.json#L9), [TD-TC-035178.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035178.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5533050302624366` | [TD-TC-035178.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035178.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `27012012214821665010` | [TD-TC-035178.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035178.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data | Awaiting client input / run-time value | `55AE774ED96A24495AC23598EFBACC2CA77A` | [TD-TC-035178.step1.purchase.json line 16](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035178.step1.purchase.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5533050302624366` | [TD-TC-035178.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035178.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `2701` | [TD-TC-035178.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035178.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| N-01 | Step 2: same sequence number as the original - check failed | Intended violation of a negative test (correct) | `000002` | [TD-TC-035178.step2.reversal.json line 22](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035178.step2.reversal.json#L22) → `Standard Message Data Segment → SequenceNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `351781`). |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5533050302624366 / 2701` | [TD-TC-035178.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035178.step2.reversal.json#L14), [TD-TC-035178.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035178.step2.reversal.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5533050302624366=2701. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-035178.step1.purchase.json (click to expand)</summary>

```json
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "124",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "073"
      },
      "AccountNumber": "5533050302624366",
      "CardDiscretionaryBlockData": "27012012214821665010",
      "EncryptedPINBlockData": "55AE774ED96A24495AC23598EFBACC2CA77A",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "351781",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601029C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26087D310221FEAC0F9D9F2701809F3303E0F0C89F34035E03029F3501229F3602FEE29F37046EEC0EFD9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-035178.step1.purchase.json (changed lines end with //)</summary>

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "124",  // I-01: recalculate: 111 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {  // D-09: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '073' = see Appendix E.
        "TransactionType": "0",
        "CardType": "073"
      },
      "AccountNumber": "5533050302624366",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "27012012214821665010",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "55AE774ED96A24495AC23598EFBACC2CA77A",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "351781",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601029C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26087D310221FEAC0F9D9F2701809F3303E0F0C89F34035E03029F3501229F3602FEE29F37046EEC0EFD9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-035178.step2.reversal.json (click to expand)</summary>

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
        "CardType": "073"
      },
      "AccountNumber": "5533050302624366",
      "CardDiscretionaryBlockData": "2701",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",
      "ApprovalNumber": "ZWBC97",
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

<details open><summary>Test data - expected, step 2: TD-TC-035178.step2.reversal.json (changed lines end with //)</summary>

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
      "PromptCode": {  // D-09: A value that meets: Transaction Type '8' = Purchase reversal; Card Type '073' = see Appendix E.
        "TransactionType": "8",
        "CardType": "073"
      },
      "AccountNumber": "5533050302624366",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "2701",  // INFO: the wire message sends AccountNumber '=' this value: 5533050302624366=2701; I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",  // N-01: different from step 1 ('351781') on purpose - the rule this negative test breaks; keep
      "ApprovalNumber": "ZWBC97",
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

<a id="tc-035389"></a>

### TC-035389 (BR58_TS7_TC10) - Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined

**Test name:** BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm). **What the test does:** step 1 sends `0073` (POS Purchase/Capture), expected Response Code `0`; step 2 sends `8073` (Purchase reversal), expected Response Code `1`.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 196](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L196) · **Every field against ATL105:** [Result_MD_Folder/TC-035389.md](Result_MD_Folder/TC-035389.md) · **Step-by-step guide:** [TC-035389-Manual-Validation.md](Manual%20Validation/TC-035389-Manual-Validation.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Prompt Code is not valid | Test data defect | `0073` | [TD-TC-035389.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035389.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '073' = see Appendix E. |
| D-09 | The Credential on File indicators are missing | Test data defect | `tables sent: 005, 031, 030, 032, 049` | [TD-TC-035389.step1.purchase.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035389.step1.purchase.json#L27) → `Variable Information Data Segment` | Add Table 056 sub-table 09 (MasterCard MIT/CIT category). |
| D-09 | Prompt Code is not valid | Test data defect | `8073` | [TD-TC-035389.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035389.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '8' = Purchase reversal; Card Type '073' = see Appendix E. |
| D-16 | Card Discretionary Block Data is not valid | Test data defect | `0632` | [TD-TC-035389.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035389.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `CardDiscretionaryBlockData` = `3206` - the expiry as YYMM (the original's MMYY `0632` with month and year swapped), as every follow-on transaction sends it. |
| D-09 | The Credential on File indicators are missing | Test data defect | `tables sent: 005, 031, 030, 032, 049` | [TD-TC-035389.step2.reversal.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035389.step2.reversal.json#L27) → `Variable Information Data Segment` | Add Table 056 sub-table 09 (MasterCard MIT/CIT category). |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-035389.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035389.step1.purchase.json#L9), [TD-TC-035389.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035389.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5560990705976192` | [TD-TC-035389.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035389.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `0632` | [TD-TC-035389.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035389.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data | Awaiting client input / run-time value | `0466F3CB2115A099D25A69710FF59BF98F64` | [TD-TC-035389.step1.purchase.json line 16](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035389.step1.purchase.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5560990705976192` | [TD-TC-035389.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035389.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `0632` | [TD-TC-035389.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035389.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| S-01 | Expiry format for stored credentials is not stated | To confirm with BUYPASS / SME | `0632` | Card Discretionary Block Data (entry mode 10 steps) | Confirm the expiry format for entry mode 10 with BUYPASS. |
| N-01 | Step 2: same sequence number as the original - check failed | Intended violation of a negative test (correct) | `000002` | [TD-TC-035389.step2.reversal.json line 22](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035389.step2.reversal.json#L22) → `Standard Message Data Segment → SequenceNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `353891`). |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5560990705976192 / 0632` | [TD-TC-035389.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035389.step2.reversal.json#L14), [TD-TC-035389.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035389.step2.reversal.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5560990705976192=0632. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-035389.step1.purchase.json (click to expand)</summary>

```json
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "108",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "073"
      },
      "AccountNumber": "5560990705976192",
      "CardDiscretionaryBlockData": "0632",
      "EncryptedPINBlockData": "0466F3CB2115A099D25A69710FF59BF98F64",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "353891",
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

<details open><summary>Test data - expected, step 1: TD-TC-035389.step1.purchase.json (changed lines end with //)</summary>

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "108",  // I-01: recalculate: 095 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {  // D-09: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '073' = see Appendix E.
        "TransactionType": "0",
        "CardType": "073"
      },
      "AccountNumber": "5560990705976192",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "0632",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "0466F3CB2115A099D25A69710FF59BF98F64",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "353891",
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

<details><summary>Test data - actual, step 2: TD-TC-035389.step2.reversal.json (click to expand)</summary>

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
        "CardType": "073"
      },
      "AccountNumber": "5560990705976192",
      "CardDiscretionaryBlockData": "0632",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",
      "ApprovalNumber": "WOWX54",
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

<details open><summary>Test data - expected, step 2: TD-TC-035389.step2.reversal.json (changed lines end with //)</summary>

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
      "PromptCode": {  // D-09: A value that meets: Transaction Type '8' = Purchase reversal; Card Type '073' = see Appendix E.
        "TransactionType": "8",
        "CardType": "073"
      },
      "AccountNumber": "5560990705976192",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "3206",  // INFO: the wire message sends AccountNumber '=' this value: 5560990705976192=0632; D-16: expiry as YYMM - the original's MMYY 0632 with month and year swapped (follow-on transaction, Section 10.1.8.2); I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",  // N-01: different from step 1 ('353891') on purpose - the rule this negative test breaks; keep
      "ApprovalNumber": "WOWX54",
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

<a id="tc-035449"></a>

### TC-035449 (BR58_TS9_TC6) - Running total / state: Merchandise Return -> Void of a Merchandise Return -> Totals Request

**Test name:** BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved. **What the test does:** step 1 sends `7073` (Merchandise return), expected Response Code 0/2; step 2 sends `U073` (Void of a Merchandise Return), expected Response Code 0/2; step 3 sends `` (?), expected Response Code 5/6/B/D/N/W.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 247](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L247) · **Every field against ATL105:** [Result_MD_Folder/TC-035449.md](Result_MD_Folder/TC-035449.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Prompt Code is not valid | Test data defect | `7073` | [TD-TC-035449.step1.return.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035449.step1.return.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '7' = Merchandise return; Card Type '073' = see Appendix E. |
| D-11 | Prompt Code is not valid | Test data defect | `U073` | [TD-TC-035449.step2.void-return.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035449.step2.void-return.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type 'U' = Void of a Merchandise Return; Card Type '073' = see Appendix E. |
| D-11 | Card Label (Totals) is not valid | Test data defect | `EF  ` | [TD-TC-035449.step3.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035449.step3.totals.json#L20) → `Totals Data Segment → CardLabel` | A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket. |
| D-01 | The totals do not match the transactions of the flow | Test data defect | `count 00001, amount 00000000, grand total 00000000` | [TD-TC-035449.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035449.step3.totals.json#L5) → `Totals Data Segment` | Leave out the EF bucket and send Grand Total 00000000 |
| C-04 | The test case does not state the expected Response Code | Test case issue to correct | `step 1 expected_response` = `null` | test case record [test_cases.jsonl line 247](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L247) → `step 1 expected_response` | State the expected Response Code for this transaction type (from BUYPASS or a reference run). |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-035449.step1.return.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035449.step1.return.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=FFBA3A518DE9B7B1, 9F36=8FF6, 9F37=61267A00, 95=8000008000` | [TD-TC-035449.step1.return.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035449.step1.return.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-05 | The device version fields of the Totals Request are generated values | Awaiting client input / run-time value | `6JI9MNHO, 66W1PDM8, QOM2JO7A` | [TD-TC-035449.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035449.step3.totals.json#L5) → `Totals Data Segment` | Use the versions of the certified device that runs the test. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-035449.step1.return.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035449.step1.return.json#L9), [TD-TC-035449.step2.void-return.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035449.step2.void-return.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5565060648201655` | [TD-TC-035449.step1.return.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035449.step1.return.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `31032010811816140010` | [TD-TC-035449.step1.return.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035449.step1.return.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data | Awaiting client input / run-time value | `A1C9D6F67A0D83724D7589DADBF39F316DE7` | [TD-TC-035449.step1.return.json line 16](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035449.step1.return.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5565060648201655` | [TD-TC-035449.step2.void-return.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035449.step2.void-return.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `3103` | [TD-TC-035449.step2.void-return.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035449.step2.void-return.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5565060648201655 / 3103` | [TD-TC-035449.step2.void-return.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035449.step2.void-return.json#L14), [TD-TC-035449.step2.void-return.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035449.step2.void-return.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5565060648201655=3103. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-035449.step1.return.json (click to expand)</summary>

```json
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "124",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "7",
        "CardType": "073"
      },
      "AccountNumber": "5565060648201655",
      "CardDiscretionaryBlockData": "31032010811816140010",
      "EncryptedPINBlockData": "A1C9D6F67A0D83724D7589DADBF39F316DE7",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "354491",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601259C01209F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608FFBA3A518DE9B7B19F2701809F3303E0F0C89F34035E03029F3501229F36028FF69F370461267A009F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-035449.step1.return.json (changed lines end with //)</summary>

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "124",  // I-01: recalculate: 111 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {  // D-11: A value that meets: Transaction Type '7' = Merchandise return; Card Type '073' = see Appendix E.
        "TransactionType": "7",
        "CardType": "073"
      },
      "AccountNumber": "5565060648201655",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "31032010811816140010",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "A1C9D6F67A0D83724D7589DADBF39F316DE7",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "354491",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601259C01209F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608FFBA3A518DE9B7B19F2701809F3303E0F0C89F34035E03029F3501229F36028FF69F370461267A009F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-035449.step2.void-return.json (click to expand)</summary>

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
        "TransactionType": "U",
        "CardType": "073"
      },
      "AccountNumber": "5565060648201655",
      "CardDiscretionaryBlockData": "3103",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "354491",
      "ApprovalNumber": "Z0RCXJ",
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

<details open><summary>Test data - expected, step 2: TD-TC-035449.step2.void-return.json (changed lines end with //)</summary>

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
      "PromptCode": {  // D-11: A value that meets: Transaction Type 'U' = Void of a Merchandise Return; Card Type '073' = see Appendix E.
        "TransactionType": "U",
        "CardType": "073"
      },
      "AccountNumber": "5565060648201655",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "3103",  // INFO: the wire message sends AccountNumber '=' this value: 5565060648201655=3103; I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "354491",
      "ApprovalNumber": "Z0RCXJ",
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

<details><summary>Test data - actual, step 3: TD-TC-035449.step3.totals.json (click to expand)</summary>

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
      "HardwareVersion": "6JI9MNHO",
      "SoftwareVersion": "66W1PDM8",
      "FirmwareVersion": "QOM2JO7A",
      "SequenceNumber": "354492",
      "CurrencyCode": "840",
      "GrandTotal": "00000000",
      "CardLabel": "EF  ",
      "CardTypeTotalCount": "00001",
      "CardTypeTotalAmount": "00000000"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 3: TD-TC-035449.step3.totals.json (changed lines end with //)</summary>

```jsonc
{
  "Totals Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "01",
    "Totals Data Segment": {  // I-05: Use the versions of the certified device that runs the test.; D-01: Leave out the EF bucket and send Grand Total 00000000
      "SegmentType": "105",
      "SegmentLength": "101",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": "990",
      "EmployeeNumber": "",
      "Password": "",
      "TotalsDate": "111111",
      "HardwareVersion": "6JI9MNHO",
      "SoftwareVersion": "66W1PDM8",
      "FirmwareVersion": "QOM2JO7A",
      "SequenceNumber": "354492",
      "CurrencyCode": "840",
      "GrandTotal": "00000000",
      "CardLabel": "EF  ",  // D-11: A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.
      "CardTypeTotalCount": "00001",
      "CardTypeTotalAmount": "00000000"
    }
  }
}
```

</details>

<a id="tc-035458"></a>

### TC-035458 (BR58_TS10_TC6) - Running total / state: Merchandise Return -> Void of a Merchandise Return -> Totals Request

**Test name:** BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved. **What the test does:** step 1 sends `7073` (Merchandise return), expected Response Code 0/2; step 2 sends `U073` (Void of a Merchandise Return), expected Response Code 0/2; step 3 sends `` (?), expected Response Code 5/6/B/D/N/W.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 255](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L255) · **Every field against ATL105:** [Result_MD_Folder/TC-035458.md](Result_MD_Folder/TC-035458.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Prompt Code is not valid | Test data defect | `7073` | [TD-TC-035458.step1.return.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035458.step1.return.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '7' = Merchandise return; Card Type '073' = see Appendix E. |
| D-11 | Prompt Code is not valid | Test data defect | `U073` | [TD-TC-035458.step2.void-return.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035458.step2.void-return.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type 'U' = Void of a Merchandise Return; Card Type '073' = see Appendix E. |
| D-11 | Card Label (Totals) is not valid | Test data defect | `EF  ` | [TD-TC-035458.step3.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035458.step3.totals.json#L20) → `Totals Data Segment → CardLabel` | A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket. |
| D-01 | The totals do not match the transactions of the flow | Test data defect | `count 00001, amount 00000000, grand total 00000000` | [TD-TC-035458.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035458.step3.totals.json#L5) → `Totals Data Segment` | Leave out the EF bucket and send Grand Total 00000000 |
| C-04 | The test case does not state the expected Response Code | Test case issue to correct | `step 1 expected_response` = `null` | test case record [test_cases.jsonl line 255](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L255) → `step 1 expected_response` | State the expected Response Code for this transaction type (from BUYPASS or a reference run). |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-035458.step1.return.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035458.step1.return.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=D5E93437A12E22C3, 9F36=49FA, 9F37=AF62AB2D, 95=8000008000` | [TD-TC-035458.step1.return.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035458.step1.return.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-04 | Contactless chip data reuses the contact tag set | Awaiting client input / run-time value | `22 tags, CVM 9F34 = 5E0302` | [TD-TC-035458.step1.return.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035458.step1.return.json#L54) → `EMV Request Data Segment → EMVChipData` | Confirm the contactless chip data with a MasterCard contactless (M/Chip) kernel trace. |
| I-05 | The device version fields of the Totals Request are generated values | Awaiting client input / run-time value | `Q9LA42P7, SUZJ70JA, SMJXE7AA` | [TD-TC-035458.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035458.step3.totals.json#L5) → `Totals Data Segment` | Use the versions of the certified device that runs the test. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-035458.step1.return.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035458.step1.return.json#L9), [TD-TC-035458.step2.void-return.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035458.step2.void-return.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5568458676111092` | [TD-TC-035458.step1.return.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035458.step1.return.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `28022011860268321510` | [TD-TC-035458.step1.return.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035458.step1.return.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data | Awaiting client input / run-time value | `B133DB142A2A9D7A78C9718A0E056917D443` | [TD-TC-035458.step1.return.json line 16](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035458.step1.return.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5568458676111092` | [TD-TC-035458.step2.void-return.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035458.step2.void-return.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `2802` | [TD-TC-035458.step2.void-return.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035458.step2.void-return.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5568458676111092 / 2802` | [TD-TC-035458.step2.void-return.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035458.step2.void-return.json#L14), [TD-TC-035458.step2.void-return.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035458.step2.void-return.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5568458676111092=2802. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-035458.step1.return.json (click to expand)</summary>

```json
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "124",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "7",
        "CardType": "073"
      },
      "AccountNumber": "5568458676111092",
      "CardDiscretionaryBlockData": "28022011860268321510",
      "EncryptedPINBlockData": "B133DB142A2A9D7A78C9718A0E056917D443",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "354581",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601139C01209F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608D5E93437A12E22C39F2701809F3303E0F0C89F34035E03029F3501229F360249FA9F3704AF62AB2D9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-035458.step1.return.json (changed lines end with //)</summary>

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "124",  // I-01: recalculate: 111 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {  // D-11: A value that meets: Transaction Type '7' = Merchandise return; Card Type '073' = see Appendix E.
        "TransactionType": "7",
        "CardType": "073"
      },
      "AccountNumber": "5568458676111092",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "28022011860268321510",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "B133DB142A2A9D7A78C9718A0E056917D443",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "354581",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601139C01209F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608D5E93437A12E22C39F2701809F3303E0F0C89F34035E03029F3501229F360249FA9F3704AF62AB2D9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-035458.step2.void-return.json (click to expand)</summary>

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
        "TransactionType": "U",
        "CardType": "073"
      },
      "AccountNumber": "5568458676111092",
      "CardDiscretionaryBlockData": "2802",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "354581",
      "ApprovalNumber": "CJSBIC",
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

<details open><summary>Test data - expected, step 2: TD-TC-035458.step2.void-return.json (changed lines end with //)</summary>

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
      "PromptCode": {  // D-11: A value that meets: Transaction Type 'U' = Void of a Merchandise Return; Card Type '073' = see Appendix E.
        "TransactionType": "U",
        "CardType": "073"
      },
      "AccountNumber": "5568458676111092",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "2802",  // INFO: the wire message sends AccountNumber '=' this value: 5568458676111092=2802; I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "354581",
      "ApprovalNumber": "CJSBIC",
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

<details><summary>Test data - actual, step 3: TD-TC-035458.step3.totals.json (click to expand)</summary>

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
      "HardwareVersion": "Q9LA42P7",
      "SoftwareVersion": "SUZJ70JA",
      "FirmwareVersion": "SMJXE7AA",
      "SequenceNumber": "354582",
      "CurrencyCode": "840",
      "GrandTotal": "00000000",
      "CardLabel": "EF  ",
      "CardTypeTotalCount": "00001",
      "CardTypeTotalAmount": "00000000"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 3: TD-TC-035458.step3.totals.json (changed lines end with //)</summary>

```jsonc
{
  "Totals Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "01",
    "Totals Data Segment": {  // I-05: Use the versions of the certified device that runs the test.; D-01: Leave out the EF bucket and send Grand Total 00000000
      "SegmentType": "105",
      "SegmentLength": "101",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": "990",
      "EmployeeNumber": "",
      "Password": "",
      "TotalsDate": "111111",
      "HardwareVersion": "Q9LA42P7",
      "SoftwareVersion": "SUZJ70JA",
      "FirmwareVersion": "SMJXE7AA",
      "SequenceNumber": "354582",
      "CurrencyCode": "840",
      "GrandTotal": "00000000",
      "CardLabel": "EF  ",  // D-11: A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.
      "CardTypeTotalCount": "00001",
      "CardTypeTotalAmount": "00000000"
    }
  }
}
```

</details>

<a id="tc-035276"></a>

### TC-035276 (BR58_TS3_TC32) - Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 Bank of America/Deluxe EBT card (transaction not supported) -> declined

**Test name:** BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm). **What the test does:** step 1 sends `C073` (Mail/Phone Reversal), expected Response Code `1`.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 103](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L103) · **Every field against ATL105:** [Result_MD_Folder/TC-035276.md](Result_MD_Folder/TC-035276.md) · **Step-by-step guide:** [TC-035276-Manual-Validation.md](Manual%20Validation/TC-035276-Manual-Validation.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Prompt Code is not valid | Test data defect | `C073` | [TD-TC-035276.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035276.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type 'C' = Mail/Phone Reversal; Card Type '073' = see Appendix E. |
| C-02 | The rule this negative test claims to break is not in ATL105 | Test case defect | `test_objective` = `Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 Bank of America/Deluxe EBT card (transaction not supported) -> declined`; expected Response Code `1` | test case record [test_cases.jsonl line 103](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L103) → `test_objective` | Remove or rewrite the test around a rule ATL105 states. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-035276.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035276.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5564056782972771` | [TD-TC-035276.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035276.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `2910` | [TD-TC-035276.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035276.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| N-01 | Approval Number is empty | Intended violation of a negative test (correct) | `(empty)` | [TD-TC-035276.json line 23](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035276.json#L23) → `Standard Message Data Segment → ApprovalNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `Populate Approval Number.`). |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5564056782972771 / 2910` | [TD-TC-035276.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035276.json#L14), [TD-TC-035276.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035276.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5564056782972771=2910. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-035276.json (click to expand)</summary>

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
        "CardType": "073"
      },
      "AccountNumber": "5564056782972771",
      "CardDiscretionaryBlockData": "2910",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "352761",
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

<details open><summary>Test data - expected, step 1: TD-TC-035276.json (changed lines end with //)</summary>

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
      "PromptCode": {  // D-09: A value that meets: Transaction Type 'C' = Mail/Phone Reversal; Card Type '073' = see Appendix E.
        "TransactionType": "C",
        "CardType": "073"
      },
      "AccountNumber": "5564056782972771",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "2910",  // INFO: the wire message sends AccountNumber '=' this value: 5564056782972771=2910; I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "352761",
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

<a id="tc-035575"></a>

### TC-035575 (BR58_TS1_TC2) - EBT Data Segment (segment 103) omitted where p.407 requires it

**Test name:** BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture EBT Data Segment omitted where requires it → declined. **What the test does:** step 1 sends `0073` (POS Purchase/Capture), expected Response Code `1`.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 357](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L357) · **Every field against ATL105:** [Result_MD_Folder/TC-035575.md](Result_MD_Folder/TC-035575.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Prompt Code is not valid | Test data defect | `0073` | [TD-TC-035575.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035575.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '073' = see Appendix E. |
| C-02 | The rule this negative test claims to break is not in ATL105 | Test case defect | `test_objective` = `EBT Data Segment (segment 103) omitted where p.407 requires it`; expected Response Code `1`; `spec_basis[0]` = p.407: "001-61 Fleet Data Segment (No. 101) 001-381 Product Code Data Segment (No. 102) 001-3334 EBT Data Segment (No. 103)" | test case record [test_cases.jsonl line 357](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L357) → `test_objective` | Remove the test or rewrite it around a rule ATL105 states. |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-035575.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035575.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=C96AD053157201A1, 9F36=06F6, 9F37=F4CE6A03, 95=8000008000` | [TD-TC-035575.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035575.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-035575.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035575.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5562767883438684` | [TD-TC-035575.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035575.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `28122014390422312110` | [TD-TC-035575.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035575.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data | Awaiting client input / run-time value | `5244D61B4B117ABBCCAC2704AB8268C3FEDD` | [TD-TC-035575.json line 16](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035575.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |

<details><summary>Test data - actual, step 1: TD-TC-035575.json (click to expand)</summary>

```json
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "124",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "073"
      },
      "AccountNumber": "5562767883438684",
      "CardDiscretionaryBlockData": "28122014390422312110",
      "EncryptedPINBlockData": "5244D61B4B117ABBCCAC2704AB8268C3FEDD",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "355751",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601049C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608C96AD053157201A19F2701809F3303E0F0C89F34035E03029F3501229F360206F69F3704F4CE6A039F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-035575.json (changed lines end with //)</summary>

```jsonc
{
  "EMV Financial Transaction Request": {  // C-02: no change to the request - what must change is the test (its premise and the expected decline); see the finding
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "124",  // I-01: recalculate: 111 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {  // D-09: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '073' = see Appendix E.
        "TransactionType": "0",
        "CardType": "073"
      },
      "AccountNumber": "5562767883438684",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "28122014390422312110",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "5244D61B4B117ABBCCAC2704AB8268C3FEDD",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "355751",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601049C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608C96AD053157201A19F2701809F3303E0F0C89F34035E03029F3501229F360206F69F3704F4CE6A039F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<a id="tc-035166"></a>

### TC-035166 (BR58_TS1_TC4) - Happy path: Purchase/Capture approved

**Test name:** BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved. **What the test does:** step 1 sends `0073` (POS Purchase/Capture), expected Response Code `0`.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 1](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L1) · **Every field against ATL105:** [Result_MD_Folder/TC-035166.md](Result_MD_Folder/TC-035166.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Prompt Code is not valid | Test data defect | `0073` | [TD-TC-035166.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035166.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '073' = see Appendix E. |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-035166.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035166.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=6AB0BB2AE64DD225, 9F36=C5F4, 9F37=BFEECCC7, 95=8000008000` | [TD-TC-035166.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035166.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-035166.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035166.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5569535858361790` | [TD-TC-035166.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035166.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `29062019933041610910` | [TD-TC-035166.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035166.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data | Awaiting client input / run-time value | `868F9352EB677F590007AF3F6D7494D49520` | [TD-TC-035166.json line 16](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035166.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |

<details><summary>Test data - actual, step 1: TD-TC-035166.json (click to expand)</summary>

```json
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "124",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "073"
      },
      "AccountNumber": "5569535858361790",
      "CardDiscretionaryBlockData": "29062019933041610910",
      "EncryptedPINBlockData": "868F9352EB677F590007AF3F6D7494D49520",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "351661",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601189C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26086AB0BB2AE64DD2259F2701809F3303E0F0C89F34035E03029F3501229F3602C5F49F3704BFEECCC79F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-035166.json (changed lines end with //)</summary>

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "124",  // I-01: recalculate: 111 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {  // D-11: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '073' = see Appendix E.
        "TransactionType": "0",
        "CardType": "073"
      },
      "AccountNumber": "5569535858361790",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "29062019933041610910",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "868F9352EB677F590007AF3F6D7494D49520",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "351661",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601189C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26086AB0BB2AE64DD2259F2701809F3303E0F0C89F34035E03029F3501229F3602C5F49F3704BFEECCC79F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<a id="tc-035194"></a>

### TC-035194 (BR58_TS1_TC32) - Running total / state: Purchase/Capture approved -> Totals Request

**Test name:** BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals include it) → approved. **What the test does:** step 1 sends `0073` (POS Purchase/Capture), expected Response Code `0`; step 2 sends `` (?), expected Response Code 5/6/B/D/N/W.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 29](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L29) · **Every field against ATL105:** [Result_MD_Folder/TC-035194.md](Result_MD_Folder/TC-035194.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Prompt Code is not valid | Test data defect | `0073` | [TD-TC-035194.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035194.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '073' = see Appendix E. |
| D-11 | Card Label (Totals) is not valid | Test data defect | `EF  ` | [TD-TC-035194.step2.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035194.step2.totals.json#L20) → `Totals Data Segment → CardLabel` | A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket. |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-035194.step1.purchase.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035194.step1.purchase.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=22A773F4A26B2A05, 9F36=28C8, 9F37=D0A6899C, 95=8000008000` | [TD-TC-035194.step1.purchase.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035194.step1.purchase.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-05 | The device version fields of the Totals Request are generated values | Awaiting client input / run-time value | `6XFMQP3D, 3U6ATXGM, HIW1Y2C8` | [TD-TC-035194.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035194.step2.totals.json#L5) → `Totals Data Segment` | Use the versions of the certified device that runs the test. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-035194.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035194.step1.purchase.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5533484726315410` | [TD-TC-035194.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035194.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `29102012531014726110` | [TD-TC-035194.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035194.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data | Awaiting client input / run-time value | `06A6CAE03E7DE2C7D03ED7643F1503876691` | [TD-TC-035194.step1.purchase.json line 16](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035194.step1.purchase.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |

<details><summary>Test data - actual, step 1: TD-TC-035194.step1.purchase.json (click to expand)</summary>

```json
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "124",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "073"
      },
      "AccountNumber": "5533484726315410",
      "CardDiscretionaryBlockData": "29102012531014726110",
      "EncryptedPINBlockData": "06A6CAE03E7DE2C7D03ED7643F1503876691",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "351941",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601019C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260822A773F4A26B2A059F2701809F3303E0F0C89F34035E03029F3501229F360228C89F3704D0A6899C9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-035194.step1.purchase.json (changed lines end with //)</summary>

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "124",  // I-01: recalculate: 111 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {  // D-11: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '073' = see Appendix E.
        "TransactionType": "0",
        "CardType": "073"
      },
      "AccountNumber": "5533484726315410",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "29102012531014726110",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "06A6CAE03E7DE2C7D03ED7643F1503876691",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "351941",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601019C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260822A773F4A26B2A059F2701809F3303E0F0C89F34035E03029F3501229F360228C89F3704D0A6899C9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-035194.step2.totals.json (click to expand)</summary>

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
      "HardwareVersion": "6XFMQP3D",
      "SoftwareVersion": "3U6ATXGM",
      "FirmwareVersion": "HIW1Y2C8",
      "SequenceNumber": "351942",
      "CurrencyCode": "840",
      "GrandTotal": "00001500",
      "CardLabel": "EF  ",
      "CardTypeTotalCount": "00001",
      "CardTypeTotalAmount": "00001500"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 2: TD-TC-035194.step2.totals.json (changed lines end with //)</summary>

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
      "HardwareVersion": "6XFMQP3D",
      "SoftwareVersion": "3U6ATXGM",
      "FirmwareVersion": "HIW1Y2C8",
      "SequenceNumber": "351942",
      "CurrencyCode": "840",
      "GrandTotal": "00001500",
      "CardLabel": "EF  ",  // D-11: A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.
      "CardTypeTotalCount": "00001",
      "CardTypeTotalAmount": "00001500"
    }
  }
}
```

</details>

<a id="tc-035277"></a>

### TC-035277 (BR58_TS3_TC33) - Happy path: Cancellation as described on p.85 (support to confirm)

**Test name:** BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → approved. **What the test does:** step 1 sends `S073` (Cancellation), expected Response Code 0/2.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 104](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L104) · **Every field against ATL105:** [Result_MD_Folder/TC-035277.md](Result_MD_Folder/TC-035277.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Prompt Code is not valid | Test data defect | `S073` | [TD-TC-035277.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035277.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type 'S' = Cancellation; Card Type '073' = see Appendix E. |
| D-11 | Approval Number is empty | Test data defect | `(empty)` | [TD-TC-035277.json line 23](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035277.json#L23) → `Standard Message Data Segment → ApprovalNumber` | Populate Approval Number. |
| C-04 | The test case accepts several Response Codes instead of one | Test case issue to correct | `expected_response.response_code (step 1)` = `null` | test case record [test_cases.jsonl line 104](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L104) → `expected_response.response_code (step 1)` | State the one expected Response Code for this transaction type (from BUYPASS or a reference run). |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-035277.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035277.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5532611000890889` | [TD-TC-035277.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035277.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `2708` | [TD-TC-035277.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035277.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5532611000890889 / 2708` | [TD-TC-035277.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035277.json#L14), [TD-TC-035277.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035277.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5532611000890889=2708. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-035277.json (click to expand)</summary>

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
        "CardType": "073"
      },
      "AccountNumber": "5532611000890889",
      "CardDiscretionaryBlockData": "2708",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "352771",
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

<details open><summary>Test data - expected, step 1: TD-TC-035277.json (changed lines end with //)</summary>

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
      "PromptCode": {  // D-11: A value that meets: Transaction Type 'S' = Cancellation; Card Type '073' = see Appendix E.
        "TransactionType": "S",
        "CardType": "073"
      },
      "AccountNumber": "5532611000890889",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "2708",  // INFO: the wire message sends AccountNumber '=' this value: 5532611000890889=2708; I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "352771",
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

<a id="tc-035378"></a>

### TC-035378 (BR58_TS7_TC1) - Happy path: Purchase/Capture approved

**Test name:** BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Credential on File Purchase/Capture → approved. **What the test does:** step 1 sends `0073` (POS Purchase/Capture), expected Response Code `0`.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 187](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L187) · **Every field against ATL105:** [Result_MD_Folder/TC-035378.md](Result_MD_Folder/TC-035378.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Prompt Code is not valid | Test data defect | `0073` | [TD-TC-035378.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035378.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '073' = see Appendix E. |
| D-11 | The Credential on File indicators are missing | Test data defect | `tables sent: 005, 031, 030, 032, 049` | [TD-TC-035378.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035378.json#L27) → `Variable Information Data Segment` | Add Table 056 sub-table 09 (MasterCard MIT/CIT category). |
| Q-03 | The quote cited for p.153 is not word-for-word in ATL105 | Citation issue | `spec_basis[7]` = `p.153: "stored credential POS Entry Mode value of '10'"` | test case record [test_cases.jsonl line 187](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L187) → `spec_basis[7]` | Quote the text exactly as it appears on the page. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-035378.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035378.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5569507236212607` | [TD-TC-035378.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035378.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `0431` | [TD-TC-035378.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035378.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data | Awaiting client input / run-time value | `C36403EC7BF1CF0D6D9A3D12DC3884298337` | [TD-TC-035378.json line 16](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035378.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| S-01 | Expiry format for stored credentials is not stated | To confirm with BUYPASS / SME | `0431` | Card Discretionary Block Data (entry mode 10 steps) | Confirm the expiry format for entry mode 10 with BUYPASS. |

<details><summary>Test data - actual, step 1: TD-TC-035378.json (click to expand)</summary>

```json
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "108",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "073"
      },
      "AccountNumber": "5569507236212607",
      "CardDiscretionaryBlockData": "0431",
      "EncryptedPINBlockData": "C36403EC7BF1CF0D6D9A3D12DC3884298337",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "353781",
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

<details open><summary>Test data - expected, step 1: TD-TC-035378.json (changed lines end with //)</summary>

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "108",  // I-01: recalculate: 095 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {  // D-11: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '073' = see Appendix E.
        "TransactionType": "0",
        "CardType": "073"
      },
      "AccountNumber": "5569507236212607",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "0431",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "C36403EC7BF1CF0D6D9A3D12DC3884298337",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "353781",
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

<a id="tc-035179"></a>

### TC-035179 (BR58_TS1_TC17) - Single rule broken: Purchase/Capture -> Purchase Reversal with Terminal Identifier not matching the original -> declined

**Test name:** BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm). **What the test does:** step 1 sends `0073` (POS Purchase/Capture), expected Response Code `0`; step 2 sends `8073` (Purchase reversal), expected Response Code `1`.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 14](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L14) · **Every field against ATL105:** [Result_MD_Folder/TC-035179.md](Result_MD_Folder/TC-035179.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Prompt Code is not valid | Test data defect | `0073` | [TD-TC-035179.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035179.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '073' = see Appendix E. |
| D-09 | Prompt Code is not valid | Test data defect | `8073` | [TD-TC-035179.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035179.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '8' = Purchase reversal; Card Type '073' = see Appendix E. |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-035179.step1.purchase.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035179.step1.purchase.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=F846C8D7EA98F21D, 9F36=99A3, 9F37=3016D04B, 95=8000008000` | [TD-TC-035179.step1.purchase.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035179.step1.purchase.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-035179.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035179.step1.purchase.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5565138170626257` | [TD-TC-035179.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035179.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `30102011955431444610` | [TD-TC-035179.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035179.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data | Awaiting client input / run-time value | `4C6DF78D1E01CC61972A7EBFD75EF0FEDDDE` | [TD-TC-035179.step1.purchase.json line 16](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035179.step1.purchase.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5565138170626257` | [TD-TC-035179.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035179.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `3010` | [TD-TC-035179.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035179.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| C-07 | The 'different terminal' is a generated value not set up at BUYPASS | To confirm with BUYPASS / SME | `JX41894821002` | [TD-TC-035179.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035179.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Use a second real terminal of the same merchant. |
| N-01 | Step 2: same terminal as the original - check failed | Intended violation of a negative test (correct) | `JX41894821002` | [TD-TC-035179.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035179.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `JX41894821001`). |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5565138170626257 / 3010` | [TD-TC-035179.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035179.step2.reversal.json#L14), [TD-TC-035179.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035179.step2.reversal.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5565138170626257=3010. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-035179.step1.purchase.json (click to expand)</summary>

```json
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "124",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "073"
      },
      "AccountNumber": "5565138170626257",
      "CardDiscretionaryBlockData": "30102011955431444610",
      "EncryptedPINBlockData": "4C6DF78D1E01CC61972A7EBFD75EF0FEDDDE",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "351791",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601149C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608F846C8D7EA98F21D9F2701809F3303E0F0C89F34035E03029F3501229F360299A39F37043016D04B9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-035179.step1.purchase.json (changed lines end with //)</summary>

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "124",  // I-01: recalculate: 111 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {  // D-09: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '073' = see Appendix E.
        "TransactionType": "0",
        "CardType": "073"
      },
      "AccountNumber": "5565138170626257",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "30102011955431444610",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "4C6DF78D1E01CC61972A7EBFD75EF0FEDDDE",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "351791",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601149C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608F846C8D7EA98F21D9F2701809F3303E0F0C89F34035E03029F3501229F360299A39F37043016D04B9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-035179.step2.reversal.json (click to expand)</summary>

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
        "CardType": "073"
      },
      "AccountNumber": "5565138170626257",
      "CardDiscretionaryBlockData": "3010",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "351791",
      "ApprovalNumber": "JFA8CF",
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

<details open><summary>Test data - expected, step 2: TD-TC-035179.step2.reversal.json (changed lines end with //)</summary>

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
      "PromptCode": {  // D-09: A value that meets: Transaction Type '8' = Purchase reversal; Card Type '073' = see Appendix E.
        "TransactionType": "8",
        "CardType": "073"
      },
      "AccountNumber": "5565138170626257",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "3010",  // INFO: the wire message sends AccountNumber '=' this value: 5565138170626257=3010; I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "351791",
      "ApprovalNumber": "JFA8CF",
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

<a id="tc-035450"></a>

### TC-035450 (BR58_TS9_TC7) - Running total / state: Merchandise Return approved -> Totals Request

**Test name:** BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved. **What the test does:** step 1 sends `7073` (Merchandise return), expected Response Code 0/2; step 2 sends `` (?), expected Response Code 5/6/B/D/N/W.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 248](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L248) · **Every field against ATL105:** [Result_MD_Folder/TC-035450.md](Result_MD_Folder/TC-035450.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Prompt Code is not valid | Test data defect | `7073` | [TD-TC-035450.step1.return.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035450.step1.return.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '7' = Merchandise return; Card Type '073' = see Appendix E. |
| D-11 | Card Label (Totals) is not valid | Test data defect | `EF  ` | [TD-TC-035450.step2.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035450.step2.totals.json#L20) → `Totals Data Segment → CardLabel` | A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket. |
| C-04 | The test case does not state the expected Response Code | Test case issue to correct | `step 1 expected_response` = `null` | test case record [test_cases.jsonl line 248](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L248) → `step 1 expected_response` | State the expected Response Code for this transaction type (from BUYPASS or a reference run). |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-035450.step1.return.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035450.step1.return.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=CEA9BDF50F331D30, 9F36=8305, 9F37=72EF4021, 95=8000008000` | [TD-TC-035450.step1.return.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035450.step1.return.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-05 | The device version fields of the Totals Request are generated values | Awaiting client input / run-time value | `AT8E81SA, EE1MFV0K, N41DVHE7` | [TD-TC-035450.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035450.step2.totals.json#L5) → `Totals Data Segment` | Use the versions of the certified device that runs the test. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-035450.step1.return.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035450.step1.return.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5560855970705172` | [TD-TC-035450.step1.return.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035450.step1.return.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `28062017037012268410` | [TD-TC-035450.step1.return.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035450.step1.return.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data | Awaiting client input / run-time value | `26F4907DBEFE3623BB1C997424CB5AEB6796` | [TD-TC-035450.step1.return.json line 16](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035450.step1.return.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| S-06 | The totals do not match the transactions of the flow | To confirm with BUYPASS / SME | `count 00001, amount 00000000, grand total 00000000` | [TD-TC-035450.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035450.step2.totals.json#L5) → `Totals Data Segment` | Confirm with BUYPASS how a negative net amount is reported in the Totals Request. |

<details><summary>Test data - actual, step 1: TD-TC-035450.step1.return.json (click to expand)</summary>

```json
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "124",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "7",
        "CardType": "073"
      },
      "AccountNumber": "5560855970705172",
      "CardDiscretionaryBlockData": "28062017037012268410",
      "EncryptedPINBlockData": "26F4907DBEFE3623BB1C997424CB5AEB6796",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "354501",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601219C01209F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608CEA9BDF50F331D309F2701809F3303E0F0C89F34035E03029F3501229F360283059F370472EF40219F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-035450.step1.return.json (changed lines end with //)</summary>

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "124",  // I-01: recalculate: 111 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {  // D-11: A value that meets: Transaction Type '7' = Merchandise return; Card Type '073' = see Appendix E.
        "TransactionType": "7",
        "CardType": "073"
      },
      "AccountNumber": "5560855970705172",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "28062017037012268410",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "26F4907DBEFE3623BB1C997424CB5AEB6796",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "354501",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601219C01209F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608CEA9BDF50F331D309F2701809F3303E0F0C89F34035E03029F3501229F360283059F370472EF40219F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-035450.step2.totals.json (click to expand)</summary>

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
      "HardwareVersion": "AT8E81SA",
      "SoftwareVersion": "EE1MFV0K",
      "FirmwareVersion": "N41DVHE7",
      "SequenceNumber": "354502",
      "CurrencyCode": "840",
      "GrandTotal": "00000000",
      "CardLabel": "EF  ",
      "CardTypeTotalCount": "00001",
      "CardTypeTotalAmount": "00000000"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 2: TD-TC-035450.step2.totals.json (changed lines end with //)</summary>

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
      "HardwareVersion": "AT8E81SA",
      "SoftwareVersion": "EE1MFV0K",
      "FirmwareVersion": "N41DVHE7",
      "SequenceNumber": "354502",
      "CurrencyCode": "840",
      "GrandTotal": "00000000",
      "CardLabel": "EF  ",  // D-11: A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.
      "CardTypeTotalCount": "00001",
      "CardTypeTotalAmount": "00000000"
    }
  }
}
```

</details>

## How to demonstrate the defects during the BA discussion

1. **Follow-on steps send the keyed card's expiry as MMYY instead of YYMM** - open [TC-035323](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L142) and read the test name and objective, then open [TD-TC-035323.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035323.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData`: actual `0928`; expected: `CardDiscretionaryBlockData` = `2809` - the expiry as YYMM (the original's MMYY `0928` with month and year swapped), as every follow-on transaction sends it.
2. **Other negative tests that break a second rule besides the one under test** - open [TC-035323](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L142) and read the test name and objective, then open [TD-TC-035323.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035323.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode`: actual `0073`; expected: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '073' = see Appendix E.
3. **Totals Request does not match the transactions of the flow** - open [TC-035449](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L247) and read the test name and objective, then open [TD-TC-035449.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035449.step3.totals.json#L5) → `Totals Data Segment`: actual `count 00001, amount 00000000, grand total 00000000`; expected: Leave out the EF bucket and send Grand Total 00000000
4. **Negative tests whose premise is not in ATL105 - the expected decline is not justified** - open [TC-035276](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L103) and read the test name and objective, then open test case record [test_cases.jsonl line 103](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L103) → `test_objective`: actual `test_objective` = `Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 Bank of America/Deluxe EBT card (transaction not supported) -> declined`; expected Response Code `1`; expected: Remove or rewrite the test around a rule ATL105 states.
5. **The Terminal Identifier is a generated placeholder, yet the test cases are marked ready** - open [TC-035323](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L142) and read the test name and objective, then open [TD-TC-035323.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035323.step1.purchase.json#L9), [TD-TC-035323.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035323.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier`: actual `JX41894821001`; expected: Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier.
6. **Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)** - open [TC-035449](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L247) and read the test name and objective, then open [TD-TC-035449.step1.return.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035449.step1.return.json#L10) → `Standard Message Data Segment → PromptCode`: actual `7073`; expected: A value that meets: Transaction Type '7' = Merchandise return; Card Type '073' = see Appendix E.
7. **'Different terminal' negative tests use a terminal BUYPASS does not know** - open [TC-035179](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L14) and read the test name and objective, then open [TD-TC-035179.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035179.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier`: actual `JX41894821002`; expected: Use a second real terminal of the same merchant.
8. **EMV chip data is generated, not captured from a card or simulator** - open [TC-035178](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L13) and read the test name and objective, then open [TD-TC-035178.step1.purchase.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035178.step1.purchase.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum`: actual `2012091700000100000102171`; expected: Confirm the checksum of the host's current CA Public Key file before execution.
9. **Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value)** - open [TC-035323](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L142) and read the test name and objective, then open [TD-TC-035323.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035323.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber`: actual `5560910391128189`; expected: Client to supply the value; recalculate the segment length when it is filled in.
10. **Expiry format for stored credentials (entry mode 10) not stated** - open [TC-035389](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L196) and read the test name and objective, then open Card Discretionary Block Data (entry mode 10 steps): actual `0632`; expected: Confirm the expiry format for entry mode 10 with BUYPASS.
11. **Expected Response Code not stated for a step, or several codes accepted** - open [TC-035449](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L247) and read the test name and objective, then open test case record [test_cases.jsonl line 247](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L247) → `step 1 expected_response`: actual `step 1 expected_response` = `null`; expected: State the expected Response Code for this transaction type (from BUYPASS or a reference run).
12. **Totals Request device versions are generated placeholders** - open [TC-035449](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L247) and read the test name and objective, then open [TD-TC-035449.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035449.step3.totals.json#L5) → `Totals Data Segment`: actual `6JI9MNHO, 66W1PDM8, QOM2JO7A`; expected: Use the versions of the certified device that runs the test.
13. **Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts** - open [TC-035450](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L248) and read the test name and objective, then open [TD-TC-035450.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035450.step2.totals.json#L5) → `Totals Data Segment`: actual `count 00001, amount 00000000, grand total 00000000`; expected: Confirm with BUYPASS how a negative net amount is reported in the Totals Request.
14. **ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context** - open [TC-035378](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L187) and read the test name and objective, then open test case record [test_cases.jsonl line 187](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L187) → `spec_basis[7]`: actual `spec_basis[7]` = `p.153: "stored credential POS Entry Mode value of '10'"`; expected: Quote the text exactly as it appears on the page.

## Summary for BA

**14 defects in 14 of the 14 test cases; 6 of them are high priority.**

Raised in the BA defect log:

- Negative tests whose premise is not in ATL105 - the expected decline is not justified - 2 test case(s) (BA review 19-11-2026 (Segment 108); new in this run (0 test cases in 27-11)).

Also found by the validator (high priority):

- Follow-on steps send the keyed card's expiry as MMYY instead of YYMM - 3 test case(s) (new in this run (0 test cases in 27-11)).
- Other negative tests that break a second rule besides the one under test - 7 test case(s) (also in 27-11 (3 test cases)).
- Totals Request does not match the transactions of the flow - 2 test case(s) (also in 27-11 (28 test cases)).
- The Terminal Identifier is a generated placeholder, yet the test cases are marked ready - 14 test case(s) (also in 27-11 (838 test cases)).
- Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator) - 7 test case(s) (also in 27-11 (11 test cases)).

Medium and low priority: 'Different terminal' negative tests use a terminal BUYPASS does not know (1); EMV chip data is generated, not captured from a card or simulator (8); Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value) (14); Expiry format for stored credentials (entry mode 10) not stated (2); Expected Response Code not stated for a step, or several codes accepted (4); Totals Request device versions are generated placeholders (4); Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts (1); ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context (1).

The risk is misleading test results and coverage, not a demonstrated host defect: the requests must match the scenario each test claims, and nothing can run before the real client values are supplied.

## ATL105 v2026-5 compendium grounding

The validator quotes the ATL105 specification text of release 2026-4 (above). Every defect kind of this sheet is also linked to the rules of the BUYPASS ATL105 v2026-5 Reference Compendium (847 rules, recorded in `knowledge_base/atl105_knowledge.db`). **Basis** = the compendium rule states the requirement the defect checks; **related** = rules to read with the finding; **outside the compendium** = the requirement is in a chapter the compendium does not cover, so the 2026-4 text quoted above is the only basis. Each rule id below was checked against the knowledge base when this sheet was written.

| Defect id | Defect | Test cases in the run | Compendium basis (v2026-5) | Related rules | Outside the compendium |
|---|---|---:|---|---|---|
| D-16 | Follow-on step sends the keyed card's MMYY expiry instead of YYMM | 53 | - | ELEM-A-RULE-036, ELEM-A-RULE-016, ELEM-A-RULE-015 | The card data of a follow-on (reversal, time-out reversal, cancellation, void, completion) as YYMM is stated in ATL105 Chapter 10 (Sections 10.1.8.2 and 10.1.1.2 of release 2026-4), which the compendium does not cover; the validator quotes that text word for word. |
| D-09 | A negative test breaks more than the one rule it is meant to break | 88 | - | VARINFO-RULE-044, ELEM-A-RULE-112, CODE-RULE-033, ELEM-A-RULE-016 | - |
| D-01 | Totals Request: card bucket count/amount does not match the transactions of the flow | 8 | CODE-RULE-052, CODE-RULE-053, SEG-RULE-058, SEG-RULE-059 | SEG-RULE-057 | - |
| C-02 | Negative test premise contradicts ATL105 (the rule it claims to break does not exist) | 2 | - | SEG-RULE-061, SEG-RULE-043 | - |
| I-01 | Terminal Identifier is a generated placeholder | 364 | - | ELEM-A-RULE-111, ELEM-A-RULE-112, SEG-RULE-008 | - |
| D-11 | Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator) | 275 | - | SEG-RULE-007, SEG-RULE-012, VARINFO-RULE-013, VARINFO-RULE-044, VARINFO-RULE-098, VARINFO-RULE-059, SEG-RULE-116 | - |
| C-07 | 'Different terminal' negative uses a generated terminal that is not set up at BUYPASS | 26 | - | ELEM-A-RULE-112, CODE-RULE-033, VARINFO-RULE-084 | - |
| I-04 | EMV chip data is generated, not from a card / simulator | 113 | - | SEG-RULE-116, ELEM-B-RULE-083 | - |
| I-12 | Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value) | 364 | - | SEG-RULE-073, SEG-RULE-002 | - |
| C-04 | Expected Response Code not stated for a step, or several codes accepted | 150 | - | ELEM-A-RULE-090, ELEM-A-RULE-091, ELEM-A-RULE-092 | - |
| I-05 | Totals Request device versions are generated placeholders | 40 | - | SEG-RULE-055, SEG-RULE-056 | - |
| S-01 | Expiry format for stored credentials (entry mode 10) not stated | 37 | - | CODE-RULE-024, VARINFO-RULE-060, ELEM-A-RULE-036, ELEM-A-RULE-016 | - |
| S-06 | Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts | 8 | - | CODE-RULE-052 | - |
| Q-03 | Quote is not word-for-word | 33 | - | - | - |
| Q-04 | Citation or device checkpoint from an unrelated section or document | 1 | - | - | - |

Basis rules, word for word from the compendium:

- **CODE-RULE-052** (compendium p.292; spec p9-8): "Local totals: Purchase +count/+amount; Reversal −count/−amount; Merchandise Return +count/−amount; Account Verify +count only. p9-8"
- **CODE-RULE-053** (compendium p.292; spec p9-8): "Grand total excludes AO, SV1, SV3, SV4, HD; non-gift card cancellations subtract from AO. p9-8"
- **SEG-RULE-058** (compendium p.39; spec p12-20): "Seg 105 card type with no data -> its category total is not sent (sent only when data occurs). (p12-20)"
- **SEG-RULE-059** (compendium p.39; spec p12-20): "Seg 105 category totals -> identified by Card Label (4), Count (5), Amount (8). (p12-20)"

### v2026-5 rule changes that touch this run

Segments sent by the run's requests: 100 (548), 103 (9), 105 (40), 111 (549), 130 (113). Appendix I tables sent in Segment 111: 003 (10), 004 (1), 005 (549), 006 (8), 007 (7), 012 (8), 014 (8), 018 (8), 028 (2), 029 (2), 030 (173), 031 (549), 032 (59), 040 (2), 041 (8), 042 (8), 049 (58), 055 (8), 060 (8), 082 (8).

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
Run key `bank_of_america_deluxe_ebt:main:20261130-174119-c36584` - 28 result(s) recorded by the AI / SME review between 2026-11-30T18:09 and 2026-11-30T18:23: NEEDS_SME 13 · REJECTED 7 · COMPLIANT 5 · CONFIRMED 3. Every rule id and quote was checked against the ATL105 v2026-5 compendium when it was recorded (`add-finding` refuses anything else); corrected results are replaced by their correction.

| # | Result id | Verdict | Test case | Defect id | Field | Observed | Expected | Compendium basis | Confidence | Rationale | By |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | `dac67428` | **COMPLIANT** | TC-035166 | NONE | Segment 111 -> Table 082 | `Table 082 (absent)` | Table 082 on Incremental Authorization transaction types | CODE-RULE-063 | high | Worklist main A1: Opened TD-TC-035166.json and its sidecar. The test case is a Purchase/Capture approved (BR58_TS1_TC4), not an Incremental Authorization series, so the rule's Table 082 expectation does not apply to this request. | copilot |
| 2 | `275d05b1` | **COMPLIANT** | TC-035166 | NONE | Segments 102/111 -> non-fuel product measurement | `No Segment 102 or Table 078` | Apply when non-fuel product data is carried | ELEM-B-RULE-140 | high | Worklist main A2: Opened TD-TC-035166.json and its sidecar. The request has no product-code segment or Table 078; compliance is limited to the absence of this conditional payload - no fleet product payload was validated. | copilot |
| 3 | `97ebd4c4` | **COMPLIANT** | TC-035184 | NONE | Segment 111 -> Table 082 | `Present, length 004, value 6249` | Table 082 with a 4-character Terminal Transaction Number | VARINFO-RULE-195 | high | Worklist main A3: Opened TD-TC-035184.json and its sidecar. The 'Decision table: Purchase/Capture with incremental = original' (BR58_TS1_TC22) request sends Table 082 with length 004 (6249, an awaited client value). The mandate is for Discover only; the Bank of America Deluxe EBT request carries the | copilot |
| 4 | `cb8f4f0c` | **NEEDS_SME** | TC-035184 | NONE | Segment 111 -> Table 082 | `6249; awaiting_client_value` | Unique TTN per open original IA; retained across its series | VARINFO-RULE-196 | medium | Worklist main A4: Opened TD-TC-035184.json and its sidecar, which explicitly awaits a unique client/simulator transaction ID for Table 082. A single original request with a provisional value cannot establish terminal-wide uniqueness or retention across subsequent transactions of the series. | copilot |
| 5 | `778d3d43` | **COMPLIANT** | TC-035184 | NONE | Segment 111 -> Table 082 | `Present, length 004, value 6249` | Table 082 may be sent; the optionality statement covers Visa / MasterCard / Amex | VARINFO-RULE-197 | high | Worklist main A5: Opened TD-TC-035184.json and its sidecar. The rule makes Table 082 optional for Visa, MasterCard and Amex; the Bank of America Deluxe EBT request sends it anyway, so its presence cannot break the rule. | copilot |
| 6 | `60e00533` | **COMPLIANT** | TC-035278 | NONE | Segment 111 -> Table 032 | `08001I` | Do not send or interpret sub-table 11 as a refund authorization indicator | VARINFO-RULE-167 | high | Worklist main A6: Opened TD-TC-035278.json and its sidecar; Table 032 carries sub-table(s) 08, not the reserved sub-table 11. | copilot |
| 7 | `b2a157de` | **NEEDS_SME** | TC-035378 | NONE | Request I-049/18; response K-034 | `I-049=021C; gating sub-table 18 absent; no captured response` | Check a returned Table 034 against its request gate | ADDINFO-RULE-046 | medium | Worklist main A7: Opened TD-TC-035378.json and its sidecar. The request lacks Table 049 sub-table 18, but no actual Segment 112 response is supplied; the response table's presence, value and length cannot be certified from a request. | copilot |
| 8 | `5a08d71d` | **NEEDS_SME** | TC-035378 | NONE | Request I-049/22; response K-038 | `I-049=021C; gating sub-table 22 absent; no captured response` | Check a returned Table 038 against its request gate | ADDINFO-RULE-051 | medium | Worklist main A8: Opened TD-TC-035378.json and its sidecar. The request lacks Table 049 sub-table 22, but no actual Segment 112 response is supplied; the response table's presence, value and length cannot be certified from a request. | copilot |
| 9 | `e4d21105` | **NEEDS_SME** | TC-035378 | NONE | Request I-049/26; response K-039 | `I-049=021C; gating sub-table 26 absent; no captured response` | Check a returned Table 039 against its request gate | ADDINFO-RULE-058 | medium | Worklist main A9: Opened TD-TC-035378.json and its sidecar. The request lacks Table 049 sub-table 26, but no actual Segment 112 response is supplied; the response table's presence, value and length cannot be certified from a request. | copilot |
| 10 | `8ee6a0fa` | **NEEDS_SME** | TC-035378 | NONE | Request I-049/25; response K-044 | `I-049=021C; gating sub-table 25 absent; no captured response` | Check a returned Table 044 against its request gate | ADDINFO-RULE-060 | medium | Worklist main A10: Opened TD-TC-035378.json and its sidecar. The request lacks Table 049 sub-table 25, but no actual Segment 112 response is supplied; the response table's presence, value and length cannot be certified from a request. | copilot |
| 11 | `1840e852` | **NEEDS_SME** | TC-035378 | NONE | Request I-049/27; response K-045 | `I-049=021C; gating sub-table 27 absent; no captured response` | Check a returned Table 045 against its request gate | ADDINFO-RULE-061 | medium | Worklist main A11: Opened TD-TC-035378.json and its sidecar. The request lacks Table 049 sub-table 27, but no actual Segment 112 response is supplied; the response table's presence, value and length cannot be certified from a request. | copilot |
| 12 | `72a202b0` | **NEEDS_SME** | TC-035378 | NONE | Request I-049/28; response K-046 | `I-049=021C; gating sub-table 28 absent; no captured response` | Check a returned Table 046 against its request gate | ADDINFO-RULE-062 | medium | Worklist main A12: Opened TD-TC-035378.json and its sidecar. The request lacks Table 049 sub-table 28, but no actual Segment 112 response is supplied; the response table's presence, value and length cannot be certified from a request. | copilot |
| 13 | `71240cc8` | **NEEDS_SME** | TC-035378 | NONE | Request I-049/30; response K-047 | `I-049=021C; gating sub-table 30 absent; no captured response` | Check a returned Table 047 against its request gate | ADDINFO-RULE-063 | medium | Worklist main A13: Opened TD-TC-035378.json and its sidecar. The request lacks Table 049 sub-table 30, but no actual Segment 112 response is supplied; the response table's presence, value and length cannot be certified from a request. | copilot |
| 14 | `ca96bf4e` | **NEEDS_SME** | TC-035323 | D-16 (FIELD_12) | Step 2 Segment 100 -> CardDiscretionaryBlockData | `0928 (step 1 keyed MMYY 0928; Table 005=011)` | BUYPASS-confirmed follow-on card data format for Bank of America Deluxe EBT (if YYMM as for credit, debit and stored value: 2809) | - | medium | Worklist main C1: Opened TD-TC-035323.step1.purchase.json and TD-TC-035323.step2.reversal.json (line 15) with their sidecars. Step 2 is a follow-on of the keyed step 1 (expiry MMYY 0928) and repeats 0928, which read in the storage format YYMM is month 28 - not a valid month. ATL105 states the YYMM f | copilot |
| 15 | `12c20037` | **REJECTED** | TC-035178 | D-09 (FIELD_78) | Segment 100 -> PromptCode -> CardType | `0073 (card type 073)` | An Appendix E-2b financial card type of the EBT family (073 is listed as '073 EBT food stamps EBT'); not 020 Credit | - | high | Worklist main C2: Opened TD-TC-035178.step1.purchase.json. The validator expects card type 020 (Credit) on every request, but this is a Bank of America Deluxe EBT test and Appendix E-2b lists 073 as a financial Prompt Code card type of the EBT family; the 'not 020' finding is a framework false posit | copilot |
| 16 | `254f454a` | **CONFIRMED** | TC-035449 | D-01 (TOTALS_FLOW_MISMATCH) | Step 3 Segment 105 -> totals | `EF count 00001, amount 00000000, grand total 00000000` | Either no bucket (the void cancels the return) or the return's own effect - never count 1 with amount 0 | CODE-RULE-052 | medium | Worklist main C3: Opened all 3 requests and sidecars: a Merchandise Return of 1500 (count +1, amount -1500) and its Void of a Merchandise Return. Section 9.2 does not state the void's bucket effect (the sidecar says so too), but neither reading - the void cancels the return (no bucket) or leaves it  | copilot |
| 17 | `3ebb049f` | **REJECTED** | TC-035276 | C-02 (X_NEG_PREMISE) | Test objective (negative premise) | `Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 Bank of America/Deluxe EBT card (transaction not suppor` | Keep the negative test: Mail/Phone Reversal is not a supported EBT transaction | - | high | Worklist main C4: Opened TD-TC-035276.json. The validator checks the premise against the credit card list of Section 10.1.2, but this is a test of Bank of America Deluxe EBT: the EBT list of supported transactions does not include Mail/Phone Reversal, so the negative premise is grounded. | copilot |
| 18 | `a9e40f52` | **REJECTED** | TC-035166 | D-11 (FIELD_78) | Segment 100 -> PromptCode -> CardType | `0073 (card type 073)` | An Appendix E-2b financial card type of the EBT family (073 is listed as '073 EBT food stamps EBT'); not 020 Credit | - | high | Worklist main C5: Opened TD-TC-035166.json. The validator expects card type 020 (Credit) on every request, but this is a Bank of America Deluxe EBT test and Appendix E-2b lists 073 as a financial Prompt Code card type of the EBT family; the 'not 020' finding is a framework false positive for this ne | copilot |
| 19 | `011774bf` | **REJECTED** | TC-035179 | C-07 (X_NEG_RANDOM_TERMINAL) | Step 2 Segment 100 -> TerminalIdentifier | `JX41894821002 (step 1 JX41894821001)` | A second terminal assigned and set up by BUYPASS for execution | - | high | Worklist main C6: Opened TD-TC-035179.step1.purchase.json, TD-TC-035179.step2.reversal.json and their sidecars. The different-terminal step deliberately uses a second generated Terminal Identifier (JX41894821002); the recorded BA/dev decision for C-07 classes this generated terminal as an environmen | copilot |
| 20 | `eeb23703` | **NEEDS_SME** | TC-035277 | C-04 (EXPECTED_RESPONSE_OPEN) | Expected Response Code | `any of 0, 2` | An operation-specific Response Code oracle | - | medium | Worklist main C7: Opened the test case definition, its request(s) and sidecar(s); the definition accepts several Response Codes (any of 0, 2) instead of one. Keep the unresolved oracle for the SME rather than assert a code not supplied by verified evidence. Files opened: TD-TC-035277.json. | copilot |
| 21 | `efeb2055` | **NEEDS_SME** | TC-035378 | S-01 (COF_EXPIRY_FORMAT) | Segment 100 -> CardDiscretionaryBlockData | `0431` | Clarify the expiry format for stored credentials | ELEM-A-RULE-036 | medium | Worklist main C8: Opened TD-TC-035378.json. The opened request uses stored-credential entry mode 10, not manual entry. The cited MMYY rule is conditional on manually keyed cards and cannot decide the stored-credential layout. | copilot |
| 22 | `c4aacce5` | **NEEDS_SME** | TC-035450 | S-06 (TOTALS_NEGATIVE_NET) | Segment 105 -> totals | `count 00001, amount 00000000, grand total 00000000` | BUYPASS-confirmed encoding of a negative amount after the return | CODE-RULE-052 | medium | Worklist main C9: Opened both requests and sidecars. The return reduces the dollar total, but no signed representation of a negative amount is established and the sidecar awaits the device totals. Files opened: TD-TC-035450.step1.return.json, TD-TC-035450.step2.totals.json. | copilot |
| 23 | `14b9709a` | **CONFIRMED** | TC-035166 | I-12 (KB_DECLARED_STAND_IN) | Standard Message Data Segment -> AccountNumber | `5569535858361790` | Replace with the client value declared by the matching sidecar | - | high | Worklist main E1: Opened TD-TC-035166.json (line 14) and its test_data_meta sidecar; valueSubstitutions declares this exact wireKey and sentValue as awaiting_client_value. The comparison-only finding is awaiting input, not a test-data defect; unrelated format/content findings are not rejected. | copilot |
| 24 | `1e41492b` | **CONFIRMED** | TC-035178 | I-12 (KB_DECLARED_STAND_IN) | Standard Message Data Segment -> AccountNumber | `5533050302624366` | Replace with the client value declared by the matching sidecar | - | high | Worklist main E2: Opened TD-TC-035178.step1.purchase.json (line 14) and its test_data_meta sidecar; valueSubstitutions declares this exact wireKey and sentValue as awaiting_client_value. The comparison-only finding is awaiting input, not a test-data defect; unrelated format/content findings are not  | copilot |
| 25 | `7670e472` | **NEEDS_SME** | TC-035323 | D-16 (FIELD_12) | Step 2 Segment 100 -> CardDiscretionaryBlockData | `0928 (step 1 keyed MMYY 0928; Table 005=011)` | BUYPASS-confirmed follow-on card data format for Bank of America Deluxe EBT (if YYMM as for credit, debit and stored value: 2809) | - | medium | Worklist main E3: Opened TD-TC-035323.step1.purchase.json and TD-TC-035323.step2.reversal.json (line 15) with their sidecars. Step 2 is a follow-on of the keyed step 1 (expiry MMYY 0928) and repeats 0928, which read in the storage format YYMM is month 28 - not a valid month. ATL105 states the YYMM f | copilot |
| 26 | `16dcc7c0` | **REJECTED** | TC-035389 | D-09 (COF_INDICATORS_MISSING) | Step 1 Segment 111 -> Table 056 sub-table 09 | `Table 005=101, 032=08001C, 049=021C; Table 056 not sent` | No Table 056 sub-table 09 for a Bank of America Deluxe EBT card; the COF indicators 032/08 and 049/02 are sent | - | high | Additional review of easy-read card P4 (COF_INDICATORS_MISSING, not in the worklist): opened TD-TC-035389.step1.purchase.json and its sidecar. The subsequent credential-on-file request already sends Table 032/08=C and Table 049/02=C. The only item the validator misses is Table 056 sub-table 09, the  | copilot |
| 27 | `41c00652` | **REJECTED** | TC-035194 | D-11 (FIELD_105_13) | Step 2 Segment 105 -> CardLabel | `'EF'` | 'EF' (Section 9.2 category of this flow), as sent | - | high | Additional review of easy-read card P7 (FIELD_105_13, not in the worklist): opened TD-TC-035194.step1.purchase.json, TD-TC-035194.step2.totals.json. The totals request (line 20) uses the 'EF' category and EBT food stamp transactions (card type 073), which Section 9.2 groups under 'EF'. The validator | copilot |
| 28 | `7076b513` | **REJECTED** | TC-035378 | D-11 (COF_INDICATORS_MISSING) | Step 1 Segment 111 -> Table 056 sub-table 09 | `Table 005=101, 032=08001C, 049=021C; Table 056 not sent` | No Table 056 sub-table 09 for a Bank of America Deluxe EBT card; the COF indicators 032/08 and 049/02 are sent | - | high | Additional review of easy-read card P8 (COF_INDICATORS_MISSING, not in the worklist): opened TD-TC-035378.json and its sidecar. The subsequent credential-on-file request already sends Table 032/08=C and Table 049/02=C. The only item the validator misses is Table 056 sub-table 09, the MasterCard MIT/ | copilot |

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
- **compendium p.274** [result 15]: "073 EBT food stamps EBT"
- **CODE-RULE-052** (compendium p.292; spec p9-8) [result 16]: "Merchandise Return +count/−amount"
- **ATL105 2026-3, PDF p.112** [result 17]: "The following transaction types are supported for EBT processing:"
- **compendium p.274** [result 18]: "073 EBT food stamps EBT"
- **ELEM-A-RULE-036** (compendium p.80; spec p13-32) [result 21]: "Manually keyed card → expiration date MMYY in No. 12"
- **CODE-RULE-052** (compendium p.292; spec p9-8) [result 22]: "Merchandise Return +count/−amount"
- **ATL105 2026-3, PDF p.92** [result 25]: "followed by the 4 digit Expiration Date (Storage format – YYMM)"
- **ATL105 2026-3, PDF p.142** [result 26]: "used to indicate category and subcategory data for Cardholder initiated transaction (CIT) and Merchant initiated transactions (MIT) for MasterCard card type"
- **ATL105 2026-3, PDF p.69** [result 27]: "EF Electronic benefits transfer—Food stamps"
- **ATL105 2026-3, PDF p.142** [result 28]: "used to indicate category and subcategory data for Cardholder initiated transaction (CIT) and Merchant initiated transactions (MIT) for MasterCard card type"
<!-- ATL105-KB:AI-REVIEW:END -->

<a id="appendix"></a>

## Appendix - run files checked, documents and how this sheet was produced

The run's `MANIFEST.json` lists 1,250 files with their SHA-256; 1,250 of them are in the folder. Files these test cases use:

| File | SHA-256 | Same as MANIFEST.json |
|---|---|---|
| [test_cases/test_cases.jsonl](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl) | `880ff12662f9effa…` | yes |
| [test_data/TD-TC-035323.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035323.step1.purchase.json) | `926ac158fc88b07c…` | yes |
| [test_data/TD-TC-035323.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035323.step2.reversal.json) | `c5b69848ae52b7ed…` | yes |
| [test_data/TD-TC-035356.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035356.step1.purchase.json) | `8b34f6e55a3426c5…` | yes |
| [test_data/TD-TC-035356.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035356.step2.reversal.json) | `12f1533cdc7b83b1…` | yes |
| [test_data/TD-TC-035178.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035178.step1.purchase.json) | `1b521de0d4794b60…` | yes |
| [test_data/TD-TC-035178.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035178.step2.reversal.json) | `d5e8bcdaa64fec71…` | yes |
| [test_data/TD-TC-035389.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035389.step1.purchase.json) | `f20f48d760ff6130…` | yes |
| [test_data/TD-TC-035389.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035389.step2.reversal.json) | `f163bebf673e336c…` | yes |
| [test_data/TD-TC-035449.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035449.step1.return.json) | `8c8aecb839749f79…` | yes |
| [test_data/TD-TC-035449.step2.void-return.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035449.step2.void-return.json) | `520c201370911083…` | yes |
| [test_data/TD-TC-035449.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035449.step3.totals.json) | `8e98236dee4fae5c…` | yes |
| [test_data/TD-TC-035458.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035458.step1.return.json) | `be1b4f35cc173cae…` | yes |
| [test_data/TD-TC-035458.step2.void-return.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035458.step2.void-return.json) | `aaa1ecb7b065e19a…` | yes |
| [test_data/TD-TC-035458.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035458.step3.totals.json) | `936733815a1a2c80…` | yes |
| [test_data/TD-TC-035276.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035276.json) | `b6efac3aca11cb94…` | yes |
| [test_data/TD-TC-035575.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035575.json) | `5b154bbd562e1bdf…` | yes |
| [test_data/TD-TC-035166.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035166.json) | `8a2ae22ab7968c03…` | yes |
| [test_data/TD-TC-035194.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035194.step1.purchase.json) | `a890fb70e8f4b3b2…` | yes |
| [test_data/TD-TC-035194.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035194.step2.totals.json) | `82cd230ee06c850a…` | yes |
| [test_data/TD-TC-035277.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035277.json) | `cba139b11f367e8f…` | yes |
| [test_data/TD-TC-035378.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035378.json) | `a18fd77741feca6e…` | yes |
| [test_data/TD-TC-035179.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035179.step1.purchase.json) | `8fce28e94be27701…` | yes |
| [test_data/TD-TC-035179.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035179.step2.reversal.json) | `f3b87a1aee7a0fb5…` | yes |
| [test_data/TD-TC-035450.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035450.step1.return.json) | `7fb4ea4f7f2a5249…` | yes |
| [test_data/TD-TC-035450.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035450.step2.totals.json) | `f440723d373ba44a…` | yes |

The other 564 test data files of the run were read as well, for the checks across test cases (Sequence Number per terminal, identical requests).

| Document | What it is |
|---|---|
| [Result_MD_Folder/ATL105-TD-Validation-Summary.md](Result_MD_Folder/ATL105-TD-Validation-Summary.md) | Summary: every finding with the ATL105 section, PDF page, printed page and exact text, how to check it by hand and the fix |
| [Result_MD_Folder/TC-035323.md](Result_MD_Folder/TC-035323.md) | BR58_TS5_TC10: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-035356.md](Result_MD_Folder/TC-035356.md) | BR58_TS6_TC10: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-035178.md](Result_MD_Folder/TC-035178.md) | BR58_TS1_TC16: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-035389.md](Result_MD_Folder/TC-035389.md) | BR58_TS7_TC10: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-035449.md](Result_MD_Folder/TC-035449.md) | BR58_TS9_TC6: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-035458.md](Result_MD_Folder/TC-035458.md) | BR58_TS10_TC6: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-035276.md](Result_MD_Folder/TC-035276.md) | BR58_TS3_TC32: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-035575.md](Result_MD_Folder/TC-035575.md) | BR58_TS1_TC2: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-035166.md](Result_MD_Folder/TC-035166.md) | BR58_TS1_TC4: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-035194.md](Result_MD_Folder/TC-035194.md) | BR58_TS1_TC32: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-035277.md](Result_MD_Folder/TC-035277.md) | BR58_TS3_TC33: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-035378.md](Result_MD_Folder/TC-035378.md) | BR58_TS7_TC1: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-035179.md](Result_MD_Folder/TC-035179.md) | BR58_TS1_TC17: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-035450.md](Result_MD_Folder/TC-035450.md) | BR58_TS9_TC7: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Manual Validation/TC-035323-Manual-Validation.md](Manual%20Validation/TC-035323-Manual-Validation.md) | BR58_TS5_TC10: step-by-step manual validation guide with the ATL105 extracts |
| [Manual Validation/TC-035356-Manual-Validation.md](Manual%20Validation/TC-035356-Manual-Validation.md) | BR58_TS6_TC10: step-by-step manual validation guide with the ATL105 extracts |
| [Manual Validation/TC-035178-Manual-Validation.md](Manual%20Validation/TC-035178-Manual-Validation.md) | BR58_TS1_TC16: step-by-step manual validation guide with the ATL105 extracts |
| [Manual Validation/TC-035389-Manual-Validation.md](Manual%20Validation/TC-035389-Manual-Validation.md) | BR58_TS7_TC10: step-by-step manual validation guide with the ATL105 extracts |
| [Manual Validation/TC-035276-Manual-Validation.md](Manual%20Validation/TC-035276-Manual-Validation.md) | BR58_TS3_TC32: step-by-step manual validation guide with the ATL105 extracts |

Produced with (from `core-auth-ai-validation-framework/regression-artifact-validator`): `python knowledge_base/atl105_kb.py validate-run --run C:\Users\F5QGZOJ\Downloads\65_BR_dump_27_11\bank_of_america_deluxe_ebt --out "C:\Users\F5QGZOJ\OneDrive - Fiserv Corp\Desktop\TestAISol\core-auth-ai-validation-framework\regression-artifact-validator\65_BR_dump_27_11_output\bank_of_america_deluxe_ebt" --label 65BR-27-11 --compare-to mastercard_Credit_27_11_24:main:20261127-171107-62a3bc --sheet Bank_of_America_Deluxe_EBT_Defect_Demo_Sheet.md`. The validator ran on all 365 test cases of the run; this sheet covers the test cases above.

