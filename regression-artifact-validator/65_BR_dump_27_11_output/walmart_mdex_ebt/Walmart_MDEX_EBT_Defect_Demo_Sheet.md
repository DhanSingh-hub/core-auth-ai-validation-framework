# Walmart MDEX EBT run 65BR-27-11: defect demo sheet for the BA review

> <!-- ATL105-KB:EASY-READ --> **Easier to read:** [Walmart_MDEX_EBT_Defect_Sheet_Easy_Read.md](Walmart_MDEX_EBT_Defect_Sheet_Easy_Read.md) lists only the defects, each with one example test case - test data, where the issue is, actual and expected value, what is wrong, and the ATL105 2026-3 PDF page to check it by hand. This sheet keeps the full technical detail.

## Purpose and scope

This sheet validates the AI-generated run `walmart_mdex_ebt` (main run, 365 test cases) with the ATL105 validator and the ATL105 v2026-5 knowledge base. It shows what changed since the previous recorded run, every defect the validator finds with all affected test cases, and the actual and expected test data of representative test cases. Every finding was produced by the ATL105 validator from the test case definitions and their test data files, every ATL105 text quoted here was found word for word on its PDF page, and every compendium rule cited was checked against the knowledge base.

| Item | Value |
|---|---|
| Run | [walmart_mdex_ebt](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/) - MasterCard Credit run of 27 Nov 2026, build `atl105-full-generated-2d8263e1d1` (only this run was used; its files were checked against the run's own MANIFEST.json - see the appendix) |
| Specification | BUYPASS Platform ATL105 Message Format Specifications, release 2026-4 (October 09, 2026) - the attached `BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-4 (1).pdf` |
| Test cases | [TC-034903](#tc-034903), [TC-034936](#tc-034936), [TC-034758](#tc-034758), [TC-034969](#tc-034969), [TC-035029](#tc-035029), [TC-035038](#tc-035038), [TC-034856](#tc-034856), [TC-035155](#tc-035155), [TC-034746](#tc-034746), [TC-034774](#tc-034774), [TC-034857](#tc-034857), [TC-034958](#tc-034958), [TC-034759](#tc-034759), [TC-035030](#tc-035030) |
| AI result | FAIL 14 |
| Readiness | 14 `pending_sme` |

- **TC** = test case: what the test says it will exercise (`test_cases.jsonl`, one test case per line).
- **TD** = test data: the request prepared for transmission to the host (`test_data/TD-TC-....json`).
- **DS** = data segment (Segment 100, 111, ...); **on the wire** = actually included in the transmitted request.
- **Element** = ATL105 data element (Chapter 13); **Table** = Variable Information table in Segment 111 (Appendix I).
- **FAIL** = must be fixed; **BLOCKED** = cannot run until a client or run-time value is supplied; **REVIEW** = to correct or to confirm with BUYPASS.

These are composition defects in the delivered test cases and test data, found by reading them against ATL105 - not observed production failures. No host transactions were executed for this review.

## What changed since the 27-11 run

The same validator (same ATL105 rules) was run on the 27-11 run (`mastercard_Credit_27_11_24`, 839 test cases, 1,440 test data files: FAIL 34 · BLOCKED 804 · REVIEW 1) and on this run (365 test cases, 589 test data files: FAIL 363 · BLOCKED 1 · REVIEW 1), so the counts below can be compared. Both runs are recorded in the ATL105 knowledge base (run keys `mastercard_Credit_27_11_24:main:20261127-171107-62a3bc` and `walmart_mdex_ebt:main:20261130-172642-da3b0b`). A regenerated run changes test case ids, names and scenario numbers, so the defects are compared by kind.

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

[TC-034903](#tc-034903), [TC-034904](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L143), [TC-034905](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L144), [TC-034906](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L145), [TC-034911](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L149), [TC-034912](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L150), [TC-034913](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L151), [TC-034914](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L152), [TC-034915](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L153), [TC-034916](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L154), [TC-034917](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L155), [TC-034918](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L156), [TC-034936](#tc-034936), [TC-034937](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L170), [TC-034938](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L171), [TC-034939](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L172), [TC-034944](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L176), [TC-034945](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L177), [TC-034946](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L178), [TC-034947](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L179), [TC-034948](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L180), [TC-034949](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L181), [TC-034950](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L182), [TC-034951](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L183), [TC-034969](#tc-034969), [TC-034970](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L197), [TC-034971](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L198), [TC-034972](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L199), [TC-034976](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L203), [TC-034977](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L204), [TC-034978](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L205), [TC-034979](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L206), [TC-034980](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L207), [TC-034981](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L208), [TC-034982](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L209), [TC-034983](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L210), [TC-035060](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L274), [TC-035061](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L275), [TC-035062](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L276), [TC-035063](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L277), [TC-035064](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L278), [TC-035068](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L281), [TC-035069](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L282), [TC-035070](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L283), [TC-035071](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L284), [TC-035072](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L285), [TC-035076](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L288), [TC-035077](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L289), [TC-035078](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L290), [TC-035079](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L291), [TC-035080](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L292), [TC-035135](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L337), [TC-035137](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L339)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-034903](#tc-034903) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L142)) | `pending_sme` | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-034903.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034903.step1.purchase.json), [TD-TC-034903.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034903.step2.reversal.json) |
| [TC-034936](#tc-034936) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L169)) | `pending_sme` | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-034936.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034936.step1.purchase.json), [TD-TC-034936.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034936.step2.reversal.json) |
| [TC-034969](#tc-034969) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L196)) | `pending_sme` | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-034969.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034969.step1.purchase.json), [TD-TC-034969.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034969.step2.reversal.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-034903 | 2 | [TD-TC-034903.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034903.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `0132` | Card Discretionary Block Data is not valid |
| TC-034936 | 2 | [TD-TC-034936.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034936.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `0528` | Card Discretionary Block Data is not valid |
| TC-034969 | 2 | [TD-TC-034969.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034969.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `0532` | Card Discretionary Block Data is not valid |

### Expected behavior

- `CardDiscretionaryBlockData` = `3201` - the expiry as YYMM (the original's MMYY `0132` with month and year swapped), as every follow-on transaction sends it.

### Why this is a defect

- Note: test_data_meta/TD-TC-034903.step2.reversal.meta.json declares CardDiscretionaryBlockData as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '0132' (January 2032). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '3201'; the file repeats '0132', which read as YYMM is month '32' - not a valid month.
- Note: test_data_meta/TD-TC-034936.step2.reversal.meta.json declares CardDiscretionaryBlockData as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '0528' (May 2028). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '2805'; the file repeats '0528', which read as YYMM is month '28' - not a valid month.

**BA explanation:** "A reversal, time-out reversal, cancellation or void is built from the card data stored with the original transaction, and ATL105 sends that card data as Account Number = YYMM. These follow-on steps copy the keyed MMYY expiry of the original (for example 0131 = January 2031), which read as YYMM is month 31. The follow-on can be rejected or not matched for a reason the test does not intend."

### Acceptance criteria

- Every follow-on step of a keyed original (Table 005 entry mode 01) sends the expiry as YYMM: month and year of the original's MMYY swapped (0131 -> 3101).
- The Segment 100 length does not change (4 characters either way).
- A regression check compares the follow-on expiry with the original's MMYY.

**Specification reference (ATL105, word for word):**

- Section 10.1.8.2 Track Support Requirements, PDF p.94 (printed 10-15): "The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date (Storage format – YYMM)." ([ATL105 text line 4564](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L4564))
- Section 10.1.1.2 Track Support, PDF p.81 (printed 10-2): "All follow-up transactions should use truncated Track 2 or truncated Track 2 facsimile." ([ATL105 text line 4062](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L4062))

**Test data excerpt - [TC-034903](#tc-034903), step 2, `TD-TC-034903.step2.reversal.json` (selected fields, actual then expected):**

```jsonc
// actual - line 15
"CardDiscretionaryBlockData": "0132",
// expected
"CardDiscretionaryBlockData": "3201",  // INFO: the wire message sends AccountNumber '=' this value: 5560894163170977=0132; D-16: expiry as YYMM - the original's MMYY 0132 with month and year swapped (follow-on transaction, Section 10.1.8.2); I-12: Client to supply the value; recalculate the segment length when it is filled in.
```

<a id="d2"></a>

## Defect 2: Other negative tests that break a second rule besides the one under test

**Priority:** High · **Kind:** Test data defect · **Test cases:** 7 shown (88 in the run) · **Defect id:** D-09 (also in 27-11 (3 test cases))

<details><summary>All 88 test cases of the run with this defect (click to expand)</summary>

[TC-034758](#tc-034758), [TC-034759](#tc-034759), [TC-034760](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L15), [TC-034761](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L16), [TC-034768](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L23), [TC-034769](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L24), [TC-034795](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L49), [TC-034796](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L50), [TC-034797](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L51), [TC-034798](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L52), [TC-034806](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L60), [TC-034807](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L61), [TC-034831](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L82), [TC-034832](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L83), [TC-034833](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L84), [TC-034834](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L85), [TC-034841](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L91), [TC-034842](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L92), [TC-034856](#tc-034856), [TC-034870](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L115), [TC-034871](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L116), [TC-034872](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L117), [TC-034873](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L118), [TC-034880](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L124), [TC-034881](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L125), [TC-034903](#tc-034903), [TC-034904](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L143), [TC-034905](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L144), [TC-034906](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L145), [TC-034913](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L151), [TC-034914](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L152), [TC-034936](#tc-034936), [TC-034937](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L170), [TC-034938](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L171), [TC-034939](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L172), [TC-034946](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L178), [TC-034947](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L179), [TC-034969](#tc-034969), [TC-034970](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L197), [TC-034971](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L198), [TC-034972](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L199), [TC-034978](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L205), [TC-034979](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L206), [TC-035002](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L224), [TC-035003](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L225), [TC-035004](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L226), [TC-035005](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L227), [TC-035012](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L233), [TC-035013](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L234), [TC-035025](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L243), [TC-035026](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L244), [TC-035028](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L246), [TC-035034](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L251), [TC-035035](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L252), [TC-035037](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L254), [TC-035044](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L260), [TC-035045](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L261), [TC-035047](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L263), [TC-035052](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L267), [TC-035053](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L268), [TC-035055](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L270), [TC-035060](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L274), [TC-035061](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L275), [TC-035063](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L277), [TC-035068](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L281), [TC-035069](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L282), [TC-035071](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L284), [TC-035076](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L288), [TC-035077](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L289), [TC-035079](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L291), [TC-035084](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L295), [TC-035085](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L296), [TC-035087](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L298), [TC-035125](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L327), [TC-035128](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L330), [TC-035131](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L333), [TC-035133](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L335), [TC-035135](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L337), [TC-035137](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L339), [TC-035139](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L341), [TC-035154](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L356), [TC-035155](#tc-035155), [TC-035156](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L358), [TC-035157](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L359), [TC-035158](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L360), [TC-035159](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L361), [TC-035160](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L362), [TC-035165](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L365)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-034903](#tc-034903) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L142)) | `pending_sme` | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-034903.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034903.step1.purchase.json), [TD-TC-034903.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034903.step2.reversal.json) |
| [TC-034936](#tc-034936) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L169)) | `pending_sme` | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-034936.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034936.step1.purchase.json), [TD-TC-034936.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034936.step2.reversal.json) |
| [TC-034758](#tc-034758) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L13)) | `pending_sme` | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-034758.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034758.step1.purchase.json), [TD-TC-034758.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034758.step2.reversal.json) |
| [TC-034969](#tc-034969) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L196)) | `pending_sme` | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-034969.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034969.step1.purchase.json), [TD-TC-034969.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034969.step2.reversal.json) |
| [TC-034856](#tc-034856) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L103)) | `pending_sme` | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm) | Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 Walmart MDEX EBT card (transaction not supported) -> declined | [TD-TC-034856.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034856.json) |
| [TC-035155](#tc-035155) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L357)) | `pending_sme` | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture EBT Data Segment omitted where requires it → declined | EBT Data Segment (segment 103) omitted where p.407 requires it | [TD-TC-035155.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035155.json) |
| [TC-034759](#tc-034759) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L14)) | `pending_sme` | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Terminal Identifier not matching the original -> declined | [TD-TC-034759.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034759.step1.purchase.json), [TD-TC-034759.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034759.step2.reversal.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-034903 | 1 | [TD-TC-034903.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034903.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | `0073` | Prompt Code is not valid |
| TC-034903 | 2 | [TD-TC-034903.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034903.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | `8073` | Prompt Code is not valid |
| TC-034936 | 1 | [TD-TC-034936.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034936.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | `0073` | Prompt Code is not valid |
| TC-034936 | 2 | [TD-TC-034936.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034936.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | `8073` | Prompt Code is not valid |
| TC-034758 | 1 | [TD-TC-034758.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034758.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | `0073` | Prompt Code is not valid |
| TC-034758 | 2 | [TD-TC-034758.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034758.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | `8073` | Prompt Code is not valid |
| TC-034969 | 1 | [TD-TC-034969.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034969.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | `0073` | Prompt Code is not valid |
| TC-034969 | 1 | [TD-TC-034969.step1.purchase.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034969.step1.purchase.json#L27) → `Variable Information Data Segment` | `tables sent: 005, 031, 030, 032, 049` | The Credential on File indicators are missing |
| TC-034969 | 2 | [TD-TC-034969.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034969.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | `8073` | Prompt Code is not valid |
| TC-034969 | 2 | [TD-TC-034969.step2.reversal.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034969.step2.reversal.json#L27) → `Variable Information Data Segment` | `tables sent: 005, 031, 030, 032, 049` | The Credential on File indicators are missing |
| TC-034856 | 1 | [TD-TC-034856.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034856.json#L10) → `Standard Message Data Segment → PromptCode` | `C073` | Prompt Code is not valid |
| TC-035155 | 1 | [TD-TC-035155.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035155.json#L10) → `Standard Message Data Segment → PromptCode` | `0073` | Prompt Code is not valid |
| TC-034759 | 1 | [TD-TC-034759.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034759.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | `0073` | Prompt Code is not valid |
| TC-034759 | 2 | [TD-TC-034759.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034759.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | `8073` | Prompt Code is not valid |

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

**Test data excerpt - [TC-034903](#tc-034903), step 1, `TD-TC-034903.step1.purchase.json` (selected fields, actual then expected):**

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

[TC-035029](#tc-035029), [TC-035038](#tc-035038), [TC-035048](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L264), [TC-035056](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L271), [TC-035064](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L278), [TC-035072](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L285), [TC-035080](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L292), [TC-035088](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L299)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-035029](#tc-035029) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L247)) | `pending_sme` | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return -> Void of a Merchandise Return -> Totals Request | [TD-TC-035029.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035029.step1.return.json), [TD-TC-035029.step2.void-return.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035029.step2.void-return.json), [TD-TC-035029.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035029.step3.totals.json) |
| [TC-035038](#tc-035038) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L255)) | `pending_sme` | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return -> Void of a Merchandise Return -> Totals Request | [TD-TC-035038.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035038.step1.return.json), [TD-TC-035038.step2.void-return.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035038.step2.void-return.json), [TD-TC-035038.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035038.step3.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-035029 | 3 | [TD-TC-035029.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035029.step3.totals.json#L5) → `Totals Data Segment` | `count 00001, amount 00000000, grand total 00000000` | The totals do not match the transactions of the flow |
| TC-035038 | 3 | [TD-TC-035038.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035038.step3.totals.json#L5) → `Totals Data Segment` | `count 00001, amount 00000000, grand total 00000000` | The totals do not match the transactions of the flow |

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

**Test data excerpt - [TC-035029](#tc-035029), step 3, `TD-TC-035029.step3.totals.json` (selected fields, actual then expected):**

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

[TC-034856](#tc-034856), [TC-035155](#tc-035155)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-034856](#tc-034856) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L103)) | `pending_sme` | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm) | Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 Walmart MDEX EBT card (transaction not supported) -> declined | [TD-TC-034856.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034856.json) |
| [TC-035155](#tc-035155) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L357)) | `pending_sme` | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture EBT Data Segment omitted where requires it → declined | EBT Data Segment (segment 103) omitted where p.407 requires it | [TD-TC-035155.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035155.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-034856 | - | test case record [test_cases.jsonl line 103](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L103) → `test_objective` | `test_objective` = `Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 Walmart MDEX EBT card (transaction not supported) -> declined`; expected Response Code `1` | The rule this negative test claims to break is not in ATL105 |
| TC-035155 | - | test case record [test_cases.jsonl line 357](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L357) → `test_objective` | `test_objective` = `EBT Data Segment (segment 103) omitted where p.407 requires it`; expected Response Code `1`; `spec_basis[0]` = p.407: "001-61 Fleet Data Segment (No. 101) 001-381 Product Code Data Segment (No. 102) 001-3334 EBT Data Segment (No. 103)" | The rule this negative test claims to break is not in ATL105 |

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

**Test data excerpt - [TC-034856](#tc-034856), step 1, `TD-TC-034856.json` (selected fields, actual then expected):**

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

[TC-034746](#tc-034746), [TC-034747](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L2), [TC-034748](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L3), [TC-034749](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L4), [TC-034750](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L5), [TC-034751](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L6), [TC-034752](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L7), [TC-034753](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L8), [TC-034754](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L9), [TC-034755](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L10), [TC-034756](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L11), [TC-034757](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L12), [TC-034758](#tc-034758), [TC-034759](#tc-034759), [TC-034760](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L15), [TC-034761](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L16), [TC-034762](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L17), [TC-034763](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L18), [TC-034764](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L19), [TC-034765](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L20), [TC-034766](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L21), [TC-034767](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L22), [TC-034768](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L23), [TC-034769](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L24), [TC-034770](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L25), [TC-034771](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L26), [TC-034772](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L27), [TC-034773](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L28), [TC-034774](#tc-034774), [TC-034775](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L30), [TC-034776](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L31), [TC-034777](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L32), [TC-034778](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L33), [TC-034779](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L34), [TC-034780](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L35), [TC-034782](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L36), [TC-034783](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L37), [TC-034784](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L38), [TC-034785](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L39), [TC-034786](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L40), [TC-034787](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L41), [TC-034788](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L42), [TC-034789](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L43), [TC-034790](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L44), [TC-034791](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L45), [TC-034792](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L46), [TC-034793](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L47), [TC-034794](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L48), [TC-034795](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L49), [TC-034796](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L50), [TC-034797](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L51), [TC-034798](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L52), [TC-034799](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L53), [TC-034800](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L54), [TC-034801](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L55), [TC-034802](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L56), [TC-034803](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L57), [TC-034804](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L58), [TC-034805](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L59), [TC-034806](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L60), [TC-034807](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L61), [TC-034808](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L62), [TC-034809](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L63), [TC-034810](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L64), [TC-034811](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L65), [TC-034812](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L66), [TC-034813](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L67), [TC-034814](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L68), [TC-034815](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L69), [TC-034816](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L70), [TC-034818](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L71), [TC-034819](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L72), [TC-034820](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L73), [TC-034822](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L74), [TC-034823](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L75), [TC-034824](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L76), [TC-034825](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L77), [TC-034827](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L78), [TC-034828](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L79), [TC-034829](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L80), [TC-034830](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L81), [TC-034831](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L82), [TC-034832](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L83), [TC-034833](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L84), [TC-034834](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L85), [TC-034835](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L86), [TC-034837](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L87), [TC-034838](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L88), [TC-034839](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L89), [TC-034840](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L90), [TC-034841](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L91), [TC-034842](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L92), [TC-034843](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L93), [TC-034844](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L94), [TC-034845](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L95), [TC-034846](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L96), [TC-034847](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L97), [TC-034849](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L98), [TC-034850](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L99), [TC-034853](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L100), [TC-034854](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L101), [TC-034855](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L102), [TC-034856](#tc-034856), [TC-034857](#tc-034857), [TC-034858](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L105), [TC-034859](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L106), [TC-034861](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L107), [TC-034862](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L108), [TC-034863](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L109), [TC-034864](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L110), [TC-034866](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L111), [TC-034867](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L112), [TC-034868](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L113), [TC-034869](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L114), [TC-034870](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L115), [TC-034871](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L116), [TC-034872](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L117), [TC-034873](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L118), [TC-034874](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L119), [TC-034876](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L120), [TC-034877](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L121), [TC-034878](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L122), [TC-034879](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L123), [TC-034880](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L124), [TC-034881](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L125), [TC-034882](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L126), [TC-034883](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L127), [TC-034884](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L128), [TC-034885](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L129), [TC-034886](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L130), [TC-034888](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L131), [TC-034889](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L132), [TC-034892](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L133), [TC-034894](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L134), [TC-034895](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L135), [TC-034896](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L136), [TC-034897](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L137), [TC-034899](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L138), [TC-034900](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L139), [TC-034901](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L140), [TC-034902](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L141), [TC-034903](#tc-034903), [TC-034904](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L143), [TC-034905](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L144), [TC-034906](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L145), [TC-034907](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L146), [TC-034909](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L147), [TC-034910](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L148), [TC-034911](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L149), [TC-034912](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L150), [TC-034913](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L151), [TC-034914](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L152), [TC-034915](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L153), [TC-034916](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L154), [TC-034917](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L155), [TC-034918](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L156), [TC-034919](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L157), [TC-034921](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L158), [TC-034922](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L159), [TC-034925](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L160), [TC-034927](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L161), [TC-034928](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L162), [TC-034929](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L163), [TC-034930](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L164), [TC-034932](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L165), [TC-034933](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L166), [TC-034934](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L167), [TC-034935](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L168), [TC-034936](#tc-034936), [TC-034937](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L170), [TC-034938](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L171), [TC-034939](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L172), [TC-034940](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L173), [TC-034942](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L174), [TC-034943](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L175), [TC-034944](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L176), [TC-034945](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L177), [TC-034946](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L178), [TC-034947](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L179), [TC-034948](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L180), [TC-034949](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L181), [TC-034950](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L182), [TC-034951](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L183), [TC-034952](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L184), [TC-034954](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L185), [TC-034955](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L186), [TC-034958](#tc-034958), [TC-034960](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L188), [TC-034961](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L189), [TC-034962](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L190), [TC-034963](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L191), [TC-034965](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L192), [TC-034966](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L193), [TC-034967](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L194), [TC-034968](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L195), [TC-034969](#tc-034969), [TC-034970](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L197), [TC-034971](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L198), [TC-034972](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L199), [TC-034973](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L200), [TC-034974](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L201), [TC-034975](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L202), [TC-034976](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L203), [TC-034977](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L204), [TC-034978](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L205), [TC-034979](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L206), [TC-034980](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L207), [TC-034981](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L208), [TC-034982](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L209), [TC-034983](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L210), [TC-034984](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L211), [TC-034985](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L212), [TC-034986](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L213), [TC-034990](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L214), [TC-034991](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L215), [TC-034993](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L216), [TC-034994](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L217), [TC-034995](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L218), [TC-034996](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L219), [TC-034998](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L220), [TC-034999](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L221), [TC-035000](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L222), [TC-035001](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L223), [TC-035002](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L224), [TC-035003](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L225), [TC-035004](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L226), [TC-035005](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L227), [TC-035006](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L228), [TC-035008](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L229), [TC-035009](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L230), [TC-035010](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L231), [TC-035011](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L232), [TC-035012](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L233), [TC-035013](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L234), [TC-035014](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L235), [TC-035015](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L236), [TC-035016](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L237), [TC-035017](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L238), [TC-035018](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L239), [TC-035020](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L240), [TC-035021](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L241), [TC-035024](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L242), [TC-035025](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L243), [TC-035026](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L244), [TC-035027](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L245), [TC-035028](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L246), [TC-035029](#tc-035029), [TC-035030](#tc-035030), [TC-035031](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L249), [TC-035033](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L250) and 114 more - every one is in [Defects_in_the_run.csv](Defects_in_the_run.csv)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-034903](#tc-034903) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L142)) | `pending_sme` | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-034903.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034903.step1.purchase.json), [TD-TC-034903.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034903.step2.reversal.json) |
| [TC-034936](#tc-034936) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L169)) | `pending_sme` | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-034936.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034936.step1.purchase.json), [TD-TC-034936.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034936.step2.reversal.json) |
| [TC-034758](#tc-034758) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L13)) | `pending_sme` | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-034758.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034758.step1.purchase.json), [TD-TC-034758.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034758.step2.reversal.json) |
| [TC-034969](#tc-034969) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L196)) | `pending_sme` | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-034969.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034969.step1.purchase.json), [TD-TC-034969.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034969.step2.reversal.json) |
| [TC-035029](#tc-035029) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L247)) | `pending_sme` | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return -> Void of a Merchandise Return -> Totals Request | [TD-TC-035029.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035029.step1.return.json), [TD-TC-035029.step2.void-return.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035029.step2.void-return.json), [TD-TC-035029.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035029.step3.totals.json) |
| [TC-035038](#tc-035038) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L255)) | `pending_sme` | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return -> Void of a Merchandise Return -> Totals Request | [TD-TC-035038.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035038.step1.return.json), [TD-TC-035038.step2.void-return.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035038.step2.void-return.json), [TD-TC-035038.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035038.step3.totals.json) |
| [TC-034856](#tc-034856) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L103)) | `pending_sme` | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm) | Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 Walmart MDEX EBT card (transaction not supported) -> declined | [TD-TC-034856.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034856.json) |
| [TC-035155](#tc-035155) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L357)) | `pending_sme` | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture EBT Data Segment omitted where requires it → declined | EBT Data Segment (segment 103) omitted where p.407 requires it | [TD-TC-035155.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035155.json) |
| [TC-034746](#tc-034746) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L1)) | `pending_sme` | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved | Happy path: Purchase/Capture approved | [TD-TC-034746.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034746.json) |
| [TC-034774](#tc-034774) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L29)) | `pending_sme` | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture approved -> Totals Request | [TD-TC-034774.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034774.step1.purchase.json), [TD-TC-034774.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034774.step2.totals.json) |
| [TC-034857](#tc-034857) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L104)) | `pending_sme` | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → approved | Happy path: Cancellation as described on p.85 (support to confirm) | [TD-TC-034857.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034857.json) |
| [TC-034958](#tc-034958) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L187)) | `pending_sme` | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Credential on File Purchase/Capture → approved | Happy path: Purchase/Capture approved | [TD-TC-034958.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034958.json) |
| + 2 more: [TC-034759](#tc-034759), [TC-035030](#tc-035030) | | | | |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-034903 | - | [TD-TC-034903.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034903.step1.purchase.json#L9), [TD-TC-034903.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034903.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-034936 | - | [TD-TC-034936.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034936.step1.purchase.json#L9), [TD-TC-034936.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034936.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-034758 | - | [TD-TC-034758.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034758.step1.purchase.json#L9), [TD-TC-034758.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034758.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-034969 | - | [TD-TC-034969.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034969.step1.purchase.json#L9), [TD-TC-034969.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034969.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-035029 | - | [TD-TC-035029.step1.return.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035029.step1.return.json#L9), [TD-TC-035029.step2.void-return.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035029.step2.void-return.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-035038 | - | [TD-TC-035038.step1.return.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035038.step1.return.json#L9), [TD-TC-035038.step2.void-return.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035038.step2.void-return.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-034856 | - | [TD-TC-034856.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034856.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-035155 | - | [TD-TC-035155.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035155.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-034746 | - | [TD-TC-034746.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034746.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-034774 | - | [TD-TC-034774.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034774.step1.purchase.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-034857 | - | [TD-TC-034857.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034857.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-034958 | - | [TD-TC-034958.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034958.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-034759 | - | [TD-TC-034759.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034759.step1.purchase.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-035030 | - | [TD-TC-035030.step1.return.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035030.step1.return.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |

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

**Test data excerpt - [TC-034903](#tc-034903), step 1, `TD-TC-034903.step1.purchase.json` (selected fields, actual then expected):**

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

[TC-034746](#tc-034746), [TC-034747](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L2), [TC-034748](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L3), [TC-034749](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L4), [TC-034750](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L5), [TC-034751](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L6), [TC-034752](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L7), [TC-034753](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L8), [TC-034754](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L9), [TC-034755](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L10), [TC-034756](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L11), [TC-034757](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L12), [TC-034762](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L17), [TC-034763](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L18), [TC-034764](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L19), [TC-034765](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L20), [TC-034766](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L21), [TC-034767](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L22), [TC-034770](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L25), [TC-034771](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L26), [TC-034772](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L27), [TC-034773](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L28), [TC-034774](#tc-034774), [TC-034775](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L30), [TC-034776](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L31), [TC-034777](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L32), [TC-034778](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L33), [TC-034779](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L34), [TC-034780](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L35), [TC-034782](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L36), [TC-034783](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L37), [TC-034784](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L38), [TC-034785](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L39), [TC-034786](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L40), [TC-034787](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L41), [TC-034788](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L42), [TC-034789](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L43), [TC-034790](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L44), [TC-034791](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L45), [TC-034792](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L46), [TC-034793](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L47), [TC-034794](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L48), [TC-034799](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L53), [TC-034800](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L54), [TC-034801](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L55), [TC-034802](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L56), [TC-034803](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L57), [TC-034804](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L58), [TC-034805](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L59), [TC-034808](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L62), [TC-034809](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L63), [TC-034810](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L64), [TC-034811](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L65), [TC-034812](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L66), [TC-034813](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L67), [TC-034814](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L68), [TC-034815](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L69), [TC-034816](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L70), [TC-034818](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L71), [TC-034819](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L72), [TC-034820](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L73), [TC-034822](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L74), [TC-034823](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L75), [TC-034824](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L76), [TC-034825](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L77), [TC-034827](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L78), [TC-034828](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L79), [TC-034829](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L80), [TC-034830](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L81), [TC-034835](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L86), [TC-034837](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L87), [TC-034838](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L88), [TC-034839](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L89), [TC-034840](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L90), [TC-034843](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L93), [TC-034844](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L94), [TC-034845](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L95), [TC-034846](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L96), [TC-034847](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L97), [TC-034849](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L98), [TC-034850](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L99), [TC-034853](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L100), [TC-034854](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L101), [TC-034855](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L102), [TC-034857](#tc-034857), [TC-034858](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L105), [TC-034859](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L106), [TC-034861](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L107), [TC-034862](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L108), [TC-034863](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L109), [TC-034864](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L110), [TC-034866](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L111), [TC-034867](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L112), [TC-034868](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L113), [TC-034869](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L114), [TC-034874](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L119), [TC-034876](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L120), [TC-034877](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L121), [TC-034878](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L122), [TC-034879](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L123), [TC-034882](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L126), [TC-034883](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L127), [TC-034884](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L128), [TC-034885](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L129), [TC-034886](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L130), [TC-034888](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L131), [TC-034889](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L132), [TC-034892](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L133), [TC-034894](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L134), [TC-034895](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L135), [TC-034896](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L136), [TC-034897](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L137), [TC-034899](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L138), [TC-034900](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L139), [TC-034901](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L140), [TC-034902](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L141), [TC-034907](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L146), [TC-034909](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L147), [TC-034910](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L148), [TC-034911](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L149), [TC-034912](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L150), [TC-034915](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L153), [TC-034916](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L154), [TC-034917](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L155), [TC-034918](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L156), [TC-034919](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L157), [TC-034921](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L158), [TC-034922](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L159), [TC-034925](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L160), [TC-034927](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L161), [TC-034928](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L162), [TC-034929](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L163), [TC-034930](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L164), [TC-034932](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L165), [TC-034933](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L166), [TC-034934](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L167), [TC-034935](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L168), [TC-034940](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L173), [TC-034942](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L174), [TC-034943](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L175), [TC-034944](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L176), [TC-034945](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L177), [TC-034948](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L180), [TC-034949](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L181), [TC-034950](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L182), [TC-034951](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L183), [TC-034952](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L184), [TC-034954](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L185), [TC-034955](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L186), [TC-034958](#tc-034958), [TC-034960](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L188), [TC-034961](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L189), [TC-034962](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L190), [TC-034963](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L191), [TC-034965](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L192), [TC-034966](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L193), [TC-034967](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L194), [TC-034968](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L195), [TC-034973](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L200), [TC-034974](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L201), [TC-034975](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L202), [TC-034976](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L203), [TC-034977](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L204), [TC-034980](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L207), [TC-034981](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L208), [TC-034982](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L209), [TC-034983](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L210), [TC-034984](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L211), [TC-034985](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L212), [TC-034986](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L213), [TC-034990](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L214), [TC-034991](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L215), [TC-034993](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L216), [TC-034994](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L217), [TC-034995](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L218), [TC-034996](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L219), [TC-034998](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L220), [TC-034999](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L221), [TC-035000](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L222), [TC-035001](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L223), [TC-035006](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L228), [TC-035008](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L229), [TC-035009](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L230), [TC-035010](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L231), [TC-035011](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L232), [TC-035014](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L235), [TC-035015](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L236), [TC-035016](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L237), [TC-035017](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L238), [TC-035018](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L239), [TC-035020](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L240), [TC-035021](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L241), [TC-035024](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L242), [TC-035027](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L245), [TC-035029](#tc-035029), [TC-035030](#tc-035030), [TC-035031](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L249), [TC-035033](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L250), [TC-035036](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L253), [TC-035038](#tc-035038), [TC-035039](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L256), [TC-035040](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L257), [TC-035042](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L258), [TC-035043](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L259), [TC-035046](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L262), [TC-035048](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L264), [TC-035049](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L265), [TC-035051](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L266), [TC-035054](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L269), [TC-035056](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L271), [TC-035057](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L272), [TC-035059](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L273), [TC-035062](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L276), [TC-035064](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L278), [TC-035065](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L279), [TC-035067](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L280), [TC-035070](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L283), [TC-035072](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L285), [TC-035073](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L286), [TC-035075](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L287), [TC-035078](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L290), [TC-035080](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L292), [TC-035081](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L293), [TC-035083](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L294), [TC-035086](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L297), [TC-035088](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L299), [TC-035089](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L300), [TC-035091](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L301), [TC-035092](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L302), [TC-035093](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L303), [TC-035095](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L304), [TC-035096](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L305), [TC-035097](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L306), [TC-035099](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L307), [TC-035100](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L308), [TC-035102](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L309), [TC-035103](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L310), [TC-035105](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L311), [TC-035106](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L312), [TC-035108](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L313), [TC-035109](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L314), [TC-035111](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L315), [TC-035112](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L316), [TC-035114](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L317), [TC-035115](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L318), [TC-035117](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L319), [TC-035118](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L320), [TC-035119](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L321), [TC-035120](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L322), [TC-035121](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L323) and 25 more - every one is in [Defects_in_the_run.csv](Defects_in_the_run.csv)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-035029](#tc-035029) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L247)) | `pending_sme` | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return -> Void of a Merchandise Return -> Totals Request | [TD-TC-035029.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035029.step1.return.json), [TD-TC-035029.step2.void-return.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035029.step2.void-return.json), [TD-TC-035029.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035029.step3.totals.json) |
| [TC-035038](#tc-035038) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L255)) | `pending_sme` | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return -> Void of a Merchandise Return -> Totals Request | [TD-TC-035038.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035038.step1.return.json), [TD-TC-035038.step2.void-return.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035038.step2.void-return.json), [TD-TC-035038.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035038.step3.totals.json) |
| [TC-034746](#tc-034746) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L1)) | `pending_sme` | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved | Happy path: Purchase/Capture approved | [TD-TC-034746.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034746.json) |
| [TC-034774](#tc-034774) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L29)) | `pending_sme` | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture approved -> Totals Request | [TD-TC-034774.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034774.step1.purchase.json), [TD-TC-034774.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034774.step2.totals.json) |
| [TC-034857](#tc-034857) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L104)) | `pending_sme` | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → approved | Happy path: Cancellation as described on p.85 (support to confirm) | [TD-TC-034857.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034857.json) |
| [TC-034958](#tc-034958) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L187)) | `pending_sme` | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Credential on File Purchase/Capture → approved | Happy path: Purchase/Capture approved | [TD-TC-034958.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034958.json) |
| [TC-035030](#tc-035030) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L248)) | `pending_sme` | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return approved -> Totals Request | [TD-TC-035030.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035030.step1.return.json), [TD-TC-035030.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035030.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-035029 | 1 | [TD-TC-035029.step1.return.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035029.step1.return.json#L10) → `Standard Message Data Segment → PromptCode` | `7073` | Prompt Code is not valid |
| TC-035029 | 2 | [TD-TC-035029.step2.void-return.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035029.step2.void-return.json#L10) → `Standard Message Data Segment → PromptCode` | `U073` | Prompt Code is not valid |
| TC-035029 | 3 | [TD-TC-035029.step3.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035029.step3.totals.json#L20) → `Totals Data Segment → CardLabel` | `EF  ` | Card Label (Totals) is not valid |
| TC-035038 | 1 | [TD-TC-035038.step1.return.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035038.step1.return.json#L10) → `Standard Message Data Segment → PromptCode` | `7073` | Prompt Code is not valid |
| TC-035038 | 2 | [TD-TC-035038.step2.void-return.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035038.step2.void-return.json#L10) → `Standard Message Data Segment → PromptCode` | `U073` | Prompt Code is not valid |
| TC-035038 | 3 | [TD-TC-035038.step3.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035038.step3.totals.json#L20) → `Totals Data Segment → CardLabel` | `EF  ` | Card Label (Totals) is not valid |
| TC-034746 | 1 | [TD-TC-034746.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034746.json#L10) → `Standard Message Data Segment → PromptCode` | `0073` | Prompt Code is not valid |
| TC-034774 | 1 | [TD-TC-034774.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034774.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | `0073` | Prompt Code is not valid |
| TC-034774 | 2 | [TD-TC-034774.step2.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034774.step2.totals.json#L20) → `Totals Data Segment → CardLabel` | `EF  ` | Card Label (Totals) is not valid |
| TC-034857 | 1 | [TD-TC-034857.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034857.json#L10) → `Standard Message Data Segment → PromptCode` | `S073` | Prompt Code is not valid |
| TC-034857 | 1 | [TD-TC-034857.json line 23](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034857.json#L23) → `Standard Message Data Segment → ApprovalNumber` | `(empty)` | Approval Number is empty |
| TC-034958 | 1 | [TD-TC-034958.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034958.json#L10) → `Standard Message Data Segment → PromptCode` | `0073` | Prompt Code is not valid |
| TC-034958 | 1 | [TD-TC-034958.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034958.json#L27) → `Variable Information Data Segment` | `tables sent: 005, 031, 030, 032, 049` | The Credential on File indicators are missing |
| TC-035030 | 1 | [TD-TC-035030.step1.return.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035030.step1.return.json#L10) → `Standard Message Data Segment → PromptCode` | `7073` | Prompt Code is not valid |
| TC-035030 | 2 | [TD-TC-035030.step2.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035030.step2.totals.json#L20) → `Totals Data Segment → CardLabel` | `EF  ` | Card Label (Totals) is not valid |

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

**Test data excerpt - [TC-035029](#tc-035029), step 1, `TD-TC-035029.step1.return.json` (selected fields, actual then expected):**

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

[TC-034759](#tc-034759), [TC-034761](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L16), [TC-034796](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L50), [TC-034798](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L52), [TC-034832](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L83), [TC-034834](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L85), [TC-034871](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L116), [TC-034873](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L118), [TC-034904](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L143), [TC-034906](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L145), [TC-034937](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L170), [TC-034939](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L172), [TC-034970](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L197), [TC-034972](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L199), [TC-035003](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L225), [TC-035005](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L227), [TC-035026](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L244), [TC-035035](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L252), [TC-035045](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L261), [TC-035053](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L268), [TC-035061](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L275), [TC-035069](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L282), [TC-035077](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L289), [TC-035085](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L296), [TC-035157](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L359), [TC-035164](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L364)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-034759](#tc-034759) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L14)) | `pending_sme` | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Terminal Identifier not matching the original -> declined | [TD-TC-034759.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034759.step1.purchase.json), [TD-TC-034759.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034759.step2.reversal.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-034759 | 2 | [TD-TC-034759.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034759.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821002` | The 'different terminal' is a generated value not set up at BUYPASS |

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

**Test data excerpt - [TC-034759](#tc-034759), step 2, `TD-TC-034759.step2.reversal.json` (selected fields, actual then expected):**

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

[TC-034746](#tc-034746), [TC-034747](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L2), [TC-034748](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L3), [TC-034749](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L4), [TC-034750](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L5), [TC-034751](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L6), [TC-034752](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L7), [TC-034753](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L8), [TC-034754](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L9), [TC-034755](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L10), [TC-034756](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L11), [TC-034757](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L12), [TC-034758](#tc-034758), [TC-034759](#tc-034759), [TC-034760](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L15), [TC-034761](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L16), [TC-034762](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L17), [TC-034763](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L18), [TC-034764](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L19), [TC-034765](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L20), [TC-034766](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L21), [TC-034767](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L22), [TC-034768](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L23), [TC-034769](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L24), [TC-034770](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L25), [TC-034771](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L26), [TC-034772](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L27), [TC-034773](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L28), [TC-034774](#tc-034774), [TC-034775](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L30), [TC-034776](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L31), [TC-034777](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L32), [TC-034778](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L33), [TC-034779](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L34), [TC-034780](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L35), [TC-034782](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L36), [TC-034783](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L37), [TC-034784](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L38), [TC-034785](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L39), [TC-034786](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L40), [TC-034787](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L41), [TC-034788](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L42), [TC-034789](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L43), [TC-034790](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L44), [TC-034791](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L45), [TC-034792](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L46), [TC-034793](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L47), [TC-034794](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L48), [TC-034795](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L49), [TC-034796](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L50), [TC-034797](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L51), [TC-034798](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L52), [TC-034799](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L53), [TC-034800](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L54), [TC-034801](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L55), [TC-034802](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L56), [TC-034803](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L57), [TC-034804](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L58), [TC-034805](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L59), [TC-034806](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L60), [TC-034807](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L61), [TC-034808](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L62), [TC-034809](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L63), [TC-034810](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L64), [TC-034811](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L65), [TC-034812](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L66), [TC-034813](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L67), [TC-034814](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L68), [TC-034815](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L69), [TC-034816](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L70), [TC-034818](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L71), [TC-035024](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L242), [TC-035025](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L243), [TC-035026](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L244), [TC-035027](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L245), [TC-035028](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L246), [TC-035029](#tc-035029), [TC-035030](#tc-035030), [TC-035031](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L249), [TC-035033](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L250), [TC-035034](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L251), [TC-035035](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L252), [TC-035036](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L253), [TC-035037](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L254), [TC-035038](#tc-035038), [TC-035039](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L256), [TC-035040](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L257), [TC-035091](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L301), [TC-035092](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L302), [TC-035093](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L303), [TC-035095](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L304), [TC-035096](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L305), [TC-035097](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L306), [TC-035117](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L319), [TC-035118](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L320), [TC-035124](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L326), [TC-035125](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L327), [TC-035126](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L328), [TC-035127](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L329), [TC-035128](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L330), [TC-035129](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L331), [TC-035140](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L342), [TC-035141](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L343), [TC-035147](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L349), [TC-035148](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L350), [TC-035154](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L356), [TC-035155](#tc-035155), [TC-035156](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L358), [TC-035157](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L359), [TC-035158](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L360), [TC-035159](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L361), [TC-035160](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L362), [TC-035163](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L363)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-034758](#tc-034758) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L13)) | `pending_sme` | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-034758.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034758.step1.purchase.json), [TD-TC-034758.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034758.step2.reversal.json) |
| [TC-035029](#tc-035029) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L247)) | `pending_sme` | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return -> Void of a Merchandise Return -> Totals Request | [TD-TC-035029.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035029.step1.return.json), [TD-TC-035029.step2.void-return.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035029.step2.void-return.json), [TD-TC-035029.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035029.step3.totals.json) |
| [TC-035038](#tc-035038) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L255)) | `pending_sme` | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return -> Void of a Merchandise Return -> Totals Request | [TD-TC-035038.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035038.step1.return.json), [TD-TC-035038.step2.void-return.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035038.step2.void-return.json), [TD-TC-035038.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035038.step3.totals.json) |
| [TC-035155](#tc-035155) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L357)) | `pending_sme` | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture EBT Data Segment omitted where requires it → declined | EBT Data Segment (segment 103) omitted where p.407 requires it | [TD-TC-035155.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035155.json) |
| [TC-034746](#tc-034746) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L1)) | `pending_sme` | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved | Happy path: Purchase/Capture approved | [TD-TC-034746.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034746.json) |
| [TC-034774](#tc-034774) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L29)) | `pending_sme` | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture approved -> Totals Request | [TD-TC-034774.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034774.step1.purchase.json), [TD-TC-034774.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034774.step2.totals.json) |
| [TC-034759](#tc-034759) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L14)) | `pending_sme` | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Terminal Identifier not matching the original -> declined | [TD-TC-034759.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034759.step1.purchase.json), [TD-TC-034759.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034759.step2.reversal.json) |
| [TC-035030](#tc-035030) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L248)) | `pending_sme` | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return approved -> Totals Request | [TD-TC-035030.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035030.step1.return.json), [TD-TC-035030.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035030.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-034758 | - | [TD-TC-034758.step1.purchase.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034758.step1.purchase.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-034758 | - | [TD-TC-034758.step1.purchase.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034758.step1.purchase.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=DE5028FE26168329, 9F36=776C, 9F37=29CF896F, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-035029 | - | [TD-TC-035029.step1.return.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035029.step1.return.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-035029 | - | [TD-TC-035029.step1.return.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035029.step1.return.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=2C687F9F0E9FA3CD, 9F36=8A6D, 9F37=D11751EC, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-035038 | - | [TD-TC-035038.step1.return.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035038.step1.return.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-035038 | - | [TD-TC-035038.step1.return.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035038.step1.return.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=E1C4C127A0B7225E, 9F36=3EF9, 9F37=5478258A, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-035038 | - | [TD-TC-035038.step1.return.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035038.step1.return.json#L54) → `EMV Request Data Segment → EMVChipData` | `22 tags, CVM 9F34 = 5E0302` | Contactless chip data reuses the contact tag set |
| TC-035155 | - | [TD-TC-035155.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035155.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-035155 | - | [TD-TC-035155.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035155.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=CA746ABA8A85D7F6, 9F36=D3F4, 9F37=567FC51C, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-034746 | - | [TD-TC-034746.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034746.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-034746 | - | [TD-TC-034746.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034746.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=91ACE7DF3C4FCF1E, 9F36=A8E4, 9F37=35AC78AE, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-034774 | - | [TD-TC-034774.step1.purchase.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034774.step1.purchase.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-034774 | - | [TD-TC-034774.step1.purchase.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034774.step1.purchase.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=84BF78C846D92727, 9F36=3266, 9F37=57F739B7, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-034759 | - | [TD-TC-034759.step1.purchase.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034759.step1.purchase.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-034759 | - | [TD-TC-034759.step1.purchase.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034759.step1.purchase.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=51A9F40E3F44C285, 9F36=4256, 9F37=CF967612, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-035030 | - | [TD-TC-035030.step1.return.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035030.step1.return.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-035030 | - | [TD-TC-035030.step1.return.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035030.step1.return.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=C2CA6C491FA3B6BE, 9F36=E97D, 9F37=9F6EE926, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |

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

[TC-034746](#tc-034746), [TC-034747](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L2), [TC-034748](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L3), [TC-034749](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L4), [TC-034750](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L5), [TC-034751](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L6), [TC-034752](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L7), [TC-034753](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L8), [TC-034754](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L9), [TC-034755](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L10), [TC-034756](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L11), [TC-034757](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L12), [TC-034758](#tc-034758), [TC-034759](#tc-034759), [TC-034760](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L15), [TC-034761](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L16), [TC-034762](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L17), [TC-034763](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L18), [TC-034764](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L19), [TC-034765](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L20), [TC-034766](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L21), [TC-034767](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L22), [TC-034768](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L23), [TC-034769](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L24), [TC-034770](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L25), [TC-034771](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L26), [TC-034772](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L27), [TC-034773](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L28), [TC-034774](#tc-034774), [TC-034775](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L30), [TC-034776](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L31), [TC-034777](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L32), [TC-034778](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L33), [TC-034779](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L34), [TC-034780](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L35), [TC-034782](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L36), [TC-034783](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L37), [TC-034784](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L38), [TC-034785](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L39), [TC-034786](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L40), [TC-034787](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L41), [TC-034788](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L42), [TC-034789](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L43), [TC-034790](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L44), [TC-034791](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L45), [TC-034792](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L46), [TC-034793](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L47), [TC-034794](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L48), [TC-034795](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L49), [TC-034796](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L50), [TC-034797](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L51), [TC-034798](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L52), [TC-034799](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L53), [TC-034800](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L54), [TC-034801](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L55), [TC-034802](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L56), [TC-034803](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L57), [TC-034804](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L58), [TC-034805](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L59), [TC-034806](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L60), [TC-034807](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L61), [TC-034808](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L62), [TC-034809](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L63), [TC-034810](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L64), [TC-034811](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L65), [TC-034812](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L66), [TC-034813](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L67), [TC-034814](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L68), [TC-034815](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L69), [TC-034816](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L70), [TC-034818](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L71), [TC-034819](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L72), [TC-034820](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L73), [TC-034822](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L74), [TC-034823](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L75), [TC-034824](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L76), [TC-034825](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L77), [TC-034827](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L78), [TC-034828](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L79), [TC-034829](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L80), [TC-034830](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L81), [TC-034831](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L82), [TC-034832](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L83), [TC-034833](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L84), [TC-034834](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L85), [TC-034835](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L86), [TC-034837](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L87), [TC-034838](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L88), [TC-034839](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L89), [TC-034840](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L90), [TC-034841](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L91), [TC-034842](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L92), [TC-034843](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L93), [TC-034844](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L94), [TC-034845](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L95), [TC-034846](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L96), [TC-034847](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L97), [TC-034849](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L98), [TC-034850](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L99), [TC-034853](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L100), [TC-034854](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L101), [TC-034855](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L102), [TC-034856](#tc-034856), [TC-034857](#tc-034857), [TC-034858](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L105), [TC-034859](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L106), [TC-034861](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L107), [TC-034862](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L108), [TC-034863](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L109), [TC-034864](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L110), [TC-034866](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L111), [TC-034867](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L112), [TC-034868](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L113), [TC-034869](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L114), [TC-034870](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L115), [TC-034871](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L116), [TC-034872](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L117), [TC-034873](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L118), [TC-034874](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L119), [TC-034876](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L120), [TC-034877](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L121), [TC-034878](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L122), [TC-034879](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L123), [TC-034880](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L124), [TC-034881](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L125), [TC-034882](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L126), [TC-034883](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L127), [TC-034884](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L128), [TC-034885](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L129), [TC-034886](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L130), [TC-034888](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L131), [TC-034889](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L132), [TC-034892](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L133), [TC-034894](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L134), [TC-034895](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L135), [TC-034896](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L136), [TC-034897](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L137), [TC-034899](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L138), [TC-034900](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L139), [TC-034901](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L140), [TC-034902](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L141), [TC-034903](#tc-034903), [TC-034904](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L143), [TC-034905](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L144), [TC-034906](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L145), [TC-034907](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L146), [TC-034909](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L147), [TC-034910](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L148), [TC-034911](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L149), [TC-034912](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L150), [TC-034913](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L151), [TC-034914](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L152), [TC-034915](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L153), [TC-034916](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L154), [TC-034917](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L155), [TC-034918](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L156), [TC-034919](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L157), [TC-034921](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L158), [TC-034922](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L159), [TC-034925](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L160), [TC-034927](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L161), [TC-034928](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L162), [TC-034929](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L163), [TC-034930](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L164), [TC-034932](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L165), [TC-034933](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L166), [TC-034934](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L167), [TC-034935](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L168), [TC-034936](#tc-034936), [TC-034937](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L170), [TC-034938](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L171), [TC-034939](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L172), [TC-034940](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L173), [TC-034942](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L174), [TC-034943](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L175), [TC-034944](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L176), [TC-034945](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L177), [TC-034946](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L178), [TC-034947](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L179), [TC-034948](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L180), [TC-034949](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L181), [TC-034950](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L182), [TC-034951](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L183), [TC-034952](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L184), [TC-034954](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L185), [TC-034955](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L186), [TC-034958](#tc-034958), [TC-034960](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L188), [TC-034961](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L189), [TC-034962](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L190), [TC-034963](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L191), [TC-034965](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L192), [TC-034966](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L193), [TC-034967](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L194), [TC-034968](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L195), [TC-034969](#tc-034969), [TC-034970](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L197), [TC-034971](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L198), [TC-034972](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L199), [TC-034973](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L200), [TC-034974](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L201), [TC-034975](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L202), [TC-034976](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L203), [TC-034977](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L204), [TC-034978](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L205), [TC-034979](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L206), [TC-034980](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L207), [TC-034981](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L208), [TC-034982](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L209), [TC-034983](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L210), [TC-034984](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L211), [TC-034985](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L212), [TC-034986](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L213), [TC-034990](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L214), [TC-034991](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L215), [TC-034993](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L216), [TC-034994](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L217), [TC-034995](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L218), [TC-034996](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L219), [TC-034998](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L220), [TC-034999](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L221), [TC-035000](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L222), [TC-035001](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L223), [TC-035002](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L224), [TC-035003](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L225), [TC-035004](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L226), [TC-035005](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L227), [TC-035006](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L228), [TC-035008](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L229), [TC-035009](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L230), [TC-035010](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L231), [TC-035011](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L232), [TC-035012](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L233), [TC-035013](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L234), [TC-035014](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L235), [TC-035015](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L236), [TC-035016](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L237), [TC-035017](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L238), [TC-035018](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L239), [TC-035020](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L240), [TC-035021](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L241), [TC-035024](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L242), [TC-035025](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L243), [TC-035026](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L244), [TC-035027](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L245), [TC-035028](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L246), [TC-035029](#tc-035029), [TC-035030](#tc-035030), [TC-035031](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L249), [TC-035033](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L250) and 114 more - every one is in [Defects_in_the_run.csv](Defects_in_the_run.csv)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-034903](#tc-034903) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L142)) | `pending_sme` | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-034903.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034903.step1.purchase.json), [TD-TC-034903.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034903.step2.reversal.json) |
| [TC-034936](#tc-034936) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L169)) | `pending_sme` | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-034936.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034936.step1.purchase.json), [TD-TC-034936.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034936.step2.reversal.json) |
| [TC-034758](#tc-034758) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L13)) | `pending_sme` | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-034758.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034758.step1.purchase.json), [TD-TC-034758.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034758.step2.reversal.json) |
| [TC-034969](#tc-034969) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L196)) | `pending_sme` | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-034969.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034969.step1.purchase.json), [TD-TC-034969.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034969.step2.reversal.json) |
| [TC-035029](#tc-035029) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L247)) | `pending_sme` | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return -> Void of a Merchandise Return -> Totals Request | [TD-TC-035029.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035029.step1.return.json), [TD-TC-035029.step2.void-return.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035029.step2.void-return.json), [TD-TC-035029.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035029.step3.totals.json) |
| [TC-035038](#tc-035038) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L255)) | `pending_sme` | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return -> Void of a Merchandise Return -> Totals Request | [TD-TC-035038.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035038.step1.return.json), [TD-TC-035038.step2.void-return.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035038.step2.void-return.json), [TD-TC-035038.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035038.step3.totals.json) |
| [TC-034856](#tc-034856) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L103)) | `pending_sme` | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm) | Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 Walmart MDEX EBT card (transaction not supported) -> declined | [TD-TC-034856.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034856.json) |
| [TC-035155](#tc-035155) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L357)) | `pending_sme` | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture EBT Data Segment omitted where requires it → declined | EBT Data Segment (segment 103) omitted where p.407 requires it | [TD-TC-035155.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035155.json) |
| [TC-034746](#tc-034746) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L1)) | `pending_sme` | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved | Happy path: Purchase/Capture approved | [TD-TC-034746.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034746.json) |
| [TC-034774](#tc-034774) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L29)) | `pending_sme` | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture approved -> Totals Request | [TD-TC-034774.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034774.step1.purchase.json), [TD-TC-034774.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034774.step2.totals.json) |
| [TC-034857](#tc-034857) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L104)) | `pending_sme` | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → approved | Happy path: Cancellation as described on p.85 (support to confirm) | [TD-TC-034857.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034857.json) |
| [TC-034958](#tc-034958) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L187)) | `pending_sme` | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Credential on File Purchase/Capture → approved | Happy path: Purchase/Capture approved | [TD-TC-034958.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034958.json) |
| + 2 more: [TC-034759](#tc-034759), [TC-035030](#tc-035030) | | | | |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-034903 | 1 | [TD-TC-034903.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034903.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | `5560894163170977` | Declared stand-in (awaiting_client_value): Account Number |
| TC-034903 | 1 | [TD-TC-034903.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034903.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `0132` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-034903 | 1 | [TD-TC-034903.step1.purchase.json line 16](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034903.step1.purchase.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | `EEDBD5EA0982B9D829D43945698DBB9E1B07` | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data |
| TC-034903 | 2 | [TD-TC-034903.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034903.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | `5560894163170977` | Declared stand-in (awaiting_client_value): Account Number |
| TC-034903 | 2 | [TD-TC-034903.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034903.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `0132` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-034936 | 1 | [TD-TC-034936.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034936.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | `5567910851719520` | Declared stand-in (awaiting_client_value): Account Number |
| TC-034936 | 1 | [TD-TC-034936.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034936.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `0528` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-034936 | 1 | [TD-TC-034936.step1.purchase.json line 16](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034936.step1.purchase.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | `66A64E1DFDD3A6D1C0DB321C640BC533C900` | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data |
| TC-034936 | 2 | [TD-TC-034936.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034936.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | `5567910851719520` | Declared stand-in (awaiting_client_value): Account Number |
| TC-034936 | 2 | [TD-TC-034936.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034936.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `0528` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-034758 | 1 | [TD-TC-034758.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034758.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | `5532855966551494` | Declared stand-in (awaiting_client_value): Account Number |
| TC-034758 | 1 | [TD-TC-034758.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034758.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `32042018854108683010` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-034758 | 1 | [TD-TC-034758.step1.purchase.json line 16](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034758.step1.purchase.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | `81826EEA02AB98664D877525232D745E7756` | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data |
| TC-034758 | 2 | [TD-TC-034758.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034758.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | `5532855966551494` | Declared stand-in (awaiting_client_value): Account Number |
| TC-034758 | 2 | [TD-TC-034758.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034758.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `3204` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-034969 | 1 | [TD-TC-034969.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034969.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | `5565112308292902` | Declared stand-in (awaiting_client_value): Account Number |
| TC-034969 | 1 | [TD-TC-034969.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034969.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `0532` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-034969 | 1 | [TD-TC-034969.step1.purchase.json line 16](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034969.step1.purchase.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | `ABF84D31E0DE064005D7B707EC39299DB46F` | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data |
| TC-034969 | 2 | [TD-TC-034969.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034969.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | `5565112308292902` | Declared stand-in (awaiting_client_value): Account Number |
| TC-034969 | 2 | [TD-TC-034969.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034969.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `0532` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-035029 | 1 | [TD-TC-035029.step1.return.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035029.step1.return.json#L14) → `Standard Message Data Segment → AccountNumber` | `5560995847582345` | Declared stand-in (awaiting_client_value): Account Number |
| TC-035029 | 1 | [TD-TC-035029.step1.return.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035029.step1.return.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `31062013053716502010` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-035029 | 1 | [TD-TC-035029.step1.return.json line 16](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035029.step1.return.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | `DEFAD8B52CCD64B96E2F0096794A40880D6F` | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data |
| TC-035029 | 2 | [TD-TC-035029.step2.void-return.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035029.step2.void-return.json#L14) → `Standard Message Data Segment → AccountNumber` | `5560995847582345` | Declared stand-in (awaiting_client_value): Account Number |
| + 10 more with the same kind of finding: [TC-035029](#tc-035029), [TC-035038](#tc-035038), [TC-034856](#tc-034856), [TC-035155](#tc-035155), [TC-034746](#tc-034746), [TC-034774](#tc-034774), [TC-034857](#tc-034857), [TC-034958](#tc-034958), [TC-034759](#tc-034759), [TC-035030](#tc-035030) | | | | |

### Expected behavior

- Client to supply the value; recalculate the segment length when it is filled in.

### Why it matters

- Declared stand-in: test_data_meta/TD-TC-034903.step1.purchase.meta.json lists AccountNumber = '5560894163170977' as awaiting_client_value. The validator reported D-09 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5560894163170977'.
- Declared stand-in: test_data_meta/TD-TC-034903.step1.purchase.meta.json lists CardDiscretionaryBlockData = '0132' as awaiting_client_value (replaced by data read from the card (p.371) of the client's test card, together with its Account Number). The validator reported D-09 X_TD_DIFFERS_FROM_TC: Card Discretionary Block Data is sent although the test case omits it - The test case leaves Card Discretionary Block Data out (method awaiting_client_value), but the file sends '0132'.
- Declared stand-in: test_data_meta/TD-TC-034903.step1.purchase.meta.json lists EncryptedPINBlockData = 'EEDBD5EA0982B9D829D43945698DBB9E1B07' as awaiting_client_value (replaced by DUKPT PIN block from the client's EBT test card and key; not required for a completion (p.382)). The validator reported D-09 X_TD_DIFFERS_FROM_TC: Encrypted PIN Block Data is sent although the test case omits it - The test case leaves Encrypted PIN Block Data out (method awaiting_client_value), but the file sends 'EEDBD5EA0982B9D829D43945698DBB9E1B07'.
- Declared stand-in: test_data_meta/TD-TC-034903.step2.reversal.meta.json lists AccountNumber = '5560894163170977' as awaiting_client_value. The validator reported D-09 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5560894163170977'.
- Declared stand-in: test_data_meta/TD-TC-034903.step2.reversal.meta.json lists CardDiscretionaryBlockData = '0132' as awaiting_client_value (replaced by expiration date YYMM (follow-on, p.105) of the client's test card, together with its Account Number). The validator reported D-09 X_TD_DIFFERS_FROM_TC: Card Discretionary Block Data is sent although the test case omits it - The test case leaves Card Discretionary Block Data out (method awaiting_client_value), but the file sends '0132'.
- Declared stand-in: test_data_meta/TD-TC-034936.step1.purchase.meta.json lists EncryptedPINBlockData = '66A64E1DFDD3A6D1C0DB321C640BC533C900' as awaiting_client_value (replaced by DUKPT PIN block from the client's EBT test card and key; not required for a completion (p.382)). The validator reported D-09 X_TD_DIFFERS_FROM_TC: Encrypted PIN Block Data is sent although the test case omits it - The test case leaves Encrypted PIN Block Data out (method awaiting_client_value), but the file sends '66A64E1DFDD3A6D1C0DB321C640BC533C900'.
- Declared stand-in: test_data_meta/TD-TC-034758.step1.purchase.meta.json lists EncryptedPINBlockData = '81826EEA02AB98664D877525232D745E7756' as awaiting_client_value (replaced by DUKPT PIN block from the client's EBT test card and key; not required for a completion (p.382)). The validator reported D-09 X_TD_DIFFERS_FROM_TC: Encrypted PIN Block Data is sent although the test case omits it - The test case leaves Encrypted PIN Block Data out (method awaiting_client_value), but the file sends '81826EEA02AB98664D877525232D745E7756'.
- Declared stand-in: test_data_meta/TD-TC-034969.step1.purchase.meta.json lists EncryptedPINBlockData = 'ABF84D31E0DE064005D7B707EC39299DB46F' as awaiting_client_value (replaced by DUKPT PIN block from the client's EBT test card and key; not required for a completion (p.382)). The validator reported D-09 X_TD_DIFFERS_FROM_TC: Encrypted PIN Block Data is sent although the test case omits it - The test case leaves Encrypted PIN Block Data out (method awaiting_client_value), but the file sends 'ABF84D31E0DE064005D7B707EC39299DB46F'.
- Declared stand-in: test_data_meta/TD-TC-035029.step1.return.meta.json lists AccountNumber = '5560995847582345' as awaiting_client_value. The validator reported D-06 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5560995847582345'.
- Declared stand-in: test_data_meta/TD-TC-035029.step1.return.meta.json lists CardDiscretionaryBlockData = '31062013053716502010' as awaiting_client_value (replaced by data read from the card (p.371) of the client's test card, together with its Account Number). The validator reported D-06 X_TD_DIFFERS_FROM_TC: Card Discretionary Block Data is sent although the test case omits it - The test case leaves Card Discretionary Block Data out (method awaiting_client_value), but the file sends '31062013053716502010'.
- Declared stand-in: test_data_meta/TD-TC-035029.step1.return.meta.json lists EncryptedPINBlockData = 'DEFAD8B52CCD64B96E2F0096794A40880D6F' as awaiting_client_value (replaced by DUKPT PIN block from the client's EBT test card and key; not required for a completion (p.382)). The validator reported D-06 X_TD_DIFFERS_FROM_TC: Encrypted PIN Block Data is sent although the test case omits it - The test case leaves Encrypted PIN Block Data out (method awaiting_client_value), but the file sends 'DEFAD8B52CCD64B96E2F0096794A40880D6F'.
- Declared stand-in: test_data_meta/TD-TC-035029.step2.void-return.meta.json lists AccountNumber = '5560995847582345' as awaiting_client_value. The validator reported D-06 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5560995847582345'.
- Declared stand-in: test_data_meta/TD-TC-035029.step2.void-return.meta.json lists CardDiscretionaryBlockData = '3106' as awaiting_client_value (replaced by expiration date YYMM (follow-on, p.105) of the client's test card, together with its Account Number). The validator reported D-06 X_TD_DIFFERS_FROM_TC: Card Discretionary Block Data is sent although the test case omits it - The test case leaves Card Discretionary Block Data out (method awaiting_client_value), but the file sends '3106'.
- Declared stand-in: test_data_meta/TD-TC-035038.step1.return.meta.json lists EncryptedPINBlockData = '834D65774ECF4130EE096AEE1CA2CB676559' as awaiting_client_value (replaced by DUKPT PIN block from the client's EBT test card and key; not required for a completion (p.382)). The validator reported D-06 X_TD_DIFFERS_FROM_TC: Encrypted PIN Block Data is sent although the test case omits it - The test case leaves Encrypted PIN Block Data out (method awaiting_client_value), but the file sends '834D65774ECF4130EE096AEE1CA2CB676559'.
- Declared stand-in: test_data_meta/TD-TC-034856.meta.json lists AccountNumber = '5569739635133106' as awaiting_client_value. The validator reported D-09 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5569739635133106'.
- Declared stand-in: test_data_meta/TD-TC-034856.meta.json lists CardDiscretionaryBlockData = '2707' as awaiting_client_value (replaced by expiration date YYMM (follow-on, p.105) of the client's test card, together with its Account Number). The validator reported D-09 X_TD_DIFFERS_FROM_TC: Card Discretionary Block Data is sent although the test case omits it - The test case leaves Card Discretionary Block Data out (method awaiting_client_value), but the file sends '2707'.
- Declared stand-in: test_data_meta/TD-TC-035155.meta.json lists CardDiscretionaryBlockData = '29102011571905749010' as awaiting_client_value (replaced by data read from the card (p.371) of the client's test card, together with its Account Number). The validator reported D-09 X_TD_DIFFERS_FROM_TC: Card Discretionary Block Data is sent although the test case omits it - The test case leaves Card Discretionary Block Data out (method awaiting_client_value), but the file sends '29102011571905749010'.
- Declared stand-in: test_data_meta/TD-TC-035155.meta.json lists EncryptedPINBlockData = '9FC02F6BC94ECDE9031742FFB90AC30182AE' as awaiting_client_value (replaced by DUKPT PIN block from the client's EBT test card and key; not required for a completion (p.382)). The validator reported D-09 X_TD_DIFFERS_FROM_TC: Encrypted PIN Block Data is sent although the test case omits it - The test case leaves Encrypted PIN Block Data out (method awaiting_client_value), but the file sends '9FC02F6BC94ECDE9031742FFB90AC30182AE'.
- Declared stand-in: test_data_meta/TD-TC-034746.meta.json lists EncryptedPINBlockData = 'C43529A9F70F3F2488C2F33776C5457A9C2D' as awaiting_client_value (replaced by DUKPT PIN block from the client's EBT test card and key; not required for a completion (p.382)). The validator reported D-06 X_TD_DIFFERS_FROM_TC: Encrypted PIN Block Data is sent although the test case omits it - The test case leaves Encrypted PIN Block Data out (method awaiting_client_value), but the file sends 'C43529A9F70F3F2488C2F33776C5457A9C2D'.
- Declared stand-in: test_data_meta/TD-TC-034774.step1.purchase.meta.json lists EncryptedPINBlockData = '0EC2DE4751CAE48E53169F304CDABC82AE5B' as awaiting_client_value (replaced by DUKPT PIN block from the client's EBT test card and key; not required for a completion (p.382)). The validator reported D-06 X_TD_DIFFERS_FROM_TC: Encrypted PIN Block Data is sent although the test case omits it - The test case leaves Encrypted PIN Block Data out (method awaiting_client_value), but the file sends '0EC2DE4751CAE48E53169F304CDABC82AE5B'.
- Declared stand-in: test_data_meta/TD-TC-034958.meta.json lists EncryptedPINBlockData = 'A3763142948E730DCD7DF8ED656F05F202C1' as awaiting_client_value (replaced by DUKPT PIN block from the client's EBT test card and key; not required for a completion (p.382)). The validator reported D-06 X_TD_DIFFERS_FROM_TC: Encrypted PIN Block Data is sent although the test case omits it - The test case leaves Encrypted PIN Block Data out (method awaiting_client_value), but the file sends 'A3763142948E730DCD7DF8ED656F05F202C1'.
- Declared stand-in: test_data_meta/TD-TC-034759.step1.purchase.meta.json lists EncryptedPINBlockData = '2F4F60F114EF904CA6EB3932D59E423A1844' as awaiting_client_value (replaced by DUKPT PIN block from the client's EBT test card and key; not required for a completion (p.382)). The validator reported D-09 X_TD_DIFFERS_FROM_TC: Encrypted PIN Block Data is sent although the test case omits it - The test case leaves Encrypted PIN Block Data out (method awaiting_client_value), but the file sends '2F4F60F114EF904CA6EB3932D59E423A1844'.
- Declared stand-in: test_data_meta/TD-TC-035030.step1.return.meta.json lists EncryptedPINBlockData = '1BF662FFCFF9742E184C47D8F47CAE8EDB21' as awaiting_client_value (replaced by DUKPT PIN block from the client's EBT test card and key; not required for a completion (p.382)). The validator reported D-06 X_TD_DIFFERS_FROM_TC: Encrypted PIN Block Data is sent although the test case omits it - The test case leaves Encrypted PIN Block Data out (method awaiting_client_value), but the file sends '1BF662FFCFF9742E184C47D8F47CAE8EDB21'.

### Acceptance criteria

- Client to supply the value; recalculate the segment length when it is filled in.

**Test data excerpt - [TC-034903](#tc-034903), step 1, `TD-TC-034903.step1.purchase.json` (selected fields, actual then expected):**

```jsonc
// actual - line 14
"AccountNumber": "5560894163170977",
// expected
"AccountNumber": "5560894163170977",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
// actual - line 15
"CardDiscretionaryBlockData": "0132",
// expected
"CardDiscretionaryBlockData": "0132",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
// actual - line 16
"EncryptedPINBlockData": "EEDBD5EA0982B9D829D43945698DBB9E1B07",
// expected
"EncryptedPINBlockData": "EEDBD5EA0982B9D829D43945698DBB9E1B07",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
```

<a id="d10"></a>

## Defect 10: Expiry format for stored credentials (entry mode 10) not stated

**Priority:** Medium · **Kind:** To confirm with BUYPASS / SME · **Test cases:** 2 shown (37 in the run) · **Defect id:** S-01 (also in 27-11 (95 test cases))

<details><summary>All 37 test cases of the run with this defect (click to expand)</summary>

[TC-034958](#tc-034958), [TC-034960](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L188), [TC-034961](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L189), [TC-034962](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L190), [TC-034963](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L191), [TC-034965](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L192), [TC-034966](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L193), [TC-034967](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L194), [TC-034968](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L195), [TC-034969](#tc-034969), [TC-034970](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L197), [TC-034971](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L198), [TC-034972](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L199), [TC-034973](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L200), [TC-034974](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L201), [TC-034975](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L202), [TC-034976](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L203), [TC-034977](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L204), [TC-034978](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L205), [TC-034979](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L206), [TC-034980](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L207), [TC-034981](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L208), [TC-034982](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L209), [TC-034983](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L210), [TC-034984](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L211), [TC-034985](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L212), [TC-034986](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L213), [TC-034990](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L214), [TC-035075](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L287), [TC-035076](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L288), [TC-035077](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L289), [TC-035078](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L290), [TC-035079](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L291), [TC-035080](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L292), [TC-035081](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L293), [TC-035111](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L315), [TC-035112](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L316)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-034969](#tc-034969) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L196)) | `pending_sme` | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-034969.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034969.step1.purchase.json), [TD-TC-034969.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034969.step2.reversal.json) |
| [TC-034958](#tc-034958) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L187)) | `pending_sme` | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Credential on File Purchase/Capture → approved | Happy path: Purchase/Capture approved | [TD-TC-034958.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034958.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-034969 | - | Card Discretionary Block Data (entry mode 10 steps) | `0532` | Expiry format for stored credentials is not stated |
| TC-034958 | - | Card Discretionary Block Data (entry mode 10 steps) | `1129` | Expiry format for stored credentials is not stated |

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

[TC-034766](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L21), [TC-034767](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L22), [TC-034768](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L23), [TC-034770](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L25), [TC-034771](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L26), [TC-034772](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L27), [TC-034773](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L28), [TC-034804](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L58), [TC-034805](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L59), [TC-034806](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L60), [TC-034808](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L62), [TC-034809](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L63), [TC-034810](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L64), [TC-034811](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L65), [TC-034819](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L72), [TC-034839](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L89), [TC-034840](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L90), [TC-034841](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L91), [TC-034843](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L93), [TC-034844](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L94), [TC-034845](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L95), [TC-034846](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L96), [TC-034857](#tc-034857), [TC-034858](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L105), [TC-034878](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L122), [TC-034879](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L123), [TC-034880](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L124), [TC-034882](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L126), [TC-034883](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L127), [TC-034884](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L128), [TC-034885](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L129), [TC-034911](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L149), [TC-034912](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L150), [TC-034913](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L151), [TC-034915](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L153), [TC-034916](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L154), [TC-034917](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L155), [TC-034918](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L156), [TC-034944](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L176), [TC-034945](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L177), [TC-034946](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L178), [TC-034948](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L180), [TC-034949](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L181), [TC-034950](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L182), [TC-034951](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L183), [TC-034976](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L203), [TC-034977](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L204), [TC-034978](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L205), [TC-034980](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L207), [TC-034981](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L208), [TC-034982](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L209), [TC-034983](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L210), [TC-035010](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L231), [TC-035011](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L232), [TC-035012](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L233), [TC-035014](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L235), [TC-035015](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L236), [TC-035016](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L237), [TC-035017](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L238), [TC-035024](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L242), [TC-035025](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L243), [TC-035026](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L244), [TC-035027](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L245), [TC-035028](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L246), [TC-035029](#tc-035029), [TC-035030](#tc-035030), [TC-035031](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L249), [TC-035033](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L250), [TC-035034](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L251), [TC-035035](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L252), [TC-035036](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L253), [TC-035037](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L254), [TC-035038](#tc-035038), [TC-035039](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L256), [TC-035040](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L257), [TC-035042](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L258), [TC-035043](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L259), [TC-035044](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L260), [TC-035045](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L261), [TC-035046](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L262), [TC-035047](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L263), [TC-035048](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L264), [TC-035049](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L265), [TC-035051](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L266), [TC-035052](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L267), [TC-035053](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L268), [TC-035054](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L269), [TC-035055](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L270), [TC-035056](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L271), [TC-035057](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L272), [TC-035059](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L273), [TC-035060](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L274), [TC-035061](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L275), [TC-035062](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L276), [TC-035063](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L277), [TC-035064](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L278), [TC-035065](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L279), [TC-035067](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L280), [TC-035068](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L281), [TC-035069](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L282), [TC-035070](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L283), [TC-035071](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L284), [TC-035072](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L285), [TC-035073](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L286), [TC-035075](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L287), [TC-035076](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L288), [TC-035077](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L289), [TC-035078](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L290), [TC-035079](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L291), [TC-035080](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L292), [TC-035081](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L293), [TC-035083](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L294), [TC-035084](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L295), [TC-035085](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L296), [TC-035086](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L297), [TC-035087](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L298), [TC-035088](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L299), [TC-035089](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L300), [TC-035091](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L301), [TC-035092](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L302), [TC-035093](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L303), [TC-035095](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L304), [TC-035096](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L305), [TC-035097](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L306), [TC-035099](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L307), [TC-035100](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L308), [TC-035102](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L309), [TC-035103](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L310), [TC-035105](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L311), [TC-035106](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L312), [TC-035108](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L313), [TC-035109](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L314), [TC-035111](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L315), [TC-035112](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L316), [TC-035114](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L317), [TC-035115](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L318), [TC-035125](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L327), [TC-035128](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L330), [TC-035131](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L333), [TC-035133](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L335), [TC-035135](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L337), [TC-035137](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L339), [TC-035139](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L341), [TC-035140](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L342), [TC-035141](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L343), [TC-035142](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L344), [TC-035143](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L345), [TC-035144](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L346), [TC-035145](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L347), [TC-035146](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L348)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-035029](#tc-035029) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L247)) | `pending_sme` | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return -> Void of a Merchandise Return -> Totals Request | [TD-TC-035029.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035029.step1.return.json), [TD-TC-035029.step2.void-return.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035029.step2.void-return.json), [TD-TC-035029.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035029.step3.totals.json) |
| [TC-035038](#tc-035038) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L255)) | `pending_sme` | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return -> Void of a Merchandise Return -> Totals Request | [TD-TC-035038.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035038.step1.return.json), [TD-TC-035038.step2.void-return.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035038.step2.void-return.json), [TD-TC-035038.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035038.step3.totals.json) |
| [TC-034857](#tc-034857) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L104)) | `pending_sme` | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → approved | Happy path: Cancellation as described on p.85 (support to confirm) | [TD-TC-034857.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034857.json) |
| [TC-035030](#tc-035030) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L248)) | `pending_sme` | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return approved -> Totals Request | [TD-TC-035030.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035030.step1.return.json), [TD-TC-035030.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035030.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-035029 | - | test case record [test_cases.jsonl line 247](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L247) → `step 1 expected_response` | `step 1 expected_response` = `null` | The test case does not state the expected Response Code |
| TC-035038 | - | test case record [test_cases.jsonl line 255](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L255) → `step 1 expected_response` | `step 1 expected_response` = `null` | The test case does not state the expected Response Code |
| TC-034857 | - | test case record [test_cases.jsonl line 104](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L104) → `expected_response.response_code (step 1)` | `expected_response.response_code (step 1)` = `null` | The test case accepts several Response Codes instead of one |
| TC-035030 | - | test case record [test_cases.jsonl line 248](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L248) → `step 1 expected_response` | `step 1 expected_response` = `null` | The test case does not state the expected Response Code |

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

[TC-034773](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L28), [TC-034774](#tc-034774), [TC-034811](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L65), [TC-034812](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L66), [TC-034846](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L96), [TC-034847](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L97), [TC-034885](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L129), [TC-034886](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L130), [TC-034918](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L156), [TC-034919](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L157), [TC-034951](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L183), [TC-034952](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L184), [TC-034983](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L210), [TC-034984](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L211), [TC-035017](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L238), [TC-035018](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L239), [TC-035029](#tc-035029), [TC-035030](#tc-035030), [TC-035038](#tc-035038), [TC-035039](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L256), [TC-035048](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L264), [TC-035049](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L265), [TC-035056](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L271), [TC-035057](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L272), [TC-035064](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L278), [TC-035065](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L279), [TC-035072](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L285), [TC-035073](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L286), [TC-035080](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L292), [TC-035081](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L293), [TC-035088](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L299), [TC-035089](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L300), [TC-035092](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L302), [TC-035096](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L305), [TC-035100](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L308), [TC-035103](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L310), [TC-035106](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L312), [TC-035109](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L314), [TC-035112](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L316), [TC-035115](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L318)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-035029](#tc-035029) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L247)) | `pending_sme` | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return -> Void of a Merchandise Return -> Totals Request | [TD-TC-035029.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035029.step1.return.json), [TD-TC-035029.step2.void-return.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035029.step2.void-return.json), [TD-TC-035029.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035029.step3.totals.json) |
| [TC-035038](#tc-035038) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L255)) | `pending_sme` | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return -> Void of a Merchandise Return -> Totals Request | [TD-TC-035038.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035038.step1.return.json), [TD-TC-035038.step2.void-return.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035038.step2.void-return.json), [TD-TC-035038.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035038.step3.totals.json) |
| [TC-034774](#tc-034774) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L29)) | `pending_sme` | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture approved -> Totals Request | [TD-TC-034774.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034774.step1.purchase.json), [TD-TC-034774.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034774.step2.totals.json) |
| [TC-035030](#tc-035030) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L248)) | `pending_sme` | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return approved -> Totals Request | [TD-TC-035030.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035030.step1.return.json), [TD-TC-035030.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035030.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-035029 | 3 | [TD-TC-035029.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035029.step3.totals.json#L5) → `Totals Data Segment` | `MB8ZPRF3, 1LY6M9R9, 5HQ72WYL` | The device version fields of the Totals Request are generated values |
| TC-035038 | 3 | [TD-TC-035038.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035038.step3.totals.json#L5) → `Totals Data Segment` | `LEATNZ7C, IOVIREA8, OTN8ZFHB` | The device version fields of the Totals Request are generated values |
| TC-034774 | 2 | [TD-TC-034774.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034774.step2.totals.json#L5) → `Totals Data Segment` | `RZW3RVPG, XCCDKAZD, QD00PN6O` | The device version fields of the Totals Request are generated values |
| TC-035030 | 2 | [TD-TC-035030.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035030.step2.totals.json#L5) → `Totals Data Segment` | `BX88WCBH, TFVO8CYV, X5QW11BP` | The device version fields of the Totals Request are generated values |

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

**Test data excerpt - [TC-035029](#tc-035029), step 3, `TD-TC-035029.step3.totals.json` (selected fields, actual then expected):**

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

[TC-035030](#tc-035030), [TC-035039](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L256), [TC-035049](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L265), [TC-035057](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L272), [TC-035065](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L279), [TC-035073](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L286), [TC-035081](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L293), [TC-035089](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L300)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-035030](#tc-035030) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L248)) | `pending_sme` | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return approved -> Totals Request | [TD-TC-035030.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035030.step1.return.json), [TD-TC-035030.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035030.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-035030 | 2 | [TD-TC-035030.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035030.step2.totals.json#L5) → `Totals Data Segment` | `count 00001, amount 00000000, grand total 00000000` | The totals do not match the transactions of the flow |

### Expected behavior

- Confirm with BUYPASS how a negative net amount is reported in the Totals Request.

### Why it matters

- Section 9.2: a Merchandise Return increases the count and decreases the dollar amount, so the card bucket nets to count 00001 and amount -$15.00. Card Type Total Amount (Element 15) is a fixed-length unsigned 8-digit amount and ATL105 does not say how a negative net amount is sent; the file sends 00000000.

### Acceptance criteria

- Confirm with BUYPASS how a negative net amount is reported in the Totals Request.

**Specification reference (ATL105, word for word):**

- Section 9.2 Local Totals, PDF p.72 (printed 9-8): "A Merchandise Return increases the count and decreases the dollar amount for the corresponding category as well as the grand total." ([ATL105 text line 3733](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L3733))
- Element 15 Card Type Total Amount (Chapter 13), PDF p.374 (printed 13-34): "Fixed length of eight digits with two assumed decimal places" ([ATL105 text line 21868](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L21868))

**Test data excerpt - [TC-035030](#tc-035030), step 2, `TD-TC-035030.step2.totals.json` (selected fields, actual then expected):**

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

[TC-034747](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L2), [TC-034753](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L8), [TC-034754](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L9), [TC-034762](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L17), [TC-034784](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L38), [TC-034790](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L44), [TC-034791](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L45), [TC-034799](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L53), [TC-034820](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L73), [TC-034827](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L78), [TC-034835](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L86), [TC-034859](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L106), [TC-034866](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L111), [TC-034874](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L119), [TC-034892](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L133), [TC-034899](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L138), [TC-034907](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L146), [TC-034925](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L160), [TC-034932](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L165), [TC-034940](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L173), [TC-034958](#tc-034958), [TC-034965](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L192), [TC-034973](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L200), [TC-034991](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L215), [TC-034998](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L220), [TC-035006](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L228), [TC-035154](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L356), [TC-035156](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L358), [TC-035157](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L359), [TC-035158](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L360), [TC-035159](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L361), [TC-035160](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L362), [TC-035163](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L363), [TC-035165](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L365)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-034958](#tc-034958) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L187)) | `pending_sme` | BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Credential on File Purchase/Capture → approved | Happy path: Purchase/Capture approved | [TD-TC-034958.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034958.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-034958 | - | test case record [test_cases.jsonl line 187](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L187) → `spec_basis[7]` | `spec_basis[7]` = `p.153: "stored credential POS Entry Mode value of '10'"` | The quote cited for p.153 is not word-for-word in ATL105 |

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
| Information | Join Account Number and expiry with '=' in the wire message | [TC-034903](#tc-034903), [TC-034936](#tc-034936), [TC-034758](#tc-034758), [TC-034969](#tc-034969), [TC-035029](#tc-035029), [TC-035038](#tc-035038), [TC-034856](#tc-034856), [TC-034857](#tc-034857), [TC-034759](#tc-034759) | `5560894163170977 / 0132` | [TD-TC-034903.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034903.step2.reversal.json#L14), [TD-TC-034903.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034903.step2.reversal.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5560894163170977=0132. No change in the test data. |
| Intended violation of a negative test (correct) | Step 2: same sequence number as the original - check failed | [TC-034903](#tc-034903), [TC-034936](#tc-034936), [TC-034758](#tc-034758), [TC-034969](#tc-034969) | `000002` | [TD-TC-034903.step2.reversal.json line 22](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034903.step2.reversal.json#L22) → `Standard Message Data Segment → SequenceNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `349031`). |
| Intended violation of a negative test (correct) | Approval Number is empty | [TC-034856](#tc-034856) | `(empty)` | [TD-TC-034856.json line 23](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034856.json#L23) → `Standard Message Data Segment → ApprovalNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `Populate Approval Number.`). |
| Intended violation of a negative test (correct) | Step 2: same terminal as the original - check failed | [TC-034759](#tc-034759) | `JX41894821002` | [TD-TC-034759.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034759.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `JX41894821001`). |

<a id="test-data"></a>

## Test data - actual and expected, per test case

For each test case: its findings (actual value, where it is, what it should be), the test data as delivered (click to expand) and the expected test data - the same file with every change; each changed line ends with a `//` comment naming the defect id. Values in `<...>` must come from the client, BUYPASS or the previous response.

<a id="tc-034903"></a>

### TC-034903 (BR57_TS5_TC10) - Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined

**Test name:** BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm). **What the test does:** step 1 sends `0073` (POS Purchase/Capture), expected Response Code `0`; step 2 sends `8073` (Purchase reversal), expected Response Code `1`.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 142](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L142) · **Every field against ATL105:** [Result_MD_Folder/TC-034903.md](Result_MD_Folder/TC-034903.md) · **Step-by-step guide:** [TC-034903-Manual-Validation.md](Manual%20Validation/TC-034903-Manual-Validation.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Prompt Code is not valid | Test data defect | `0073` | [TD-TC-034903.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034903.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '073' = see Appendix E. |
| D-09 | Prompt Code is not valid | Test data defect | `8073` | [TD-TC-034903.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034903.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '8' = Purchase reversal; Card Type '073' = see Appendix E. |
| D-16 | Card Discretionary Block Data is not valid | Test data defect | `0132` | [TD-TC-034903.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034903.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `CardDiscretionaryBlockData` = `3201` - the expiry as YYMM (the original's MMYY `0132` with month and year swapped), as every follow-on transaction sends it. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-034903.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034903.step1.purchase.json#L9), [TD-TC-034903.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034903.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5560894163170977` | [TD-TC-034903.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034903.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `0132` | [TD-TC-034903.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034903.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data | Awaiting client input / run-time value | `EEDBD5EA0982B9D829D43945698DBB9E1B07` | [TD-TC-034903.step1.purchase.json line 16](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034903.step1.purchase.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5560894163170977` | [TD-TC-034903.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034903.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `0132` | [TD-TC-034903.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034903.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| N-01 | Step 2: same sequence number as the original - check failed | Intended violation of a negative test (correct) | `000002` | [TD-TC-034903.step2.reversal.json line 22](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034903.step2.reversal.json#L22) → `Standard Message Data Segment → SequenceNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `349031`). |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5560894163170977 / 0132` | [TD-TC-034903.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034903.step2.reversal.json#L14), [TD-TC-034903.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034903.step2.reversal.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5560894163170977=0132. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-034903.step1.purchase.json (click to expand)</summary>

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
      "AccountNumber": "5560894163170977",
      "CardDiscretionaryBlockData": "0132",
      "EncryptedPINBlockData": "EEDBD5EA0982B9D829D43945698DBB9E1B07",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "349031",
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

<details open><summary>Test data - expected, step 1: TD-TC-034903.step1.purchase.json (changed lines end with //)</summary>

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
      "AccountNumber": "5560894163170977",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "0132",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "EEDBD5EA0982B9D829D43945698DBB9E1B07",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "349031",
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

<details><summary>Test data - actual, step 2: TD-TC-034903.step2.reversal.json (click to expand)</summary>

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
      "AccountNumber": "5560894163170977",
      "CardDiscretionaryBlockData": "0132",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",
      "ApprovalNumber": "U25MDJ",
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

<details open><summary>Test data - expected, step 2: TD-TC-034903.step2.reversal.json (changed lines end with //)</summary>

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
      "AccountNumber": "5560894163170977",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "3201",  // INFO: the wire message sends AccountNumber '=' this value: 5560894163170977=0132; D-16: expiry as YYMM - the original's MMYY 0132 with month and year swapped (follow-on transaction, Section 10.1.8.2); I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",  // N-01: different from step 1 ('349031') on purpose - the rule this negative test breaks; keep
      "ApprovalNumber": "U25MDJ",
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

<a id="tc-034936"></a>

### TC-034936 (BR57_TS6_TC10) - Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined

**Test name:** BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm). **What the test does:** step 1 sends `0073` (POS Purchase/Capture), expected Response Code `0`; step 2 sends `8073` (Purchase reversal), expected Response Code `1`.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 169](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L169) · **Every field against ATL105:** [Result_MD_Folder/TC-034936.md](Result_MD_Folder/TC-034936.md) · **Step-by-step guide:** [TC-034936-Manual-Validation.md](Manual%20Validation/TC-034936-Manual-Validation.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Prompt Code is not valid | Test data defect | `0073` | [TD-TC-034936.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034936.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '073' = see Appendix E. |
| D-09 | Prompt Code is not valid | Test data defect | `8073` | [TD-TC-034936.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034936.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '8' = Purchase reversal; Card Type '073' = see Appendix E. |
| D-16 | Card Discretionary Block Data is not valid | Test data defect | `0528` | [TD-TC-034936.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034936.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `CardDiscretionaryBlockData` = `2805` - the expiry as YYMM (the original's MMYY `0528` with month and year swapped), as every follow-on transaction sends it. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-034936.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034936.step1.purchase.json#L9), [TD-TC-034936.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034936.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5567910851719520` | [TD-TC-034936.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034936.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `0528` | [TD-TC-034936.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034936.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data | Awaiting client input / run-time value | `66A64E1DFDD3A6D1C0DB321C640BC533C900` | [TD-TC-034936.step1.purchase.json line 16](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034936.step1.purchase.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5567910851719520` | [TD-TC-034936.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034936.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `0528` | [TD-TC-034936.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034936.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| N-01 | Step 2: same sequence number as the original - check failed | Intended violation of a negative test (correct) | `000002` | [TD-TC-034936.step2.reversal.json line 22](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034936.step2.reversal.json#L22) → `Standard Message Data Segment → SequenceNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `349361`). |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5567910851719520 / 0528` | [TD-TC-034936.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034936.step2.reversal.json#L14), [TD-TC-034936.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034936.step2.reversal.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5567910851719520=0528. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-034936.step1.purchase.json (click to expand)</summary>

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
      "AccountNumber": "5567910851719520",
      "CardDiscretionaryBlockData": "0528",
      "EncryptedPINBlockData": "66A64E1DFDD3A6D1C0DB321C640BC533C900",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "349361",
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

<details open><summary>Test data - expected, step 1: TD-TC-034936.step1.purchase.json (changed lines end with //)</summary>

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
      "AccountNumber": "5567910851719520",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "0528",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "66A64E1DFDD3A6D1C0DB321C640BC533C900",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "349361",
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

<details><summary>Test data - actual, step 2: TD-TC-034936.step2.reversal.json (click to expand)</summary>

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
      "AccountNumber": "5567910851719520",
      "CardDiscretionaryBlockData": "0528",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",
      "ApprovalNumber": "86GSHH",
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

<details open><summary>Test data - expected, step 2: TD-TC-034936.step2.reversal.json (changed lines end with //)</summary>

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
      "AccountNumber": "5567910851719520",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "2805",  // INFO: the wire message sends AccountNumber '=' this value: 5567910851719520=0528; D-16: expiry as YYMM - the original's MMYY 0528 with month and year swapped (follow-on transaction, Section 10.1.8.2); I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",  // N-01: different from step 1 ('349361') on purpose - the rule this negative test breaks; keep
      "ApprovalNumber": "86GSHH",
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

<a id="tc-034758"></a>

### TC-034758 (BR57_TS1_TC16) - Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined

**Test name:** BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm). **What the test does:** step 1 sends `0073` (POS Purchase/Capture), expected Response Code `0`; step 2 sends `8073` (Purchase reversal), expected Response Code `1`.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 13](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L13) · **Every field against ATL105:** [Result_MD_Folder/TC-034758.md](Result_MD_Folder/TC-034758.md) · **Step-by-step guide:** [TC-034758-Manual-Validation.md](Manual%20Validation/TC-034758-Manual-Validation.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Prompt Code is not valid | Test data defect | `0073` | [TD-TC-034758.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034758.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '073' = see Appendix E. |
| D-09 | Prompt Code is not valid | Test data defect | `8073` | [TD-TC-034758.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034758.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '8' = Purchase reversal; Card Type '073' = see Appendix E. |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-034758.step1.purchase.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034758.step1.purchase.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=DE5028FE26168329, 9F36=776C, 9F37=29CF896F, 95=8000008000` | [TD-TC-034758.step1.purchase.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034758.step1.purchase.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-034758.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034758.step1.purchase.json#L9), [TD-TC-034758.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034758.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5532855966551494` | [TD-TC-034758.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034758.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `32042018854108683010` | [TD-TC-034758.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034758.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data | Awaiting client input / run-time value | `81826EEA02AB98664D877525232D745E7756` | [TD-TC-034758.step1.purchase.json line 16](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034758.step1.purchase.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5532855966551494` | [TD-TC-034758.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034758.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `3204` | [TD-TC-034758.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034758.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| N-01 | Step 2: same sequence number as the original - check failed | Intended violation of a negative test (correct) | `000002` | [TD-TC-034758.step2.reversal.json line 22](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034758.step2.reversal.json#L22) → `Standard Message Data Segment → SequenceNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `347581`). |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5532855966551494 / 3204` | [TD-TC-034758.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034758.step2.reversal.json#L14), [TD-TC-034758.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034758.step2.reversal.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5532855966551494=3204. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-034758.step1.purchase.json (click to expand)</summary>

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
      "AccountNumber": "5532855966551494",
      "CardDiscretionaryBlockData": "32042018854108683010",
      "EncryptedPINBlockData": "81826EEA02AB98664D877525232D745E7756",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "347581",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601119C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608DE5028FE261683299F2701809F3303E0F0C89F34035E03029F3501229F3602776C9F370429CF896F9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-034758.step1.purchase.json (changed lines end with //)</summary>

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
      "AccountNumber": "5532855966551494",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "32042018854108683010",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "81826EEA02AB98664D877525232D745E7756",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "347581",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601119C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608DE5028FE261683299F2701809F3303E0F0C89F34035E03029F3501229F3602776C9F370429CF896F9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-034758.step2.reversal.json (click to expand)</summary>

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
      "AccountNumber": "5532855966551494",
      "CardDiscretionaryBlockData": "3204",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",
      "ApprovalNumber": "U1ARXL",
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

<details open><summary>Test data - expected, step 2: TD-TC-034758.step2.reversal.json (changed lines end with //)</summary>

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
      "AccountNumber": "5532855966551494",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "3204",  // INFO: the wire message sends AccountNumber '=' this value: 5532855966551494=3204; I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",  // N-01: different from step 1 ('347581') on purpose - the rule this negative test breaks; keep
      "ApprovalNumber": "U1ARXL",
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

<a id="tc-034969"></a>

### TC-034969 (BR57_TS7_TC10) - Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined

**Test name:** BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm). **What the test does:** step 1 sends `0073` (POS Purchase/Capture), expected Response Code `0`; step 2 sends `8073` (Purchase reversal), expected Response Code `1`.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 196](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L196) · **Every field against ATL105:** [Result_MD_Folder/TC-034969.md](Result_MD_Folder/TC-034969.md) · **Step-by-step guide:** [TC-034969-Manual-Validation.md](Manual%20Validation/TC-034969-Manual-Validation.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Prompt Code is not valid | Test data defect | `0073` | [TD-TC-034969.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034969.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '073' = see Appendix E. |
| D-09 | The Credential on File indicators are missing | Test data defect | `tables sent: 005, 031, 030, 032, 049` | [TD-TC-034969.step1.purchase.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034969.step1.purchase.json#L27) → `Variable Information Data Segment` | Add Table 056 sub-table 09 (MasterCard MIT/CIT category). |
| D-09 | Prompt Code is not valid | Test data defect | `8073` | [TD-TC-034969.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034969.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '8' = Purchase reversal; Card Type '073' = see Appendix E. |
| D-16 | Card Discretionary Block Data is not valid | Test data defect | `0532` | [TD-TC-034969.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034969.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `CardDiscretionaryBlockData` = `3205` - the expiry as YYMM (the original's MMYY `0532` with month and year swapped), as every follow-on transaction sends it. |
| D-09 | The Credential on File indicators are missing | Test data defect | `tables sent: 005, 031, 030, 032, 049` | [TD-TC-034969.step2.reversal.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034969.step2.reversal.json#L27) → `Variable Information Data Segment` | Add Table 056 sub-table 09 (MasterCard MIT/CIT category). |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-034969.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034969.step1.purchase.json#L9), [TD-TC-034969.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034969.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5565112308292902` | [TD-TC-034969.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034969.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `0532` | [TD-TC-034969.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034969.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data | Awaiting client input / run-time value | `ABF84D31E0DE064005D7B707EC39299DB46F` | [TD-TC-034969.step1.purchase.json line 16](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034969.step1.purchase.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5565112308292902` | [TD-TC-034969.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034969.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `0532` | [TD-TC-034969.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034969.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| S-01 | Expiry format for stored credentials is not stated | To confirm with BUYPASS / SME | `0532` | Card Discretionary Block Data (entry mode 10 steps) | Confirm the expiry format for entry mode 10 with BUYPASS. |
| N-01 | Step 2: same sequence number as the original - check failed | Intended violation of a negative test (correct) | `000002` | [TD-TC-034969.step2.reversal.json line 22](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034969.step2.reversal.json#L22) → `Standard Message Data Segment → SequenceNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `349691`). |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5565112308292902 / 0532` | [TD-TC-034969.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034969.step2.reversal.json#L14), [TD-TC-034969.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034969.step2.reversal.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5565112308292902=0532. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-034969.step1.purchase.json (click to expand)</summary>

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
      "AccountNumber": "5565112308292902",
      "CardDiscretionaryBlockData": "0532",
      "EncryptedPINBlockData": "ABF84D31E0DE064005D7B707EC39299DB46F",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "349691",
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

<details open><summary>Test data - expected, step 1: TD-TC-034969.step1.purchase.json (changed lines end with //)</summary>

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
      "AccountNumber": "5565112308292902",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "0532",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "ABF84D31E0DE064005D7B707EC39299DB46F",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "349691",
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

<details><summary>Test data - actual, step 2: TD-TC-034969.step2.reversal.json (click to expand)</summary>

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
      "AccountNumber": "5565112308292902",
      "CardDiscretionaryBlockData": "0532",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",
      "ApprovalNumber": "E3SQNN",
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

<details open><summary>Test data - expected, step 2: TD-TC-034969.step2.reversal.json (changed lines end with //)</summary>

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
      "AccountNumber": "5565112308292902",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "3205",  // INFO: the wire message sends AccountNumber '=' this value: 5565112308292902=0532; D-16: expiry as YYMM - the original's MMYY 0532 with month and year swapped (follow-on transaction, Section 10.1.8.2); I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",  // N-01: different from step 1 ('349691') on purpose - the rule this negative test breaks; keep
      "ApprovalNumber": "E3SQNN",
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

<a id="tc-035029"></a>

### TC-035029 (BR57_TS9_TC6) - Running total / state: Merchandise Return -> Void of a Merchandise Return -> Totals Request

**Test name:** BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved. **What the test does:** step 1 sends `7073` (Merchandise return), expected Response Code 0/2; step 2 sends `U073` (Void of a Merchandise Return), expected Response Code 0/2; step 3 sends `` (?), expected Response Code 5/6/B/D/N/W.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 247](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L247) · **Every field against ATL105:** [Result_MD_Folder/TC-035029.md](Result_MD_Folder/TC-035029.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Prompt Code is not valid | Test data defect | `7073` | [TD-TC-035029.step1.return.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035029.step1.return.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '7' = Merchandise return; Card Type '073' = see Appendix E. |
| D-11 | Prompt Code is not valid | Test data defect | `U073` | [TD-TC-035029.step2.void-return.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035029.step2.void-return.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type 'U' = Void of a Merchandise Return; Card Type '073' = see Appendix E. |
| D-11 | Card Label (Totals) is not valid | Test data defect | `EF  ` | [TD-TC-035029.step3.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035029.step3.totals.json#L20) → `Totals Data Segment → CardLabel` | A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket. |
| D-01 | The totals do not match the transactions of the flow | Test data defect | `count 00001, amount 00000000, grand total 00000000` | [TD-TC-035029.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035029.step3.totals.json#L5) → `Totals Data Segment` | Leave out the EF bucket and send Grand Total 00000000 |
| C-04 | The test case does not state the expected Response Code | Test case issue to correct | `step 1 expected_response` = `null` | test case record [test_cases.jsonl line 247](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L247) → `step 1 expected_response` | State the expected Response Code for this transaction type (from BUYPASS or a reference run). |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-035029.step1.return.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035029.step1.return.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=2C687F9F0E9FA3CD, 9F36=8A6D, 9F37=D11751EC, 95=8000008000` | [TD-TC-035029.step1.return.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035029.step1.return.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-05 | The device version fields of the Totals Request are generated values | Awaiting client input / run-time value | `MB8ZPRF3, 1LY6M9R9, 5HQ72WYL` | [TD-TC-035029.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035029.step3.totals.json#L5) → `Totals Data Segment` | Use the versions of the certified device that runs the test. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-035029.step1.return.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035029.step1.return.json#L9), [TD-TC-035029.step2.void-return.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035029.step2.void-return.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5560995847582345` | [TD-TC-035029.step1.return.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035029.step1.return.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `31062013053716502010` | [TD-TC-035029.step1.return.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035029.step1.return.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data | Awaiting client input / run-time value | `DEFAD8B52CCD64B96E2F0096794A40880D6F` | [TD-TC-035029.step1.return.json line 16](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035029.step1.return.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5560995847582345` | [TD-TC-035029.step2.void-return.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035029.step2.void-return.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `3106` | [TD-TC-035029.step2.void-return.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035029.step2.void-return.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5560995847582345 / 3106` | [TD-TC-035029.step2.void-return.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035029.step2.void-return.json#L14), [TD-TC-035029.step2.void-return.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035029.step2.void-return.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5560995847582345=3106. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-035029.step1.return.json (click to expand)</summary>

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
      "AccountNumber": "5560995847582345",
      "CardDiscretionaryBlockData": "31062013053716502010",
      "EncryptedPINBlockData": "DEFAD8B52CCD64B96E2F0096794A40880D6F",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "350291",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601219C01209F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26082C687F9F0E9FA3CD9F2701809F3303E0F0C89F34035E03029F3501229F36028A6D9F3704D11751EC9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-035029.step1.return.json (changed lines end with //)</summary>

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
      "AccountNumber": "5560995847582345",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "31062013053716502010",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "DEFAD8B52CCD64B96E2F0096794A40880D6F",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "350291",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601219C01209F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26082C687F9F0E9FA3CD9F2701809F3303E0F0C89F34035E03029F3501229F36028A6D9F3704D11751EC9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-035029.step2.void-return.json (click to expand)</summary>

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
      "AccountNumber": "5560995847582345",
      "CardDiscretionaryBlockData": "3106",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "350291",
      "ApprovalNumber": "GTHH1G",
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

<details open><summary>Test data - expected, step 2: TD-TC-035029.step2.void-return.json (changed lines end with //)</summary>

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
      "AccountNumber": "5560995847582345",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "3106",  // INFO: the wire message sends AccountNumber '=' this value: 5560995847582345=3106; I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "350291",
      "ApprovalNumber": "GTHH1G",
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

<details><summary>Test data - actual, step 3: TD-TC-035029.step3.totals.json (click to expand)</summary>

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
      "HardwareVersion": "MB8ZPRF3",
      "SoftwareVersion": "1LY6M9R9",
      "FirmwareVersion": "5HQ72WYL",
      "SequenceNumber": "350292",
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

<details open><summary>Test data - expected, step 3: TD-TC-035029.step3.totals.json (changed lines end with //)</summary>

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
      "HardwareVersion": "MB8ZPRF3",
      "SoftwareVersion": "1LY6M9R9",
      "FirmwareVersion": "5HQ72WYL",
      "SequenceNumber": "350292",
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

<a id="tc-035038"></a>

### TC-035038 (BR57_TS10_TC6) - Running total / state: Merchandise Return -> Void of a Merchandise Return -> Totals Request

**Test name:** BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved. **What the test does:** step 1 sends `7073` (Merchandise return), expected Response Code 0/2; step 2 sends `U073` (Void of a Merchandise Return), expected Response Code 0/2; step 3 sends `` (?), expected Response Code 5/6/B/D/N/W.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 255](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L255) · **Every field against ATL105:** [Result_MD_Folder/TC-035038.md](Result_MD_Folder/TC-035038.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Prompt Code is not valid | Test data defect | `7073` | [TD-TC-035038.step1.return.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035038.step1.return.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '7' = Merchandise return; Card Type '073' = see Appendix E. |
| D-11 | Prompt Code is not valid | Test data defect | `U073` | [TD-TC-035038.step2.void-return.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035038.step2.void-return.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type 'U' = Void of a Merchandise Return; Card Type '073' = see Appendix E. |
| D-11 | Card Label (Totals) is not valid | Test data defect | `EF  ` | [TD-TC-035038.step3.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035038.step3.totals.json#L20) → `Totals Data Segment → CardLabel` | A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket. |
| D-01 | The totals do not match the transactions of the flow | Test data defect | `count 00001, amount 00000000, grand total 00000000` | [TD-TC-035038.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035038.step3.totals.json#L5) → `Totals Data Segment` | Leave out the EF bucket and send Grand Total 00000000 |
| C-04 | The test case does not state the expected Response Code | Test case issue to correct | `step 1 expected_response` = `null` | test case record [test_cases.jsonl line 255](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L255) → `step 1 expected_response` | State the expected Response Code for this transaction type (from BUYPASS or a reference run). |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-035038.step1.return.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035038.step1.return.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=E1C4C127A0B7225E, 9F36=3EF9, 9F37=5478258A, 95=8000008000` | [TD-TC-035038.step1.return.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035038.step1.return.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-04 | Contactless chip data reuses the contact tag set | Awaiting client input / run-time value | `22 tags, CVM 9F34 = 5E0302` | [TD-TC-035038.step1.return.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035038.step1.return.json#L54) → `EMV Request Data Segment → EMVChipData` | Confirm the contactless chip data with a MasterCard contactless (M/Chip) kernel trace. |
| I-05 | The device version fields of the Totals Request are generated values | Awaiting client input / run-time value | `LEATNZ7C, IOVIREA8, OTN8ZFHB` | [TD-TC-035038.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035038.step3.totals.json#L5) → `Totals Data Segment` | Use the versions of the certified device that runs the test. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-035038.step1.return.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035038.step1.return.json#L9), [TD-TC-035038.step2.void-return.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035038.step2.void-return.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5562878456379799` | [TD-TC-035038.step1.return.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035038.step1.return.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `32022019701649961110` | [TD-TC-035038.step1.return.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035038.step1.return.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data | Awaiting client input / run-time value | `834D65774ECF4130EE096AEE1CA2CB676559` | [TD-TC-035038.step1.return.json line 16](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035038.step1.return.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5562878456379799` | [TD-TC-035038.step2.void-return.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035038.step2.void-return.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `3202` | [TD-TC-035038.step2.void-return.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035038.step2.void-return.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5562878456379799 / 3202` | [TD-TC-035038.step2.void-return.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035038.step2.void-return.json#L14), [TD-TC-035038.step2.void-return.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035038.step2.void-return.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5562878456379799=3202. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-035038.step1.return.json (click to expand)</summary>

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
      "AccountNumber": "5562878456379799",
      "CardDiscretionaryBlockData": "32022019701649961110",
      "EncryptedPINBlockData": "834D65774ECF4130EE096AEE1CA2CB676559",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "350381",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601089C01209F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608E1C4C127A0B7225E9F2701809F3303E0F0C89F34035E03029F3501229F36023EF99F37045478258A9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-035038.step1.return.json (changed lines end with //)</summary>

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
      "AccountNumber": "5562878456379799",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "32022019701649961110",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "834D65774ECF4130EE096AEE1CA2CB676559",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "350381",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601089C01209F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608E1C4C127A0B7225E9F2701809F3303E0F0C89F34035E03029F3501229F36023EF99F37045478258A9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-035038.step2.void-return.json (click to expand)</summary>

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
      "AccountNumber": "5562878456379799",
      "CardDiscretionaryBlockData": "3202",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "350381",
      "ApprovalNumber": "GZHTUJ",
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

<details open><summary>Test data - expected, step 2: TD-TC-035038.step2.void-return.json (changed lines end with //)</summary>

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
      "AccountNumber": "5562878456379799",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "3202",  // INFO: the wire message sends AccountNumber '=' this value: 5562878456379799=3202; I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "350381",
      "ApprovalNumber": "GZHTUJ",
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

<details><summary>Test data - actual, step 3: TD-TC-035038.step3.totals.json (click to expand)</summary>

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
      "HardwareVersion": "LEATNZ7C",
      "SoftwareVersion": "IOVIREA8",
      "FirmwareVersion": "OTN8ZFHB",
      "SequenceNumber": "350382",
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

<details open><summary>Test data - expected, step 3: TD-TC-035038.step3.totals.json (changed lines end with //)</summary>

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
      "HardwareVersion": "LEATNZ7C",
      "SoftwareVersion": "IOVIREA8",
      "FirmwareVersion": "OTN8ZFHB",
      "SequenceNumber": "350382",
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

<a id="tc-034856"></a>

### TC-034856 (BR57_TS3_TC32) - Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 Walmart MDEX EBT card (transaction not supported) -> declined

**Test name:** BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm). **What the test does:** step 1 sends `C073` (Mail/Phone Reversal), expected Response Code `1`.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 103](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L103) · **Every field against ATL105:** [Result_MD_Folder/TC-034856.md](Result_MD_Folder/TC-034856.md) · **Step-by-step guide:** [TC-034856-Manual-Validation.md](Manual%20Validation/TC-034856-Manual-Validation.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Prompt Code is not valid | Test data defect | `C073` | [TD-TC-034856.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034856.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type 'C' = Mail/Phone Reversal; Card Type '073' = see Appendix E. |
| C-02 | The rule this negative test claims to break is not in ATL105 | Test case defect | `test_objective` = `Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 Walmart MDEX EBT card (transaction not supported) -> declined`; expected Response Code `1` | test case record [test_cases.jsonl line 103](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L103) → `test_objective` | Remove or rewrite the test around a rule ATL105 states. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-034856.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034856.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5569739635133106` | [TD-TC-034856.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034856.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `2707` | [TD-TC-034856.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034856.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| N-01 | Approval Number is empty | Intended violation of a negative test (correct) | `(empty)` | [TD-TC-034856.json line 23](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034856.json#L23) → `Standard Message Data Segment → ApprovalNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `Populate Approval Number.`). |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5569739635133106 / 2707` | [TD-TC-034856.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034856.json#L14), [TD-TC-034856.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034856.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5569739635133106=2707. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-034856.json (click to expand)</summary>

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
      "AccountNumber": "5569739635133106",
      "CardDiscretionaryBlockData": "2707",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "348561",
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

<details open><summary>Test data - expected, step 1: TD-TC-034856.json (changed lines end with //)</summary>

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
      "AccountNumber": "5569739635133106",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "2707",  // INFO: the wire message sends AccountNumber '=' this value: 5569739635133106=2707; I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "348561",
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

<a id="tc-035155"></a>

### TC-035155 (BR57_TS1_TC2) - EBT Data Segment (segment 103) omitted where p.407 requires it

**Test name:** BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture EBT Data Segment omitted where requires it → declined. **What the test does:** step 1 sends `0073` (POS Purchase/Capture), expected Response Code `1`.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 357](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L357) · **Every field against ATL105:** [Result_MD_Folder/TC-035155.md](Result_MD_Folder/TC-035155.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Prompt Code is not valid | Test data defect | `0073` | [TD-TC-035155.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035155.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '073' = see Appendix E. |
| C-02 | The rule this negative test claims to break is not in ATL105 | Test case defect | `test_objective` = `EBT Data Segment (segment 103) omitted where p.407 requires it`; expected Response Code `1`; `spec_basis[0]` = p.407: "001-61 Fleet Data Segment (No. 101) 001-381 Product Code Data Segment (No. 102) 001-3334 EBT Data Segment (No. 103)" | test case record [test_cases.jsonl line 357](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L357) → `test_objective` | Remove the test or rewrite it around a rule ATL105 states. |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-035155.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035155.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=CA746ABA8A85D7F6, 9F36=D3F4, 9F37=567FC51C, 95=8000008000` | [TD-TC-035155.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035155.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-035155.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035155.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5560967790153937` | [TD-TC-035155.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035155.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `29102011571905749010` | [TD-TC-035155.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035155.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data | Awaiting client input / run-time value | `9FC02F6BC94ECDE9031742FFB90AC30182AE` | [TD-TC-035155.json line 16](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035155.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |

<details><summary>Test data - actual, step 1: TD-TC-035155.json (click to expand)</summary>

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
      "AccountNumber": "5560967790153937",
      "CardDiscretionaryBlockData": "29102011571905749010",
      "EncryptedPINBlockData": "9FC02F6BC94ECDE9031742FFB90AC30182AE",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "351551",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601089C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608CA746ABA8A85D7F69F2701809F3303E0F0C89F34035E03029F3501229F3602D3F49F3704567FC51C9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-035155.json (changed lines end with //)</summary>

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
      "AccountNumber": "5560967790153937",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "29102011571905749010",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "9FC02F6BC94ECDE9031742FFB90AC30182AE",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "351551",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601089C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608CA746ABA8A85D7F69F2701809F3303E0F0C89F34035E03029F3501229F3602D3F49F3704567FC51C9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<a id="tc-034746"></a>

### TC-034746 (BR57_TS1_TC4) - Happy path: Purchase/Capture approved

**Test name:** BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved. **What the test does:** step 1 sends `0073` (POS Purchase/Capture), expected Response Code `0`.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 1](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L1) · **Every field against ATL105:** [Result_MD_Folder/TC-034746.md](Result_MD_Folder/TC-034746.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Prompt Code is not valid | Test data defect | `0073` | [TD-TC-034746.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034746.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '073' = see Appendix E. |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-034746.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034746.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=91ACE7DF3C4FCF1E, 9F36=A8E4, 9F37=35AC78AE, 95=8000008000` | [TD-TC-034746.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034746.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-034746.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034746.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5560851509802820` | [TD-TC-034746.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034746.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `32052015195894249610` | [TD-TC-034746.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034746.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data | Awaiting client input / run-time value | `C43529A9F70F3F2488C2F33776C5457A9C2D` | [TD-TC-034746.json line 16](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034746.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |

<details><summary>Test data - actual, step 1: TD-TC-034746.json (click to expand)</summary>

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
      "AccountNumber": "5560851509802820",
      "CardDiscretionaryBlockData": "32052015195894249610",
      "EncryptedPINBlockData": "C43529A9F70F3F2488C2F33776C5457A9C2D",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "347461",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601029C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260891ACE7DF3C4FCF1E9F2701809F3303E0F0C89F34035E03029F3501229F3602A8E49F370435AC78AE9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-034746.json (changed lines end with //)</summary>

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
      "AccountNumber": "5560851509802820",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "32052015195894249610",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "C43529A9F70F3F2488C2F33776C5457A9C2D",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "347461",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601029C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260891ACE7DF3C4FCF1E9F2701809F3303E0F0C89F34035E03029F3501229F3602A8E49F370435AC78AE9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<a id="tc-034774"></a>

### TC-034774 (BR57_TS1_TC32) - Running total / state: Purchase/Capture approved -> Totals Request

**Test name:** BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals include it) → approved. **What the test does:** step 1 sends `0073` (POS Purchase/Capture), expected Response Code `0`; step 2 sends `` (?), expected Response Code 5/6/B/D/N/W.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 29](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L29) · **Every field against ATL105:** [Result_MD_Folder/TC-034774.md](Result_MD_Folder/TC-034774.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Prompt Code is not valid | Test data defect | `0073` | [TD-TC-034774.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034774.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '073' = see Appendix E. |
| D-11 | Card Label (Totals) is not valid | Test data defect | `EF  ` | [TD-TC-034774.step2.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034774.step2.totals.json#L20) → `Totals Data Segment → CardLabel` | A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket. |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-034774.step1.purchase.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034774.step1.purchase.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=84BF78C846D92727, 9F36=3266, 9F37=57F739B7, 95=8000008000` | [TD-TC-034774.step1.purchase.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034774.step1.purchase.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-05 | The device version fields of the Totals Request are generated values | Awaiting client input / run-time value | `RZW3RVPG, XCCDKAZD, QD00PN6O` | [TD-TC-034774.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034774.step2.totals.json#L5) → `Totals Data Segment` | Use the versions of the certified device that runs the test. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-034774.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034774.step1.purchase.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5561839092958496` | [TD-TC-034774.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034774.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `28082012852190531410` | [TD-TC-034774.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034774.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data | Awaiting client input / run-time value | `0EC2DE4751CAE48E53169F304CDABC82AE5B` | [TD-TC-034774.step1.purchase.json line 16](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034774.step1.purchase.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |

<details><summary>Test data - actual, step 1: TD-TC-034774.step1.purchase.json (click to expand)</summary>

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
      "AccountNumber": "5561839092958496",
      "CardDiscretionaryBlockData": "28082012852190531410",
      "EncryptedPINBlockData": "0EC2DE4751CAE48E53169F304CDABC82AE5B",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "347741",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601069C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260884BF78C846D927279F2701809F3303E0F0C89F34035E03029F3501229F360232669F370457F739B79F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-034774.step1.purchase.json (changed lines end with //)</summary>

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
      "AccountNumber": "5561839092958496",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "28082012852190531410",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "0EC2DE4751CAE48E53169F304CDABC82AE5B",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "347741",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601069C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260884BF78C846D927279F2701809F3303E0F0C89F34035E03029F3501229F360232669F370457F739B79F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-034774.step2.totals.json (click to expand)</summary>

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
      "HardwareVersion": "RZW3RVPG",
      "SoftwareVersion": "XCCDKAZD",
      "FirmwareVersion": "QD00PN6O",
      "SequenceNumber": "347742",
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

<details open><summary>Test data - expected, step 2: TD-TC-034774.step2.totals.json (changed lines end with //)</summary>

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
      "HardwareVersion": "RZW3RVPG",
      "SoftwareVersion": "XCCDKAZD",
      "FirmwareVersion": "QD00PN6O",
      "SequenceNumber": "347742",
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

<a id="tc-034857"></a>

### TC-034857 (BR57_TS3_TC33) - Happy path: Cancellation as described on p.85 (support to confirm)

**Test name:** BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → approved. **What the test does:** step 1 sends `S073` (Cancellation), expected Response Code 0/2.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 104](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L104) · **Every field against ATL105:** [Result_MD_Folder/TC-034857.md](Result_MD_Folder/TC-034857.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Prompt Code is not valid | Test data defect | `S073` | [TD-TC-034857.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034857.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type 'S' = Cancellation; Card Type '073' = see Appendix E. |
| D-11 | Approval Number is empty | Test data defect | `(empty)` | [TD-TC-034857.json line 23](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034857.json#L23) → `Standard Message Data Segment → ApprovalNumber` | Populate Approval Number. |
| C-04 | The test case accepts several Response Codes instead of one | Test case issue to correct | `expected_response.response_code (step 1)` = `null` | test case record [test_cases.jsonl line 104](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L104) → `expected_response.response_code (step 1)` | State the one expected Response Code for this transaction type (from BUYPASS or a reference run). |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-034857.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034857.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5532497986268542` | [TD-TC-034857.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034857.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `3003` | [TD-TC-034857.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034857.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5532497986268542 / 3003` | [TD-TC-034857.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034857.json#L14), [TD-TC-034857.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034857.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5532497986268542=3003. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-034857.json (click to expand)</summary>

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
      "AccountNumber": "5532497986268542",
      "CardDiscretionaryBlockData": "3003",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "348571",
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

<details open><summary>Test data - expected, step 1: TD-TC-034857.json (changed lines end with //)</summary>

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
      "AccountNumber": "5532497986268542",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "3003",  // INFO: the wire message sends AccountNumber '=' this value: 5532497986268542=3003; I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "348571",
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

<a id="tc-034958"></a>

### TC-034958 (BR57_TS7_TC1) - Happy path: Purchase/Capture approved

**Test name:** BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Credential on File Purchase/Capture → approved. **What the test does:** step 1 sends `0073` (POS Purchase/Capture), expected Response Code `0`.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 187](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L187) · **Every field against ATL105:** [Result_MD_Folder/TC-034958.md](Result_MD_Folder/TC-034958.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Prompt Code is not valid | Test data defect | `0073` | [TD-TC-034958.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034958.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '073' = see Appendix E. |
| D-11 | The Credential on File indicators are missing | Test data defect | `tables sent: 005, 031, 030, 032, 049` | [TD-TC-034958.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034958.json#L27) → `Variable Information Data Segment` | Add Table 056 sub-table 09 (MasterCard MIT/CIT category). |
| Q-03 | The quote cited for p.153 is not word-for-word in ATL105 | Citation issue | `spec_basis[7]` = `p.153: "stored credential POS Entry Mode value of '10'"` | test case record [test_cases.jsonl line 187](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L187) → `spec_basis[7]` | Quote the text exactly as it appears on the page. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-034958.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034958.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5563112203407375` | [TD-TC-034958.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034958.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `1129` | [TD-TC-034958.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034958.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data | Awaiting client input / run-time value | `A3763142948E730DCD7DF8ED656F05F202C1` | [TD-TC-034958.json line 16](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034958.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| S-01 | Expiry format for stored credentials is not stated | To confirm with BUYPASS / SME | `1129` | Card Discretionary Block Data (entry mode 10 steps) | Confirm the expiry format for entry mode 10 with BUYPASS. |

<details><summary>Test data - actual, step 1: TD-TC-034958.json (click to expand)</summary>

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
      "AccountNumber": "5563112203407375",
      "CardDiscretionaryBlockData": "1129",
      "EncryptedPINBlockData": "A3763142948E730DCD7DF8ED656F05F202C1",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "349581",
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

<details open><summary>Test data - expected, step 1: TD-TC-034958.json (changed lines end with //)</summary>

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
      "AccountNumber": "5563112203407375",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "1129",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "A3763142948E730DCD7DF8ED656F05F202C1",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "349581",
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

<a id="tc-034759"></a>

### TC-034759 (BR57_TS1_TC17) - Single rule broken: Purchase/Capture -> Purchase Reversal with Terminal Identifier not matching the original -> declined

**Test name:** BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm). **What the test does:** step 1 sends `0073` (POS Purchase/Capture), expected Response Code `0`; step 2 sends `8073` (Purchase reversal), expected Response Code `1`.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 14](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L14) · **Every field against ATL105:** [Result_MD_Folder/TC-034759.md](Result_MD_Folder/TC-034759.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Prompt Code is not valid | Test data defect | `0073` | [TD-TC-034759.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034759.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '073' = see Appendix E. |
| D-09 | Prompt Code is not valid | Test data defect | `8073` | [TD-TC-034759.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034759.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '8' = Purchase reversal; Card Type '073' = see Appendix E. |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-034759.step1.purchase.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034759.step1.purchase.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=51A9F40E3F44C285, 9F36=4256, 9F37=CF967612, 95=8000008000` | [TD-TC-034759.step1.purchase.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034759.step1.purchase.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-034759.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034759.step1.purchase.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5569916128199923` | [TD-TC-034759.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034759.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `31032013195854184410` | [TD-TC-034759.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034759.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data | Awaiting client input / run-time value | `2F4F60F114EF904CA6EB3932D59E423A1844` | [TD-TC-034759.step1.purchase.json line 16](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034759.step1.purchase.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5569916128199923` | [TD-TC-034759.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034759.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `3103` | [TD-TC-034759.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034759.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| C-07 | The 'different terminal' is a generated value not set up at BUYPASS | To confirm with BUYPASS / SME | `JX41894821002` | [TD-TC-034759.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034759.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Use a second real terminal of the same merchant. |
| N-01 | Step 2: same terminal as the original - check failed | Intended violation of a negative test (correct) | `JX41894821002` | [TD-TC-034759.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034759.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `JX41894821001`). |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5569916128199923 / 3103` | [TD-TC-034759.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034759.step2.reversal.json#L14), [TD-TC-034759.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034759.step2.reversal.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5569916128199923=3103. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-034759.step1.purchase.json (click to expand)</summary>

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
      "AccountNumber": "5569916128199923",
      "CardDiscretionaryBlockData": "31032013195854184410",
      "EncryptedPINBlockData": "2F4F60F114EF904CA6EB3932D59E423A1844",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "347591",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601139C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260851A9F40E3F44C2859F2701809F3303E0F0C89F34035E03029F3501229F360242569F3704CF9676129F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-034759.step1.purchase.json (changed lines end with //)</summary>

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
      "AccountNumber": "5569916128199923",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "31032013195854184410",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "2F4F60F114EF904CA6EB3932D59E423A1844",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "347591",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601139C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260851A9F40E3F44C2859F2701809F3303E0F0C89F34035E03029F3501229F360242569F3704CF9676129F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-034759.step2.reversal.json (click to expand)</summary>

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
      "AccountNumber": "5569916128199923",
      "CardDiscretionaryBlockData": "3103",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "347591",
      "ApprovalNumber": "P12XKA",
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

<details open><summary>Test data - expected, step 2: TD-TC-034759.step2.reversal.json (changed lines end with //)</summary>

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
      "AccountNumber": "5569916128199923",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "3103",  // INFO: the wire message sends AccountNumber '=' this value: 5569916128199923=3103; I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "347591",
      "ApprovalNumber": "P12XKA",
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

<a id="tc-035030"></a>

### TC-035030 (BR57_TS9_TC7) - Running total / state: Merchandise Return approved -> Totals Request

**Test name:** BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved. **What the test does:** step 1 sends `7073` (Merchandise return), expected Response Code 0/2; step 2 sends `` (?), expected Response Code 5/6/B/D/N/W.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 248](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L248) · **Every field against ATL105:** [Result_MD_Folder/TC-035030.md](Result_MD_Folder/TC-035030.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Prompt Code is not valid | Test data defect | `7073` | [TD-TC-035030.step1.return.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035030.step1.return.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '7' = Merchandise return; Card Type '073' = see Appendix E. |
| D-11 | Card Label (Totals) is not valid | Test data defect | `EF  ` | [TD-TC-035030.step2.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035030.step2.totals.json#L20) → `Totals Data Segment → CardLabel` | A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket. |
| C-04 | The test case does not state the expected Response Code | Test case issue to correct | `step 1 expected_response` = `null` | test case record [test_cases.jsonl line 248](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L248) → `step 1 expected_response` | State the expected Response Code for this transaction type (from BUYPASS or a reference run). |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-035030.step1.return.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035030.step1.return.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=C2CA6C491FA3B6BE, 9F36=E97D, 9F37=9F6EE926, 95=8000008000` | [TD-TC-035030.step1.return.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035030.step1.return.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-05 | The device version fields of the Totals Request are generated values | Awaiting client input / run-time value | `BX88WCBH, TFVO8CYV, X5QW11BP` | [TD-TC-035030.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035030.step2.totals.json#L5) → `Totals Data Segment` | Use the versions of the certified device that runs the test. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-035030.step1.return.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035030.step1.return.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5568603404461414` | [TD-TC-035030.step1.return.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035030.step1.return.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `30072010483678804110` | [TD-TC-035030.step1.return.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035030.step1.return.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data | Awaiting client input / run-time value | `1BF662FFCFF9742E184C47D8F47CAE8EDB21` | [TD-TC-035030.step1.return.json line 16](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035030.step1.return.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| S-06 | The totals do not match the transactions of the flow | To confirm with BUYPASS / SME | `count 00001, amount 00000000, grand total 00000000` | [TD-TC-035030.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035030.step2.totals.json#L5) → `Totals Data Segment` | Confirm with BUYPASS how a negative net amount is reported in the Totals Request. |

<details><summary>Test data - actual, step 1: TD-TC-035030.step1.return.json (click to expand)</summary>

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
      "AccountNumber": "5568603404461414",
      "CardDiscretionaryBlockData": "30072010483678804110",
      "EncryptedPINBlockData": "1BF662FFCFF9742E184C47D8F47CAE8EDB21",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "350301",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601269C01209F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608C2CA6C491FA3B6BE9F2701809F3303E0F0C89F34035E03029F3501229F3602E97D9F37049F6EE9269F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-035030.step1.return.json (changed lines end with //)</summary>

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
      "AccountNumber": "5568603404461414",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "30072010483678804110",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "1BF662FFCFF9742E184C47D8F47CAE8EDB21",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "350301",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601269C01209F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608C2CA6C491FA3B6BE9F2701809F3303E0F0C89F34035E03029F3501229F3602E97D9F37049F6EE9269F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-035030.step2.totals.json (click to expand)</summary>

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
      "HardwareVersion": "BX88WCBH",
      "SoftwareVersion": "TFVO8CYV",
      "FirmwareVersion": "X5QW11BP",
      "SequenceNumber": "350302",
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

<details open><summary>Test data - expected, step 2: TD-TC-035030.step2.totals.json (changed lines end with //)</summary>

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
      "HardwareVersion": "BX88WCBH",
      "SoftwareVersion": "TFVO8CYV",
      "FirmwareVersion": "X5QW11BP",
      "SequenceNumber": "350302",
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

1. **Follow-on steps send the keyed card's expiry as MMYY instead of YYMM** - open [TC-034903](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L142) and read the test name and objective, then open [TD-TC-034903.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034903.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData`: actual `0132`; expected: `CardDiscretionaryBlockData` = `3201` - the expiry as YYMM (the original's MMYY `0132` with month and year swapped), as every follow-on transaction sends it.
2. **Other negative tests that break a second rule besides the one under test** - open [TC-034903](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L142) and read the test name and objective, then open [TD-TC-034903.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034903.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode`: actual `0073`; expected: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '073' = see Appendix E.
3. **Totals Request does not match the transactions of the flow** - open [TC-035029](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L247) and read the test name and objective, then open [TD-TC-035029.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035029.step3.totals.json#L5) → `Totals Data Segment`: actual `count 00001, amount 00000000, grand total 00000000`; expected: Leave out the EF bucket and send Grand Total 00000000
4. **Negative tests whose premise is not in ATL105 - the expected decline is not justified** - open [TC-034856](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L103) and read the test name and objective, then open test case record [test_cases.jsonl line 103](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L103) → `test_objective`: actual `test_objective` = `Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 Walmart MDEX EBT card (transaction not supported) -> declined`; expected Response Code `1`; expected: Remove or rewrite the test around a rule ATL105 states.
5. **The Terminal Identifier is a generated placeholder, yet the test cases are marked ready** - open [TC-034903](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L142) and read the test name and objective, then open [TD-TC-034903.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034903.step1.purchase.json#L9), [TD-TC-034903.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034903.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier`: actual `JX41894821001`; expected: Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier.
6. **Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)** - open [TC-035029](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L247) and read the test name and objective, then open [TD-TC-035029.step1.return.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035029.step1.return.json#L10) → `Standard Message Data Segment → PromptCode`: actual `7073`; expected: A value that meets: Transaction Type '7' = Merchandise return; Card Type '073' = see Appendix E.
7. **'Different terminal' negative tests use a terminal BUYPASS does not know** - open [TC-034759](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L14) and read the test name and objective, then open [TD-TC-034759.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034759.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier`: actual `JX41894821002`; expected: Use a second real terminal of the same merchant.
8. **EMV chip data is generated, not captured from a card or simulator** - open [TC-034758](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L13) and read the test name and objective, then open [TD-TC-034758.step1.purchase.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034758.step1.purchase.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum`: actual `2012091700000100000102171`; expected: Confirm the checksum of the host's current CA Public Key file before execution.
9. **Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value)** - open [TC-034903](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L142) and read the test name and objective, then open [TD-TC-034903.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034903.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber`: actual `5560894163170977`; expected: Client to supply the value; recalculate the segment length when it is filled in.
10. **Expiry format for stored credentials (entry mode 10) not stated** - open [TC-034969](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L196) and read the test name and objective, then open Card Discretionary Block Data (entry mode 10 steps): actual `0532`; expected: Confirm the expiry format for entry mode 10 with BUYPASS.
11. **Expected Response Code not stated for a step, or several codes accepted** - open [TC-035029](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L247) and read the test name and objective, then open test case record [test_cases.jsonl line 247](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L247) → `step 1 expected_response`: actual `step 1 expected_response` = `null`; expected: State the expected Response Code for this transaction type (from BUYPASS or a reference run).
12. **Totals Request device versions are generated placeholders** - open [TC-035029](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L247) and read the test name and objective, then open [TD-TC-035029.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035029.step3.totals.json#L5) → `Totals Data Segment`: actual `MB8ZPRF3, 1LY6M9R9, 5HQ72WYL`; expected: Use the versions of the certified device that runs the test.
13. **Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts** - open [TC-035030](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L248) and read the test name and objective, then open [TD-TC-035030.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035030.step2.totals.json#L5) → `Totals Data Segment`: actual `count 00001, amount 00000000, grand total 00000000`; expected: Confirm with BUYPASS how a negative net amount is reported in the Totals Request.
14. **ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context** - open [TC-034958](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L187) and read the test name and objective, then open test case record [test_cases.jsonl line 187](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl#L187) → `spec_basis[7]`: actual `spec_basis[7]` = `p.153: "stored credential POS Entry Mode value of '10'"`; expected: Quote the text exactly as it appears on the page.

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
Run key `walmart_mdex_ebt:main:20261130-172642-da3b0b` - 28 result(s) recorded by the AI / SME review between 2026-11-30T18:11 and 2026-11-30T18:25: NEEDS_SME 13 · REJECTED 7 · COMPLIANT 5 · CONFIRMED 3. Every rule id and quote was checked against the ATL105 v2026-5 compendium when it was recorded (`add-finding` refuses anything else); corrected results are replaced by their correction.

| # | Result id | Verdict | Test case | Defect id | Field | Observed | Expected | Compendium basis | Confidence | Rationale | By |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | `13c118a0` | **COMPLIANT** | TC-034746 | NONE | Segment 111 -> Table 082 | `Table 082 (absent)` | Table 082 on Incremental Authorization transaction types | CODE-RULE-063 | high | Worklist main A1: Opened TD-TC-034746.json and its sidecar. The test case is a Purchase/Capture approved (BR57_TS1_TC4), not an Incremental Authorization series, so the rule's Table 082 expectation does not apply to this request. | copilot |
| 2 | `882462a7` | **COMPLIANT** | TC-034746 | NONE | Segments 102/111 -> non-fuel product measurement | `No Segment 102 or Table 078` | Apply when non-fuel product data is carried | ELEM-B-RULE-140 | high | Worklist main A2: Opened TD-TC-034746.json and its sidecar. The request has no product-code segment or Table 078; compliance is limited to the absence of this conditional payload - no fleet product payload was validated. | copilot |
| 3 | `3de86440` | **COMPLIANT** | TC-034764 | NONE | Segment 111 -> Table 082 | `Present, length 004, value 4652` | Table 082 with a 4-character Terminal Transaction Number | VARINFO-RULE-195 | high | Worklist main A3: Opened TD-TC-034764.json and its sidecar. The 'Decision table: Purchase/Capture with incremental = original' (BR57_TS1_TC22) request sends Table 082 with length 004 (4652, an awaited client value). The mandate is for Discover only; the Walmart MDEX EBT request carries the table in  | copilot |
| 4 | `69f3980a` | **NEEDS_SME** | TC-034764 | NONE | Segment 111 -> Table 082 | `4652; awaiting_client_value` | Unique TTN per open original IA; retained across its series | VARINFO-RULE-196 | medium | Worklist main A4: Opened TD-TC-034764.json and its sidecar, which explicitly awaits a unique client/simulator transaction ID for Table 082. A single original request with a provisional value cannot establish terminal-wide uniqueness or retention across subsequent transactions of the series. | copilot |
| 5 | `c8fcdd4d` | **COMPLIANT** | TC-034764 | NONE | Segment 111 -> Table 082 | `Present, length 004, value 4652` | Table 082 may be sent; the optionality statement covers Visa / MasterCard / Amex | VARINFO-RULE-197 | high | Worklist main A5: Opened TD-TC-034764.json and its sidecar. The rule makes Table 082 optional for Visa, MasterCard and Amex; the Walmart MDEX EBT request sends it anyway, so its presence cannot break the rule. | copilot |
| 6 | `16e2719f` | **COMPLIANT** | TC-034858 | NONE | Segment 111 -> Table 032 | `08001I` | Do not send or interpret sub-table 11 as a refund authorization indicator | VARINFO-RULE-167 | high | Worklist main A6: Opened TD-TC-034858.json and its sidecar; Table 032 carries sub-table(s) 08, not the reserved sub-table 11. | copilot |
| 7 | `9781730a` | **NEEDS_SME** | TC-034958 | NONE | Request I-049/18; response K-034 | `I-049=021C; gating sub-table 18 absent; no captured response` | Check a returned Table 034 against its request gate | ADDINFO-RULE-046 | medium | Worklist main A7: Opened TD-TC-034958.json and its sidecar. The request lacks Table 049 sub-table 18, but no actual Segment 112 response is supplied; the response table's presence, value and length cannot be certified from a request. | copilot |
| 8 | `301428f7` | **NEEDS_SME** | TC-034958 | NONE | Request I-049/22; response K-038 | `I-049=021C; gating sub-table 22 absent; no captured response` | Check a returned Table 038 against its request gate | ADDINFO-RULE-051 | medium | Worklist main A8: Opened TD-TC-034958.json and its sidecar. The request lacks Table 049 sub-table 22, but no actual Segment 112 response is supplied; the response table's presence, value and length cannot be certified from a request. | copilot |
| 9 | `61c7022e` | **NEEDS_SME** | TC-034958 | NONE | Request I-049/26; response K-039 | `I-049=021C; gating sub-table 26 absent; no captured response` | Check a returned Table 039 against its request gate | ADDINFO-RULE-058 | medium | Worklist main A9: Opened TD-TC-034958.json and its sidecar. The request lacks Table 049 sub-table 26, but no actual Segment 112 response is supplied; the response table's presence, value and length cannot be certified from a request. | copilot |
| 10 | `78f23713` | **NEEDS_SME** | TC-034958 | NONE | Request I-049/25; response K-044 | `I-049=021C; gating sub-table 25 absent; no captured response` | Check a returned Table 044 against its request gate | ADDINFO-RULE-060 | medium | Worklist main A10: Opened TD-TC-034958.json and its sidecar. The request lacks Table 049 sub-table 25, but no actual Segment 112 response is supplied; the response table's presence, value and length cannot be certified from a request. | copilot |
| 11 | `f7572626` | **NEEDS_SME** | TC-034958 | NONE | Request I-049/27; response K-045 | `I-049=021C; gating sub-table 27 absent; no captured response` | Check a returned Table 045 against its request gate | ADDINFO-RULE-061 | medium | Worklist main A11: Opened TD-TC-034958.json and its sidecar. The request lacks Table 049 sub-table 27, but no actual Segment 112 response is supplied; the response table's presence, value and length cannot be certified from a request. | copilot |
| 12 | `2e0620b9` | **NEEDS_SME** | TC-034958 | NONE | Request I-049/28; response K-046 | `I-049=021C; gating sub-table 28 absent; no captured response` | Check a returned Table 046 against its request gate | ADDINFO-RULE-062 | medium | Worklist main A12: Opened TD-TC-034958.json and its sidecar. The request lacks Table 049 sub-table 28, but no actual Segment 112 response is supplied; the response table's presence, value and length cannot be certified from a request. | copilot |
| 13 | `c2f53e5a` | **NEEDS_SME** | TC-034958 | NONE | Request I-049/30; response K-047 | `I-049=021C; gating sub-table 30 absent; no captured response` | Check a returned Table 047 against its request gate | ADDINFO-RULE-063 | medium | Worklist main A13: Opened TD-TC-034958.json and its sidecar. The request lacks Table 049 sub-table 30, but no actual Segment 112 response is supplied; the response table's presence, value and length cannot be certified from a request. | copilot |
| 14 | `b490e555` | **NEEDS_SME** | TC-034903 | D-16 (FIELD_12) | Step 2 Segment 100 -> CardDiscretionaryBlockData | `0132 (step 1 keyed MMYY 0132; Table 005=011)` | BUYPASS-confirmed follow-on card data format for Walmart MDEX EBT (if YYMM as for credit, debit and stored value: 3201) | - | medium | Worklist main C1: Opened TD-TC-034903.step1.purchase.json and TD-TC-034903.step2.reversal.json (line 15) with their sidecars. Step 2 is a follow-on of the keyed step 1 (expiry MMYY 0132) and repeats 0132, which read in the storage format YYMM is month 32 - not a valid month. ATL105 states the YYMM f | copilot |
| 15 | `fe62a650` | **REJECTED** | TC-034758 | D-09 (FIELD_78) | Segment 100 -> PromptCode -> CardType | `0073 (card type 073)` | An Appendix E-2b financial card type of the EBT family (073 is listed as '073 EBT food stamps EBT'); not 020 Credit | - | high | Worklist main C2: Opened TD-TC-034758.step1.purchase.json. The validator expects card type 020 (Credit) on every request, but this is a Walmart MDEX EBT test and Appendix E-2b lists 073 as a financial Prompt Code card type of the EBT family; the 'not 020' finding is a framework false positive for th | copilot |
| 16 | `18245dce` | **CONFIRMED** | TC-035029 | D-01 (TOTALS_FLOW_MISMATCH) | Step 3 Segment 105 -> totals | `EF count 00001, amount 00000000, grand total 00000000` | Either no bucket (the void cancels the return) or the return's own effect - never count 1 with amount 0 | CODE-RULE-052 | medium | Worklist main C3: Opened all 3 requests and sidecars: a Merchandise Return of 1500 (count +1, amount -1500) and its Void of a Merchandise Return. Section 9.2 does not state the void's bucket effect (the sidecar says so too), but neither reading - the void cancels the return (no bucket) or leaves it  | copilot |
| 17 | `c9d31ae0` | **REJECTED** | TC-034856 | C-02 (X_NEG_PREMISE) | Test objective (negative premise) | `Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 Walmart MDEX EBT card (transaction not supported) -> de` | Keep the negative test: Mail/Phone Reversal is not a supported EBT transaction | - | high | Worklist main C4: Opened TD-TC-034856.json. The validator checks the premise against the credit card list of Section 10.1.2, but this is a test of Walmart MDEX EBT: the EBT list of supported transactions does not include Mail/Phone Reversal, so the negative premise is grounded. | copilot |
| 18 | `d851880a` | **REJECTED** | TC-034746 | D-11 (FIELD_78) | Segment 100 -> PromptCode -> CardType | `0073 (card type 073)` | An Appendix E-2b financial card type of the EBT family (073 is listed as '073 EBT food stamps EBT'); not 020 Credit | - | high | Worklist main C5: Opened TD-TC-034746.json. The validator expects card type 020 (Credit) on every request, but this is a Walmart MDEX EBT test and Appendix E-2b lists 073 as a financial Prompt Code card type of the EBT family; the 'not 020' finding is a framework false positive for this network. Whe | copilot |
| 19 | `3148ecad` | **REJECTED** | TC-034759 | C-07 (X_NEG_RANDOM_TERMINAL) | Step 2 Segment 100 -> TerminalIdentifier | `JX41894821002 (step 1 JX41894821001)` | A second terminal assigned and set up by BUYPASS for execution | - | high | Worklist main C6: Opened TD-TC-034759.step1.purchase.json, TD-TC-034759.step2.reversal.json and their sidecars. The different-terminal step deliberately uses a second generated Terminal Identifier (JX41894821002); the recorded BA/dev decision for C-07 classes this generated terminal as an environmen | copilot |
| 20 | `ca13328a` | **NEEDS_SME** | TC-034857 | C-04 (EXPECTED_RESPONSE_OPEN) | Expected Response Code | `any of 0, 2` | An operation-specific Response Code oracle | - | medium | Worklist main C7: Opened the test case definition, its request(s) and sidecar(s); the definition accepts several Response Codes (any of 0, 2) instead of one. Keep the unresolved oracle for the SME rather than assert a code not supplied by verified evidence. Files opened: TD-TC-034857.json. | copilot |
| 21 | `cf8abeec` | **NEEDS_SME** | TC-034958 | S-01 (COF_EXPIRY_FORMAT) | Segment 100 -> CardDiscretionaryBlockData | `1129` | Clarify the expiry format for stored credentials | ELEM-A-RULE-036 | medium | Worklist main C8: Opened TD-TC-034958.json. The opened request uses stored-credential entry mode 10, not manual entry. The cited MMYY rule is conditional on manually keyed cards and cannot decide the stored-credential layout. | copilot |
| 22 | `c5cc46b9` | **NEEDS_SME** | TC-035030 | S-06 (TOTALS_NEGATIVE_NET) | Segment 105 -> totals | `count 00001, amount 00000000, grand total 00000000` | BUYPASS-confirmed encoding of a negative amount after the return | CODE-RULE-052 | medium | Worklist main C9: Opened both requests and sidecars. The return reduces the dollar total, but no signed representation of a negative amount is established and the sidecar awaits the device totals. Files opened: TD-TC-035030.step1.return.json, TD-TC-035030.step2.totals.json. | copilot |
| 23 | `b85c5bfa` | **CONFIRMED** | TC-034746 | I-12 (KB_DECLARED_STAND_IN) | Standard Message Data Segment -> AccountNumber | `5560851509802820` | Replace with the client value declared by the matching sidecar | - | high | Worklist main E1: Opened TD-TC-034746.json (line 14) and its test_data_meta sidecar; valueSubstitutions declares this exact wireKey and sentValue as awaiting_client_value. The comparison-only finding is awaiting input, not a test-data defect; unrelated format/content findings are not rejected. | copilot |
| 24 | `11ecb703` | **CONFIRMED** | TC-034758 | I-12 (KB_DECLARED_STAND_IN) | Standard Message Data Segment -> AccountNumber | `5532855966551494` | Replace with the client value declared by the matching sidecar | - | high | Worklist main E2: Opened TD-TC-034758.step1.purchase.json (line 14) and its test_data_meta sidecar; valueSubstitutions declares this exact wireKey and sentValue as awaiting_client_value. The comparison-only finding is awaiting input, not a test-data defect; unrelated format/content findings are not  | copilot |
| 25 | `4f16caed` | **NEEDS_SME** | TC-034903 | D-16 (FIELD_12) | Step 2 Segment 100 -> CardDiscretionaryBlockData | `0132 (step 1 keyed MMYY 0132; Table 005=011)` | BUYPASS-confirmed follow-on card data format for Walmart MDEX EBT (if YYMM as for credit, debit and stored value: 3201) | - | medium | Worklist main E3: Opened TD-TC-034903.step1.purchase.json and TD-TC-034903.step2.reversal.json (line 15) with their sidecars. Step 2 is a follow-on of the keyed step 1 (expiry MMYY 0132) and repeats 0132, which read in the storage format YYMM is month 32 - not a valid month. ATL105 states the YYMM f | copilot |
| 26 | `32e7ad35` | **REJECTED** | TC-034969 | D-09 (COF_INDICATORS_MISSING) | Step 1 Segment 111 -> Table 056 sub-table 09 | `Table 005=101, 032=08001C, 049=021C; Table 056 not sent` | No Table 056 sub-table 09 for a Walmart MDEX EBT card; the COF indicators 032/08 and 049/02 are sent | - | high | Additional review of easy-read card P3 (COF_INDICATORS_MISSING, not in the worklist): opened TD-TC-034969.step1.purchase.json and its sidecar. The subsequent credential-on-file request already sends Table 032/08=C and Table 049/02=C. The only item the validator misses is Table 056 sub-table 09, the  | copilot |
| 27 | `08bdaacf` | **REJECTED** | TC-034774 | D-11 (FIELD_105_13) | Step 2 Segment 105 -> CardLabel | `'EF'` | 'EF' (Section 9.2 category of this flow), as sent | - | high | Additional review of easy-read card P7 (FIELD_105_13, not in the worklist): opened TD-TC-034774.step1.purchase.json, TD-TC-034774.step2.totals.json. The totals request (line 20) uses the 'EF' category and EBT food stamp transactions (card type 073), which Section 9.2 groups under 'EF'. The validator | copilot |
| 28 | `542f499d` | **REJECTED** | TC-034958 | D-11 (COF_INDICATORS_MISSING) | Step 1 Segment 111 -> Table 056 sub-table 09 | `Table 005=101, 032=08001C, 049=021C; Table 056 not sent` | No Table 056 sub-table 09 for a Walmart MDEX EBT card; the COF indicators 032/08 and 049/02 are sent | - | high | Additional review of easy-read card P8 (COF_INDICATORS_MISSING, not in the worklist): opened TD-TC-034958.json and its sidecar. The subsequent credential-on-file request already sends Table 032/08=C and Table 049/02=C. The only item the validator misses is Table 056 sub-table 09, the MasterCard MIT/ | copilot |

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
| [test_cases/test_cases.jsonl](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_cases/test_cases.jsonl) | `44345213f95f8654…` | yes |
| [test_data/TD-TC-034903.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034903.step1.purchase.json) | `2c74ec766ed6be4d…` | yes |
| [test_data/TD-TC-034903.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034903.step2.reversal.json) | `d51b4028865d5882…` | yes |
| [test_data/TD-TC-034936.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034936.step1.purchase.json) | `443107bed820edad…` | yes |
| [test_data/TD-TC-034936.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034936.step2.reversal.json) | `75c96d1e80050c7d…` | yes |
| [test_data/TD-TC-034758.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034758.step1.purchase.json) | `537590ebdc3ee658…` | yes |
| [test_data/TD-TC-034758.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034758.step2.reversal.json) | `8f20c65dbcf52d09…` | yes |
| [test_data/TD-TC-034969.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034969.step1.purchase.json) | `396be9e766ffdb35…` | yes |
| [test_data/TD-TC-034969.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034969.step2.reversal.json) | `028ec8a32cead23d…` | yes |
| [test_data/TD-TC-035029.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035029.step1.return.json) | `73fde550f74fe627…` | yes |
| [test_data/TD-TC-035029.step2.void-return.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035029.step2.void-return.json) | `0199f9588ace59d0…` | yes |
| [test_data/TD-TC-035029.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035029.step3.totals.json) | `fdd9c52ecdf92556…` | yes |
| [test_data/TD-TC-035038.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035038.step1.return.json) | `3af530e6e7dbb67c…` | yes |
| [test_data/TD-TC-035038.step2.void-return.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035038.step2.void-return.json) | `a55f2a7a85dd2cbf…` | yes |
| [test_data/TD-TC-035038.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035038.step3.totals.json) | `41c0c27472fd2ddc…` | yes |
| [test_data/TD-TC-034856.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034856.json) | `c78b68e256483b64…` | yes |
| [test_data/TD-TC-035155.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035155.json) | `5745be4ffb9961b7…` | yes |
| [test_data/TD-TC-034746.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034746.json) | `585101555cfbc92d…` | yes |
| [test_data/TD-TC-034774.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034774.step1.purchase.json) | `8ca7cf24a1a00a17…` | yes |
| [test_data/TD-TC-034774.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034774.step2.totals.json) | `93c11476964a2659…` | yes |
| [test_data/TD-TC-034857.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034857.json) | `d967cd82df083cd4…` | yes |
| [test_data/TD-TC-034958.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034958.json) | `7dd91c8ec71f2e0f…` | yes |
| [test_data/TD-TC-034759.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034759.step1.purchase.json) | `374616d0b00dba69…` | yes |
| [test_data/TD-TC-034759.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-034759.step2.reversal.json) | `86f48bea800b1906…` | yes |
| [test_data/TD-TC-035030.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035030.step1.return.json) | `e9d471e9a6087bd4…` | yes |
| [test_data/TD-TC-035030.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/walmart_mdex_ebt/test_data/TD-TC-035030.step2.totals.json) | `c444b4c7f44059a5…` | yes |

The other 564 test data files of the run were read as well, for the checks across test cases (Sequence Number per terminal, identical requests).

| Document | What it is |
|---|---|
| [Result_MD_Folder/ATL105-TD-Validation-Summary.md](Result_MD_Folder/ATL105-TD-Validation-Summary.md) | Summary: every finding with the ATL105 section, PDF page, printed page and exact text, how to check it by hand and the fix |
| [Result_MD_Folder/TC-034903.md](Result_MD_Folder/TC-034903.md) | BR57_TS5_TC10: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-034936.md](Result_MD_Folder/TC-034936.md) | BR57_TS6_TC10: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-034758.md](Result_MD_Folder/TC-034758.md) | BR57_TS1_TC16: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-034969.md](Result_MD_Folder/TC-034969.md) | BR57_TS7_TC10: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-035029.md](Result_MD_Folder/TC-035029.md) | BR57_TS9_TC6: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-035038.md](Result_MD_Folder/TC-035038.md) | BR57_TS10_TC6: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-034856.md](Result_MD_Folder/TC-034856.md) | BR57_TS3_TC32: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-035155.md](Result_MD_Folder/TC-035155.md) | BR57_TS1_TC2: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-034746.md](Result_MD_Folder/TC-034746.md) | BR57_TS1_TC4: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-034774.md](Result_MD_Folder/TC-034774.md) | BR57_TS1_TC32: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-034857.md](Result_MD_Folder/TC-034857.md) | BR57_TS3_TC33: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-034958.md](Result_MD_Folder/TC-034958.md) | BR57_TS7_TC1: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-034759.md](Result_MD_Folder/TC-034759.md) | BR57_TS1_TC17: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-035030.md](Result_MD_Folder/TC-035030.md) | BR57_TS9_TC7: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Manual Validation/TC-034903-Manual-Validation.md](Manual%20Validation/TC-034903-Manual-Validation.md) | BR57_TS5_TC10: step-by-step manual validation guide with the ATL105 extracts |
| [Manual Validation/TC-034936-Manual-Validation.md](Manual%20Validation/TC-034936-Manual-Validation.md) | BR57_TS6_TC10: step-by-step manual validation guide with the ATL105 extracts |
| [Manual Validation/TC-034758-Manual-Validation.md](Manual%20Validation/TC-034758-Manual-Validation.md) | BR57_TS1_TC16: step-by-step manual validation guide with the ATL105 extracts |
| [Manual Validation/TC-034969-Manual-Validation.md](Manual%20Validation/TC-034969-Manual-Validation.md) | BR57_TS7_TC10: step-by-step manual validation guide with the ATL105 extracts |
| [Manual Validation/TC-034856-Manual-Validation.md](Manual%20Validation/TC-034856-Manual-Validation.md) | BR57_TS3_TC32: step-by-step manual validation guide with the ATL105 extracts |

Produced with (from `core-auth-ai-validation-framework/regression-artifact-validator`): `python knowledge_base/atl105_kb.py validate-run --run C:\Users\F5QGZOJ\Downloads\65_BR_dump_27_11\walmart_mdex_ebt --out "C:\Users\F5QGZOJ\OneDrive - Fiserv Corp\Desktop\TestAISol\core-auth-ai-validation-framework\regression-artifact-validator\65_BR_dump_27_11_output\walmart_mdex_ebt" --label 65BR-27-11 --compare-to mastercard_Credit_27_11_24:main:20261127-171107-62a3bc`. The validator ran on all 365 test cases of the run; this sheet covers the test cases above.

