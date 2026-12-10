# First Data Loyalty solutions Loyalty run 65BR-27-11: defect demo sheet for the BA review

> <!-- ATL105-KB:EASY-READ --> **Easier to read:** [First_Data_Loyalty_solutions_Loyalty_Defect_Sheet_Easy_Read.md](First_Data_Loyalty_solutions_Loyalty_Defect_Sheet_Easy_Read.md) lists only the defects, each with one example test case - test data, where the issue is, actual and expected value, what is wrong, and the ATL105 2026-3 PDF page to check it by hand. This sheet keeps the full technical detail.

## Purpose and scope

This sheet validates the AI-generated run `first_data_loyalty_solutions_loyalty` (main run, 234 test cases) with the ATL105 validator and the ATL105 v2026-5 knowledge base. It shows what changed since the previous recorded run, every defect the validator finds with all affected test cases, and the actual and expected test data of representative test cases. Every finding was produced by the ATL105 validator from the test case definitions and their test data files, every ATL105 text quoted here was found word for word on its PDF page, and every compendium rule cited was checked against the knowledge base.

| Item | Value |
|---|---|
| Run | [first_data_loyalty_solutions_loyalty](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/) - MasterCard Credit run of 27 Nov 2026, build `atl105-full-generated-dca57bd4bb` (only this run was used; its files were checked against the run's own MANIFEST.json - see the appendix) |
| Specification | BUYPASS Platform ATL105 Message Format Specifications, release 2026-4 (October 09, 2026) - the attached `BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-4 (1).pdf` |
| Test cases | [TC-025960](#tc-025960), [TC-025901](#tc-025901), [TC-025972](#tc-025972), [TC-025915](#tc-025915), [TC-025952](#tc-025952), [TC-025889](#tc-025889), [TC-025999](#tc-025999), [TC-025902](#tc-025902), [TC-025976](#tc-025976) |
| AI result | FAIL 9 |
| Readiness | 5 `pending_sme`, 4 `blocked_verification` |

- **TC** = test case: what the test says it will exercise (`test_cases.jsonl`, one test case per line).
- **TD** = test data: the request prepared for transmission to the host (`test_data/TD-TC-....json`).
- **DS** = data segment (Segment 100, 111, ...); **on the wire** = actually included in the transmitted request.
- **Element** = ATL105 data element (Chapter 13); **Table** = Variable Information table in Segment 111 (Appendix I).
- **FAIL** = must be fixed; **BLOCKED** = cannot run until a client or run-time value is supplied; **REVIEW** = to correct or to confirm with BUYPASS.

These are composition defects in the delivered test cases and test data, found by reading them against ATL105 - not observed production failures. No host transactions were executed for this review.

## What changed since the 27-11 run

The same validator (same ATL105 rules) was run on the 27-11 run (`mastercard_Credit_27_11_24`, 839 test cases, 1,440 test data files: FAIL 34 · BLOCKED 804 · REVIEW 1) and on this run (234 test cases, 391 test data files: FAIL 231 · BLOCKED 2 · REVIEW 1), so the counts below can be compared. Both runs are recorded in the ATL105 knowledge base (run keys `mastercard_Credit_27_11_24:main:20261127-171107-62a3bc` and `first_data_loyalty_solutions_loyalty:main:20261130-173725-08f3db`). A regenerated run changes test case ids, names and scenario numbers, so the defects are compared by kind.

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

| Id | Defect | Kind | 27-11 (839 TCs) | this run (234 TCs) | Change |
|---|---|---|---:|---:|---|
| D-01 | Totals Request: card bucket count/amount does not match the transactions of the flow | Test data defect | 28 | 10 | fewer |
| D-07 | Test data does not meet a rule check written in its own test case | Test data defect | 0 | 106 | **new** |
| D-09 | A negative test breaks more than the one rule it is meant to break | Test data defect | 3 | 60 | more |
| D-11 | Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator) | Test data defect | 11 | 171 | more |
| D-13 | Card read from the chip / stripe, but Card Discretionary Block Data holds only an MMYY expiry instead of the Track 2 data after the '=' | Test data defect | 4 | 0 | **fixed** |
| C-10 | Positive test does not send the condition it claims (table, segment or field value) | Test case defect | 0 | 1 | **new** |
| C-04 | Expected Response Code not stated for a step, or several codes accepted | Test case issue to correct | 299 | 79 | fewer |
| Q-02 | Quote is on a different page than cited | Citation issue | 1 | 0 | **fixed** |
| Q-03 | Quote is not word-for-word | Citation issue | 44 | 27 | fewer |
| Q-04 | Citation or device checkpoint from an unrelated section or document | Citation issue | 51 | 1 | fewer |
| I-01 | Terminal Identifier is a generated placeholder | Awaiting client input / run-time value | 838 | 104 | fewer |
| I-04 | EMV chip data is generated, not from a card / simulator | Awaiting client input / run-time value | 243 | 85 | fewer |
| I-05 | Totals Request device versions are generated placeholders | Awaiting client input / run-time value | 74 | 22 | fewer |
| I-06 | Optional segment content is synthesized - real client data needed before an approval can be expected | Awaiting client input / run-time value | 0 | 106 | **new** |
| I-12 | Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value) | Awaiting client input / run-time value | 102 | 233 | more |
| C-07 | 'Different terminal' negative uses a generated terminal that is not set up at BUYPASS | To confirm with BUYPASS / SME | 49 | 17 | fewer |
| C-08 | Same request as another test case (difference only on the device / response side) | To confirm with BUYPASS / SME | 0 | 6 | **new** |
| S-01 | Expiry format for stored credentials (entry mode 10) not stated | To confirm with BUYPASS / SME | 95 | 0 | **fixed** |
| S-02 | Totals: Authorization Only (AO) bucket after the flow | To confirm with BUYPASS / SME | 10 | 0 | **fixed** |
| S-03 | Segment length: ATL105 Field Separator rule of the segment is unclear | To confirm with BUYPASS / SME | 0 | 147 | **new** |
| S-05 | Other points to confirm | To confirm with BUYPASS / SME | 86 | 0 | **fixed** |
| S-06 | Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts | To confirm with BUYPASS / SME | 8 | 0 | **fixed** |

New in this run: **D-07**, **S-03**, **I-06**, **C-10**, **C-08**. Gone: D-13, Q-02, S-01, S-02, S-05, S-06.

### Declared stand-in values

This run declares its run-time links and client values in `test_data_meta/<file>.meta.json` (`valueSubstitutions`), as its DELIVERY_CONTRACT.md describes: the test data carries a format-valid stand-in and the sidecar names what replaces it. 991 findings of checks that only compare the declared stand-in with the test case's placeholder (or with the original step) are reported as I-11 (run-time link) or I-12 (client value) - awaiting values, not defects (decision recorded in the knowledge base); each keeps the validator's own text. The AI review checks one example of each kind ([ATL105_AI_Review_Worklist.md](ATL105_AI_Review_Worklist.md), part E).

| Validator finding | Rule | Declared as | Reported as | Findings |
|---|---|---|---|---:|
| D-06 | `X_TD_DIFFERS_FROM_TC` | awaiting_client_value | I-12 | 634 |
| D-09 | `X_TD_DIFFERS_FROM_TC` | awaiting_client_value | I-12 | 357 |

## Defects in this sheet

**In the run** = test cases of the whole run (234) with the defect; **shown** = test cases of this sheet. Each defect section lists every affected test case of the run.

| Defect | In the run | Shown | Kind | Defect id | Priority |
|---|---:|---:|---|---|---|
| [1. Table 029 Universal Unique Identifier is claimed by the test but not sent in the request](#d1) | 1 | 1 | Test case defect | C-10 (new in this run (0 test cases in 27-11)) | High |
| [2. Other negative tests that break a second rule besides the one under test](#d2) | 60 | 3 | Test data defect | D-09 (also in 27-11 (3 test cases)) | High |
| [3. Totals Request does not match the transactions of the flow](#d3) | 10 | 2 | Test data defect | D-01 (also in 27-11 (28 test cases)) | High |
| [4. The Terminal Identifier is a generated placeholder, yet the test cases are marked ready](#d4) | 104 | 5 | Awaiting client input / run-time value | I-01 (also in 27-11 (838 test cases)) | High |
| [5. Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)](#d5) | 171 | 6 | Test data defect | D-11 (also in 27-11 (11 test cases)) | High |
| [6. Test data does not meet a rule check written in its own test case](#d6) | 106 | 3 | Test data defect | D-07 (new in this run (0 test cases in 27-11)) | High |
| [7. 'Different terminal' negative tests use a terminal BUYPASS does not know](#d7) | 17 | 1 | To confirm with BUYPASS / SME | C-07 (also in 27-11 (49 test cases)) | Medium |
| [8. Network token data (Segment 153) is synthesized, and its indicator and length need confirmation](#d8) | 147 | 4 | To confirm with BUYPASS / SME, Awaiting client input / run-time value | S-03, I-06 (new in this run (0 test cases in 27-11)) | Medium |
| [9. EMV chip data is generated, not captured from a card or simulator](#d9) | 85 | 5 | Awaiting client input / run-time value | I-04 (also in 27-11 (243 test cases)) | Medium |
| [10. Expected Response Code not stated for a step, or several codes accepted](#d10) | 79 | 3 | Test case issue to correct | C-04 (also in 27-11 (299 test cases)) | Medium |
| [11. Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value)](#d11) | 233 | 9 | Awaiting client input / run-time value | I-12 (also in 27-11 (102 test cases)) | Medium |
| [12. Totals Request device versions are generated placeholders](#d12) | 22 | 2 | Awaiting client input / run-time value | I-05 (also in 27-11 (74 test cases)) | Medium |
| [13. Same request as another test case (difference only on the device / response side)](#d13) | 6 | 1 | To confirm with BUYPASS / SME | C-08 (new in this run (0 test cases in 27-11)) | Medium |
| [14. ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context](#d14) | 28 | 2 | Citation issue | Q-03 (also in 27-11 (95 test cases)) | Low |

<a id="d1"></a>

## Defect 1: Table 029 Universal Unique Identifier is claimed by the test but not sent in the request

**Priority:** High · **Kind:** Test case defect · **Test cases:** 1 shown (1 in the run) · **Defect id:** C-10 (new in this run (0 test cases in 27-11))

<details><summary>All 1 test cases of the run with this defect (click to expand)</summary>

[TC-025960](#tc-025960)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-025960](#tc-025960) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L70)) | `blocked_verification` | BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved | Happy path: Purchase/Capture (returns Universal Unique Identifier) -> Purchase Reversal sending Table 029 Universal Unique Identifier | [TD-TC-025960.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025960.step1.purchase.json), [TD-TC-025960.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025960.step2.reversal.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-025960 | 1 | [TD-TC-025960.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025960.step1.purchase.json) → `Variable Information Data Segment` | `Segment 111 tables sent: ` | The test claims Table 029 Universal Unique Identifier but the request does not send it |

### Expected behavior

- Add Table 029 to Segment 111 with the data its Appendix I layout requires and recalculate the Segment 111 length - or keep the test out of 'ready' with the missing data named as an open item.

### Why this is a defect

- The objective "Happy path: Purchase/Capture (returns Universal Unique Identifier) -> Purchase Reversal sending Table 029 Universal Unique Identifier" says the request carries Table 029 Universal Unique Identifier, but the test data does not contain it and the test case names no missing input (status `blocked_verification`). An approval would only prove that the request without Table 029 Universal Unique Identifier is approved - not that Table 029 Universal Unique Identifier is handled.

**BA explanation:** "The test says it sends Table 029 Universal Unique Identifier, but the request does not contain it. A pass cannot be counted as coverage of Table 029 Universal Unique Identifier."

### Acceptance criteria

- The request carries the claimed data with the segments it depends on, and the test asserts it - or the test is re-scoped or withdrawn with the reason written down.
- Missing client data is named as an open item and the test is not marked 'ready'.
- A regression check fails a positive test whose claimed table, segment or value is not in its request.

**Specification reference (ATL105, word for word):**

- Element 111 Variable Information Indicator (Chapter 13), PDF p.422 (printed 13-82): "Fixed length of 3 alphanumeric characters" ([ATL105 text line 24031](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L24031))

**Test data excerpt - [TC-025960](#tc-025960), step 1, `TD-TC-025960.step1.purchase.json` (selected fields, actual then expected):**

```jsonc
// actual - line 4
"NumberofSegments": "02",
// expected
"NumberofSegments": "02",  // C-10: add Table 029 Universal Unique Identifier - the test claims it
```

<a id="d2"></a>

## Defect 2: Other negative tests that break a second rule besides the one under test

**Priority:** High · **Kind:** Test data defect · **Test cases:** 3 shown (60 in the run) · **Defect id:** D-09 (also in 27-11 (3 test cases))

<details><summary>All 60 test cases of the run with this defect (click to expand)</summary>

[TC-025901](#tc-025901), [TC-025902](#tc-025902), [TC-025903](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L15), [TC-025904](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L16), [TC-025910](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L22), [TC-025911](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L23), [TC-025937](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L48), [TC-025938](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L49), [TC-025939](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L50), [TC-025940](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L51), [TC-025947](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L58), [TC-025948](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L59), [TC-025972](#tc-025972), [TC-025973](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L73), [TC-025974](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L74), [TC-025975](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L75), [TC-025981](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L79), [TC-025982](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L80), [TC-026010](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L96), [TC-026011](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L97), [TC-026012](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L98), [TC-026013](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L99), [TC-026019](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L103), [TC-026020](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L104), [TC-026042](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L114), [TC-026043](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L115), [TC-026044](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L116), [TC-026045](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L117), [TC-026051](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L121), [TC-026052](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L122), [TC-026074](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L132), [TC-026075](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L133), [TC-026076](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L134), [TC-026077](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L135), [TC-026083](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L139), [TC-026084](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L140), [TC-026106](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L150), [TC-026107](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L151), [TC-026108](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L152), [TC-026109](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L153), [TC-026114](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L157), [TC-026115](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L158), [TC-026138](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L168), [TC-026139](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L169), [TC-026140](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L170), [TC-026141](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L171), [TC-026147](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L175), [TC-026148](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L176), [TC-026185](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L205), [TC-026188](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L208), [TC-026191](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L211), [TC-026193](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L213), [TC-026195](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L215), [TC-026197](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L217), [TC-026199](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L219), [TC-026208](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L228), [TC-026209](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L229), [TC-026210](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L230), [TC-026215](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L233), [TC-026216](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L234)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-025901](#tc-025901) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L13)) | `pending_sme` | BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-025901.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025901.step1.purchase.json), [TD-TC-025901.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025901.step2.reversal.json) |
| [TC-025972](#tc-025972) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L72)) | `blocked_verification` | BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-025972.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025972.step1.purchase.json), [TD-TC-025972.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025972.step2.reversal.json) |
| [TC-025902](#tc-025902) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L14)) | `pending_sme` | BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Terminal Identifier not matching the original -> declined | [TD-TC-025902.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025902.step1.purchase.json), [TD-TC-025902.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025902.step2.reversal.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-025901 | 1 | [TD-TC-025901.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025901.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | `0040` | Prompt Code is not valid |
| TC-025901 | 2 | [TD-TC-025901.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025901.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | `8040` | Prompt Code is not valid |
| TC-025972 | 1 | TD-TC-025972.step1.purchase.json | `Loyalty Card Transaction Request` | The file is not a Financial Transaction Request |
| TC-025972 | 2 | TD-TC-025972.step2.reversal.json | `Loyalty Card Transaction Request` | The file is not a Financial Transaction Request |
| TC-025972 | 1 | test case record [test_cases.jsonl line 72](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L72) → `rule_checks LEG-ENTRY-MODE (step 1)` | `rule_checks LEG-ENTRY-MODE (step 1)` = `null` | Test data does not meet the test case's own rule check LEG-ENTRY-MODE |
| TC-025972 | 2 | test case record [test_cases.jsonl line 72](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L72) → `rule_checks LEG-ENTRY-MODE (step 2)` | `rule_checks LEG-ENTRY-MODE (step 2)` = `null` | Test data does not meet the test case's own rule check LEG-ENTRY-MODE |
| TC-025902 | 1 | [TD-TC-025902.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025902.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | `0040` | Prompt Code is not valid |
| TC-025902 | 2 | [TD-TC-025902.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025902.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | `8040` | Prompt Code is not valid |

### Expected behavior

- A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '040' = see Appendix E.
- A value that meets: Transaction Type '8' = Purchase reversal; Card Type '040' = see Appendix E.
- Regenerate the test data file.
- Correct the test data (or the rule check) so that the assertion holds.

### Why this is a defect

- '0040' has Card Type '040', not 020 (Credit).
- The test data root must be 'Financial Transaction Request' or 'EMV Financial Transaction Request'.
- The test case asserts 'Appendix J PAN Entry Mode (Table 005 positions 1-2, p.638; follow-on 90 -> 02)' (table_slice_in, expect hold), but in the test data: Table 005 is not sent.

**BA explanation:** "A negative test must break exactly one rule, so that the decline can only come from that rule. These requests also break another ATL105 rule (missing Table 030 / Credential on File indicators, wrong segment length, entry mode that does not fit the scenario), so the cause of a decline cannot be told."

### Acceptance criteria

- Every field except the one under test is valid for the scenario; the other rule named in each finding is fixed.
- A regression check validates the whole request of each negative test except its deliberate field.

**Specification reference (ATL105, word for word):**

- Element 78 Prompt Code (Chapter 13), PDF p.400 (printed 13-60): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." ([ATL105 text line 23036](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L23036))
- Appendix G. Valid Transaction Type Codes, PDF p.545 (printed Appendix G-1): "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" ([ATL105 text line 29405](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L29405))
- Appendix E. Valid Card Type Codes, PDF p.521 (printed Appendix E-4): "020 Credit Credit" ([ATL105 text line 28502](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L28502))
- Appendix G. Valid Transaction Type Codes, PDF p.546 (printed Appendix G-2): "8 Purchase reversal Purchase reversal/void" ([ATL105 text line 29431](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L29431))
- Section 11.1 Financial Transactions (Data Section No. 1), PDF p.167 (printed 11-4): "All Financial Transaction Requests contain Element Nos. 55 and 63." ([ATL105 text line 7891](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L7891))

**Test data excerpt - [TC-025901](#tc-025901), step 1, `TD-TC-025901.step1.purchase.json` (selected fields, actual then expected):**

```jsonc
// actual - line 10
"PromptCode": {
// expected
"PromptCode": {  // D-09: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '040' = see Appendix E.
```

<a id="d3"></a>

## Defect 3: Totals Request does not match the transactions of the flow

**Priority:** High · **Kind:** Test data defect · **Test cases:** 2 shown (10 in the run) · **Defect id:** D-01 (also in 27-11 (28 test cases))

<details><summary>All 10 test cases of the run with this defect (click to expand)</summary>

[TC-025915](#tc-025915), [TC-025916](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L28), [TC-025952](#tc-025952), [TC-025953](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L64), [TC-025986](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L84), [TC-026024](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L108), [TC-026056](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L126), [TC-026088](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L144), [TC-026119](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L162), [TC-026152](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L180)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-025915](#tc-025915) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L27)) | `pending_sme` | BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture -> Purchase Reversal -> Totals Request | [TD-TC-025915.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025915.step1.purchase.json), [TD-TC-025915.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025915.step2.reversal.json), [TD-TC-025915.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025915.step3.totals.json) |
| [TC-025952](#tc-025952) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L63)) | `pending_sme` | BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture -> Purchase Reversal -> Totals Request | [TD-TC-025952.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025952.step1.purchase.json), [TD-TC-025952.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025952.step2.reversal.json), [TD-TC-025952.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025952.step3.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-025915 | 3 | [TD-TC-025915.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025915.step3.totals.json#L5) → `Totals Data Segment` | `count 00001, amount 00000000, grand total 00000000` | The totals do not match the transactions of the flow |
| TC-025952 | 3 | [TD-TC-025952.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025952.step3.totals.json#L5) → `Totals Data Segment` | `count 00001, amount 00000000, grand total 00000000` | The totals do not match the transactions of the flow |

### Expected behavior

- Leave out the CC bucket and send Grand Total 00000000

### Why this is a defect

- Section 9.2 counts each approved transaction into its card bucket: step 1 purchase $15.00: count +1, amount +$15.00; step 2 reversal $15.00: count -1, amount -$15.00. The CC bucket nets to count 0 and amount 0 (so it is not sent at all), but the file has count 00001 and amount 00000000.

**BA explanation:** "The totals at the end of the flow must add up the approved transactions of the same test (Section 9.2). The files send counts and amounts that do not match the steps, so a totals test cannot pass for the right reason."

### Acceptance criteria

- Card bucket count/amount and Grand Total are computed from the approved steps of the flow; an Authorization Only goes to the AO bucket; a bucket with net count 0 is not sent.

**Specification reference (ATL105, word for word):**

- Section 9.2 Local Totals, PDF p.72 (printed 9-8): "A Purchase/Capture increases the count and dollar amount of the corresponding category as well as the grand total." ([ATL105 text line 3729](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L3729))
- Section 9.2 Local Totals, PDF p.72 (printed 9-8): "A Reversal decreases the count and dollar amount of the corresponding category as well as the grand total." ([ATL105 text line 3731](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L3731))
- Section 9.2 Local Totals, PDF p.72 (printed 9-8): "A Merchandise Return increases the count and decreases the dollar amount for the corresponding category as well as the grand total." ([ATL105 text line 3733](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L3733))
- Section 9.2 Local Totals, PDF p.72 (printed 9-8): "The grand total includes all transactions except the non-financial transactions grouped in the following categories: • AO—Authorization only" ([ATL105 text line 3719](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L3719))
- Section 12.6 Totals Data Segment, PDF p.237 (printed 12-20): "Field Nos. 15–17 are sent up to a maximum of 18 times—once for each of the following card types—in the order shown and only when data occurs for a card type." ([ATL105 text line 13692](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L13692))

**Test data excerpt - [TC-025915](#tc-025915), step 3, `TD-TC-025915.step3.totals.json` (selected fields, actual then expected):**

```jsonc
// actual - line 5
"Totals Data Segment": {
// expected
"Totals Data Segment": {  // I-05: Use the versions of the certified device that runs the test.; D-01: Leave out the CC bucket and send Grand Total 00000000
```

<a id="d4"></a>

## Defect 4: The Terminal Identifier is a generated placeholder, yet the test cases are marked ready

**Priority:** High · **Kind:** Awaiting client input / run-time value · **Test cases:** 5 shown (104 in the run) · **Defect id:** I-01 (also in 27-11 (838 test cases))

<details><summary>All 104 test cases of the run with this defect (click to expand)</summary>

[TC-025889](#tc-025889), [TC-025890](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L2), [TC-025891](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L3), [TC-025892](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L4), [TC-025893](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L5), [TC-025894](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L6), [TC-025895](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L7), [TC-025896](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L8), [TC-025897](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L9), [TC-025898](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L10), [TC-025899](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L11), [TC-025900](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L12), [TC-025901](#tc-025901), [TC-025902](#tc-025902), [TC-025903](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L15), [TC-025904](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L16), [TC-025905](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L17), [TC-025906](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L18), [TC-025907](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L19), [TC-025908](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L20), [TC-025909](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L21), [TC-025910](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L22), [TC-025911](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L23), [TC-025912](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L24), [TC-025913](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L25), [TC-025914](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L26), [TC-025915](#tc-025915), [TC-025916](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L28), [TC-025917](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L29), [TC-025918](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L30), [TC-025919](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L31), [TC-025920](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L32), [TC-025921](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L33), [TC-025922](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L34), [TC-025924](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L35), [TC-025925](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L36), [TC-025926](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L37), [TC-025927](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L38), [TC-025928](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L39), [TC-025929](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L40), [TC-025930](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L41), [TC-025931](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L42), [TC-025932](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L43), [TC-025933](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L44), [TC-025934](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L45), [TC-025935](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L46), [TC-025936](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L47), [TC-025937](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L48), [TC-025938](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L49), [TC-025939](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L50), [TC-025940](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L51), [TC-025941](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L52), [TC-025942](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L53), [TC-025943](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L54), [TC-025944](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L55), [TC-025945](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L56), [TC-025946](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L57), [TC-025947](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L58), [TC-025948](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L59), [TC-025949](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L60), [TC-025950](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L61), [TC-025951](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L62), [TC-025952](#tc-025952), [TC-025953](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L64), [TC-025954](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L65), [TC-025955](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L66), [TC-025956](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L67), [TC-025957](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L68), [TC-025959](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L69), [TC-025986](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L84), [TC-025987](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L85), [TC-026024](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L108), [TC-026025](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L109), [TC-026056](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L126), [TC-026057](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L127), [TC-026088](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L144), [TC-026089](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L145), [TC-026119](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L162), [TC-026120](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L163), [TC-026152](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L180), [TC-026153](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L181), [TC-026160](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L186), [TC-026163](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L188), [TC-026166](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L190), [TC-026169](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L192), [TC-026172](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L194), [TC-026175](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L196), [TC-026177](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L197), [TC-026178](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L198), [TC-026184](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L204), [TC-026185](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L205), [TC-026186](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L206), [TC-026187](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L207), [TC-026188](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L208), [TC-026189](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L209), [TC-026200](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L220), [TC-026201](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L221), [TC-026208](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L228), [TC-026209](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L229), [TC-026210](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L230), [TC-026212](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L231), [TC-026213](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L232), [TC-026215](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L233), [TC-026216](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L234)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-025901](#tc-025901) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L13)) | `pending_sme` | BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-025901.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025901.step1.purchase.json), [TD-TC-025901.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025901.step2.reversal.json) |
| [TC-025915](#tc-025915) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L27)) | `pending_sme` | BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture -> Purchase Reversal -> Totals Request | [TD-TC-025915.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025915.step1.purchase.json), [TD-TC-025915.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025915.step2.reversal.json), [TD-TC-025915.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025915.step3.totals.json) |
| [TC-025952](#tc-025952) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L63)) | `pending_sme` | BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture -> Purchase Reversal -> Totals Request | [TD-TC-025952.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025952.step1.purchase.json), [TD-TC-025952.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025952.step2.reversal.json), [TD-TC-025952.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025952.step3.totals.json) |
| [TC-025889](#tc-025889) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L1)) | `pending_sme` | BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved | Happy path: Purchase/Capture approved | [TD-TC-025889.json](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025889.json) |
| [TC-025902](#tc-025902) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L14)) | `pending_sme` | BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Terminal Identifier not matching the original -> declined | [TD-TC-025902.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025902.step1.purchase.json), [TD-TC-025902.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025902.step2.reversal.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-025901 | - | [TD-TC-025901.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025901.step1.purchase.json#L9), [TD-TC-025901.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025901.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-025915 | - | [TD-TC-025915.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025915.step1.purchase.json#L9), [TD-TC-025915.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025915.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-025952 | - | [TD-TC-025952.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025952.step1.purchase.json#L9), [TD-TC-025952.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025952.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-025889 | - | [TD-TC-025889.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025889.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-025902 | - | [TD-TC-025902.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025902.step1.purchase.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |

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

**Test data excerpt - [TC-025901](#tc-025901), step 1, `TD-TC-025901.step1.purchase.json` (selected fields, actual then expected):**

```jsonc
// actual - line 7
"SegmentLength": "088",
// expected
"SegmentLength": "088",  // I-01: recalculate: 075 + length of the real Terminal Identifier
// actual - line 9
"TerminalIdentifier": "JX41894821001",
// expected
"TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
```

<a id="d5"></a>

## Defect 5: Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)

**Priority:** High · **Kind:** Test data defect · **Test cases:** 6 shown (171 in the run) · **Defect id:** D-11 (also in 27-11 (11 test cases))

<details><summary>All 171 test cases of the run with this defect (click to expand)</summary>

[TC-025889](#tc-025889), [TC-025890](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L2), [TC-025891](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L3), [TC-025892](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L4), [TC-025893](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L5), [TC-025894](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L6), [TC-025895](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L7), [TC-025896](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L8), [TC-025897](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L9), [TC-025898](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L10), [TC-025899](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L11), [TC-025900](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L12), [TC-025905](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L17), [TC-025906](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L18), [TC-025907](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L19), [TC-025908](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L20), [TC-025909](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L21), [TC-025912](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L24), [TC-025913](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L25), [TC-025914](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L26), [TC-025915](#tc-025915), [TC-025916](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L28), [TC-025917](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L29), [TC-025918](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L30), [TC-025919](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L31), [TC-025920](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L32), [TC-025921](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L33), [TC-025922](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L34), [TC-025924](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L35), [TC-025925](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L36), [TC-025926](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L37), [TC-025927](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L38), [TC-025928](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L39), [TC-025929](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L40), [TC-025930](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L41), [TC-025931](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L42), [TC-025932](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L43), [TC-025933](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L44), [TC-025934](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L45), [TC-025935](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L46), [TC-025936](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L47), [TC-025941](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L52), [TC-025942](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L53), [TC-025943](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L54), [TC-025944](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L55), [TC-025945](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L56), [TC-025946](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L57), [TC-025949](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L60), [TC-025950](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L61), [TC-025951](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L62), [TC-025952](#tc-025952), [TC-025953](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L64), [TC-025954](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L65), [TC-025955](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L66), [TC-025956](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L67), [TC-025957](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L68), [TC-025959](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L69), [TC-025960](#tc-025960), [TC-025961](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L71), [TC-025976](#tc-025976), [TC-025979](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L77), [TC-025980](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L78), [TC-025983](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L81), [TC-025984](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L82), [TC-025985](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L83), [TC-025986](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L84), [TC-025987](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L85), [TC-025988](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L86), [TC-025989](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L87), [TC-025990](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L88), [TC-025993](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L89), [TC-025994](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L90), [TC-025995](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L91), [TC-025996](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L92), [TC-025997](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L93), [TC-025998](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L94), [TC-025999](#tc-025999), [TC-026014](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L100), [TC-026017](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L101), [TC-026018](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L102), [TC-026021](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L105), [TC-026022](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L106), [TC-026023](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L107), [TC-026024](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L108), [TC-026025](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L109), [TC-026026](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L110), [TC-026027](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L111), [TC-026028](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L112), [TC-026031](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L113), [TC-026046](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L118), [TC-026049](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L119), [TC-026050](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L120), [TC-026053](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L123), [TC-026054](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L124), [TC-026055](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L125), [TC-026056](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L126), [TC-026057](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L127), [TC-026058](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L128), [TC-026059](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L129), [TC-026060](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L130), [TC-026063](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L131), [TC-026078](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L136), [TC-026081](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L137), [TC-026082](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L138), [TC-026085](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L141), [TC-026086](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L142), [TC-026087](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L143), [TC-026088](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L144), [TC-026089](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L145), [TC-026090](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L146), [TC-026091](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L147), [TC-026092](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L148), [TC-026095](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L149), [TC-026110](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L154), [TC-026112](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L155), [TC-026113](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L156), [TC-026116](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L159), [TC-026117](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L160), [TC-026118](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L161), [TC-026119](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L162), [TC-026120](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L163), [TC-026121](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L164), [TC-026122](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L165), [TC-026126](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L166), [TC-026127](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L167), [TC-026142](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L172), [TC-026145](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L173), [TC-026146](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L174), [TC-026149](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L177), [TC-026150](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L178), [TC-026151](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L179), [TC-026152](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L180), [TC-026153](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L181), [TC-026154](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L182), [TC-026155](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L183), [TC-026156](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L184), [TC-026159](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L185), [TC-026160](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L186), [TC-026162](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L187), [TC-026163](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L188), [TC-026165](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L189), [TC-026166](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L190), [TC-026168](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L191), [TC-026169](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L192), [TC-026171](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L193), [TC-026172](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L194), [TC-026174](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L195), [TC-026175](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L196), [TC-026177](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L197), [TC-026178](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L198), [TC-026179](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L199), [TC-026180](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L200), [TC-026181](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L201), [TC-026182](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L202), [TC-026183](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L203), [TC-026184](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L204), [TC-026186](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L206), [TC-026187](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L207), [TC-026189](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L209), [TC-026190](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L210), [TC-026192](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L212), [TC-026194](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L214), [TC-026196](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L216), [TC-026198](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L218), [TC-026200](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L220), [TC-026201](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L221), [TC-026202](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L222), [TC-026203](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L223), [TC-026204](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L224), [TC-026205](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L225), [TC-026206](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L226)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-025960](#tc-025960) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L70)) | `blocked_verification` | BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved | Happy path: Purchase/Capture (returns Universal Unique Identifier) -> Purchase Reversal sending Table 029 Universal Unique Identifier | [TD-TC-025960.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025960.step1.purchase.json), [TD-TC-025960.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025960.step2.reversal.json) |
| [TC-025915](#tc-025915) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L27)) | `pending_sme` | BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture -> Purchase Reversal -> Totals Request | [TD-TC-025915.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025915.step1.purchase.json), [TD-TC-025915.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025915.step2.reversal.json), [TD-TC-025915.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025915.step3.totals.json) |
| [TC-025952](#tc-025952) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L63)) | `pending_sme` | BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture -> Purchase Reversal -> Totals Request | [TD-TC-025952.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025952.step1.purchase.json), [TD-TC-025952.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025952.step2.reversal.json), [TD-TC-025952.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025952.step3.totals.json) |
| [TC-025889](#tc-025889) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L1)) | `pending_sme` | BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved | Happy path: Purchase/Capture approved | [TD-TC-025889.json](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025889.json) |
| [TC-025999](#tc-025999) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L95)) | `blocked_verification` | BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved | Happy path: Purchase/Capture approved | [TD-TC-025999.json](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025999.json) |
| [TC-025976](#tc-025976) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L76)) | `blocked_verification` | BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved | Decision table: Purchase/Capture with avs = true | [TD-TC-025976.json](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025976.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-025960 | 1 | TD-TC-025960.step1.purchase.json | `Loyalty Card Transaction Request` | The file is not a Financial Transaction Request |
| TC-025960 | 2 | TD-TC-025960.step2.reversal.json | `Loyalty Card Transaction Request` | The file is not a Financial Transaction Request |
| TC-025915 | 1 | [TD-TC-025915.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025915.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | `0040` | Prompt Code is not valid |
| TC-025915 | 2 | [TD-TC-025915.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025915.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | `8040` | Prompt Code is not valid |
| TC-025952 | 1 | [TD-TC-025952.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025952.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | `0040` | Prompt Code is not valid |
| TC-025952 | 2 | [TD-TC-025952.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025952.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | `8040` | Prompt Code is not valid |
| TC-025889 | 1 | [TD-TC-025889.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025889.json#L10) → `Standard Message Data Segment → PromptCode` | `0040` | Prompt Code is not valid |
| TC-025999 | 1 | TD-TC-025999.json | `Loyalty Card Transaction Request` | The file is not a Financial Transaction Request |
| TC-025976 | 1 | TD-TC-025976.json | `Loyalty Card Transaction Request` | The file is not a Financial Transaction Request |

### Expected behavior

- Regenerate the test data file.
- A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '040' = see Appendix E.
- A value that meets: Transaction Type '8' = Purchase reversal; Card Type '040' = see Appendix E.

### Why this is a defect

- The test data root must be 'Financial Transaction Request' or 'EMV Financial Transaction Request'.
- '0040' has Card Type '040', not 020 (Credit).

### Acceptance criteria

- Correct the value as stated in the finding.

**Specification reference (ATL105, word for word):**

- Section 11.1 Financial Transactions (Data Section No. 1), PDF p.167 (printed 11-4): "All Financial Transaction Requests contain Element Nos. 55 and 63." ([ATL105 text line 7891](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L7891))
- Element 78 Prompt Code (Chapter 13), PDF p.400 (printed 13-60): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." ([ATL105 text line 23036](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L23036))
- Appendix G. Valid Transaction Type Codes, PDF p.545 (printed Appendix G-1): "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" ([ATL105 text line 29405](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L29405))
- Appendix E. Valid Card Type Codes, PDF p.521 (printed Appendix E-4): "020 Credit Credit" ([ATL105 text line 28502](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L28502))
- Appendix G. Valid Transaction Type Codes, PDF p.546 (printed Appendix G-2): "8 Purchase reversal Purchase reversal/void" ([ATL105 text line 29431](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L29431))

**Test data excerpt - [TC-025915](#tc-025915), step 1, `TD-TC-025915.step1.purchase.json` (selected fields, actual then expected):**

```jsonc
// actual - line 10
"PromptCode": {
// expected
"PromptCode": {  // D-11: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '040' = see Appendix E.
```

<a id="d6"></a>

## Defect 6: Test data does not meet a rule check written in its own test case

**Priority:** High · **Kind:** Test data defect · **Test cases:** 3 shown (106 in the run) · **Defect id:** D-07 (new in this run (0 test cases in 27-11))

<details><summary>All 106 test cases of the run with this defect (click to expand)</summary>

[TC-025960](#tc-025960), [TC-025961](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L71), [TC-025976](#tc-025976), [TC-025979](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L77), [TC-025980](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L78), [TC-025983](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L81), [TC-025984](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L82), [TC-025985](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L83), [TC-025986](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L84), [TC-025987](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L85), [TC-025988](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L86), [TC-025989](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L87), [TC-025990](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L88), [TC-025993](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L89), [TC-025994](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L90), [TC-025995](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L91), [TC-025996](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L92), [TC-025997](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L93), [TC-025998](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L94), [TC-025999](#tc-025999), [TC-026014](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L100), [TC-026017](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L101), [TC-026018](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L102), [TC-026021](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L105), [TC-026022](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L106), [TC-026023](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L107), [TC-026024](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L108), [TC-026025](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L109), [TC-026026](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L110), [TC-026027](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L111), [TC-026028](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L112), [TC-026031](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L113), [TC-026046](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L118), [TC-026049](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L119), [TC-026050](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L120), [TC-026053](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L123), [TC-026054](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L124), [TC-026055](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L125), [TC-026056](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L126), [TC-026057](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L127), [TC-026058](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L128), [TC-026059](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L129), [TC-026060](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L130), [TC-026063](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L131), [TC-026078](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L136), [TC-026081](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L137), [TC-026082](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L138), [TC-026085](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L141), [TC-026086](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L142), [TC-026087](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L143), [TC-026088](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L144), [TC-026089](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L145), [TC-026090](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L146), [TC-026091](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L147), [TC-026092](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L148), [TC-026095](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L149), [TC-026110](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L154), [TC-026112](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L155), [TC-026113](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L156), [TC-026116](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L159), [TC-026117](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L160), [TC-026118](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L161), [TC-026119](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L162), [TC-026120](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L163), [TC-026121](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L164), [TC-026122](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L165), [TC-026126](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L166), [TC-026127](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L167), [TC-026142](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L172), [TC-026145](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L173), [TC-026146](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L174), [TC-026149](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L177), [TC-026150](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L178), [TC-026151](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L179), [TC-026152](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L180), [TC-026153](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L181), [TC-026154](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L182), [TC-026155](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L183), [TC-026156](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L184), [TC-026159](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L185), [TC-026160](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L186), [TC-026162](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L187), [TC-026163](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L188), [TC-026165](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L189), [TC-026166](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L190), [TC-026168](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L191), [TC-026169](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L192), [TC-026171](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L193), [TC-026172](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L194), [TC-026174](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L195), [TC-026175](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L196), [TC-026179](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L199), [TC-026180](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L200), [TC-026181](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L201), [TC-026182](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L202), [TC-026183](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L203), [TC-026190](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L210), [TC-026192](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L212), [TC-026194](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L214), [TC-026196](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L216), [TC-026198](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L218), [TC-026202](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L222), [TC-026203](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L223), [TC-026204](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L224), [TC-026205](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L225), [TC-026206](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L226)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-025960](#tc-025960) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L70)) | `blocked_verification` | BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved | Happy path: Purchase/Capture (returns Universal Unique Identifier) -> Purchase Reversal sending Table 029 Universal Unique Identifier | [TD-TC-025960.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025960.step1.purchase.json), [TD-TC-025960.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025960.step2.reversal.json) |
| [TC-025999](#tc-025999) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L95)) | `blocked_verification` | BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved | Happy path: Purchase/Capture approved | [TD-TC-025999.json](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025999.json) |
| [TC-025976](#tc-025976) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L76)) | `blocked_verification` | BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved | Decision table: Purchase/Capture with avs = true | [TD-TC-025976.json](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025976.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-025960 | 1 | test case record [test_cases.jsonl line 70](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L70) → `rule_checks LEG-ENTRY-MODE (step 1)` | `rule_checks LEG-ENTRY-MODE (step 1)` = `null` | Test data does not meet the test case's own rule check LEG-ENTRY-MODE |
| TC-025960 | 2 | test case record [test_cases.jsonl line 70](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L70) → `rule_checks LEG-ENTRY-MODE (step 2)` | `rule_checks LEG-ENTRY-MODE (step 2)` = `null` | Test data does not meet the test case's own rule check LEG-ENTRY-MODE |
| TC-025999 | 1 | test case record [test_cases.jsonl line 95](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L95) → `rule_checks LEG-ENTRY-MODE (step 1)` | `rule_checks LEG-ENTRY-MODE (step 1)` = `null` | Test data does not meet the test case's own rule check LEG-ENTRY-MODE |
| TC-025976 | 1 | test case record [test_cases.jsonl line 76](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L76) → `rule_checks LEG-ENTRY-MODE (step 1)` | `rule_checks LEG-ENTRY-MODE (step 1)` = `null` | Test data does not meet the test case's own rule check LEG-ENTRY-MODE |

### Expected behavior

- Correct the test data (or the rule check) so that the assertion holds.

### Why this is a defect

- The test case asserts 'Appendix J PAN Entry Mode (Table 005 positions 1-2, p.638; follow-on 90 -> 02)' (table_slice_in, expect hold), but in the test data: Table 005 is not sent.

### Acceptance criteria

- Correct the test data (or the rule check) so that the test case's own assertion holds.

<a id="d7"></a>

## Defect 7: 'Different terminal' negative tests use a terminal BUYPASS does not know

**Priority:** Medium · **Kind:** To confirm with BUYPASS / SME · **Test cases:** 1 shown (17 in the run) · **Defect id:** C-07 (also in 27-11 (49 test cases))

<details><summary>All 17 test cases of the run with this defect (click to expand)</summary>

[TC-025902](#tc-025902), [TC-025904](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L16), [TC-025938](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L49), [TC-025940](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L51), [TC-025973](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L73), [TC-025975](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L75), [TC-026011](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L97), [TC-026013](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L99), [TC-026043](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L115), [TC-026045](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L117), [TC-026075](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L133), [TC-026077](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L135), [TC-026107](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L151), [TC-026109](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L153), [TC-026139](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L169), [TC-026141](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L171), [TC-026207](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L227)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-025902](#tc-025902) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L14)) | `pending_sme` | BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Terminal Identifier not matching the original -> declined | [TD-TC-025902.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025902.step1.purchase.json), [TD-TC-025902.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025902.step2.reversal.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-025902 | 2 | [TD-TC-025902.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025902.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821002` | The 'different terminal' is a generated value not set up at BUYPASS |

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

**Test data excerpt - [TC-025902](#tc-025902), step 2, `TD-TC-025902.step2.reversal.json` (selected fields, actual then expected):**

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

## Defect 8: Network token data (Segment 153) is synthesized, and its indicator and length need confirmation

**Priority:** Medium · **Kind:** To confirm with BUYPASS / SME, Awaiting client input / run-time value · **Test cases:** 4 shown (147 in the run) · **Defect id:** I-06, S-03 (new in this run (0 test cases in 27-11))

<details><summary>All 147 test cases of the run with this defect (click to expand)</summary>

[TC-025960](#tc-025960), [TC-025961](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L71), [TC-025972](#tc-025972), [TC-025973](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L73), [TC-025974](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L74), [TC-025975](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L75), [TC-025976](#tc-025976), [TC-025979](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L77), [TC-025980](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L78), [TC-025981](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L79), [TC-025982](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L80), [TC-025983](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L81), [TC-025984](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L82), [TC-025985](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L83), [TC-025986](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L84), [TC-025987](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L85), [TC-025988](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L86), [TC-025989](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L87), [TC-025990](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L88), [TC-025993](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L89), [TC-025994](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L90), [TC-025995](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L91), [TC-025996](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L92), [TC-025997](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L93), [TC-025998](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L94), [TC-025999](#tc-025999), [TC-026010](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L96), [TC-026011](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L97), [TC-026012](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L98), [TC-026013](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L99), [TC-026014](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L100), [TC-026017](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L101), [TC-026018](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L102), [TC-026019](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L103), [TC-026020](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L104), [TC-026021](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L105), [TC-026022](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L106), [TC-026023](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L107), [TC-026024](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L108), [TC-026025](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L109), [TC-026026](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L110), [TC-026027](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L111), [TC-026028](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L112), [TC-026031](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L113), [TC-026042](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L114), [TC-026043](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L115), [TC-026044](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L116), [TC-026045](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L117), [TC-026046](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L118), [TC-026049](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L119), [TC-026050](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L120), [TC-026051](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L121), [TC-026052](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L122), [TC-026053](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L123), [TC-026054](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L124), [TC-026055](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L125), [TC-026056](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L126), [TC-026057](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L127), [TC-026058](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L128), [TC-026059](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L129), [TC-026060](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L130), [TC-026063](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L131), [TC-026074](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L132), [TC-026075](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L133), [TC-026076](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L134), [TC-026077](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L135), [TC-026078](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L136), [TC-026081](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L137), [TC-026082](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L138), [TC-026083](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L139), [TC-026084](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L140), [TC-026085](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L141), [TC-026086](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L142), [TC-026087](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L143), [TC-026088](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L144), [TC-026089](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L145), [TC-026090](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L146), [TC-026091](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L147), [TC-026092](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L148), [TC-026095](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L149), [TC-026106](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L150), [TC-026107](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L151), [TC-026108](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L152), [TC-026109](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L153), [TC-026110](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L154), [TC-026112](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L155), [TC-026113](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L156), [TC-026114](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L157), [TC-026115](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L158), [TC-026116](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L159), [TC-026117](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L160), [TC-026118](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L161), [TC-026119](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L162), [TC-026120](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L163), [TC-026121](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L164), [TC-026122](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L165), [TC-026126](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L166), [TC-026127](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L167), [TC-026138](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L168), [TC-026139](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L169), [TC-026140](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L170), [TC-026141](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L171), [TC-026142](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L172), [TC-026145](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L173), [TC-026146](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L174), [TC-026147](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L175), [TC-026148](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L176), [TC-026149](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L177), [TC-026150](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L178), [TC-026151](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L179), [TC-026152](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L180), [TC-026153](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L181), [TC-026154](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L182), [TC-026155](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L183), [TC-026156](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L184), [TC-026159](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L185), [TC-026160](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L186), [TC-026162](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L187), [TC-026163](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L188), [TC-026165](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L189), [TC-026166](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L190), [TC-026168](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L191), [TC-026169](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L192), [TC-026171](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L193), [TC-026172](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L194), [TC-026174](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L195), [TC-026175](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L196), [TC-026179](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L199), [TC-026180](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L200), [TC-026181](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L201), [TC-026182](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L202), [TC-026183](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L203), [TC-026190](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L210), [TC-026191](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L211), [TC-026192](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L212), [TC-026193](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L213), [TC-026194](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L214), [TC-026195](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L215), [TC-026196](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L216), [TC-026197](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L217), [TC-026198](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L218), [TC-026199](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L219), [TC-026202](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L222), [TC-026203](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L223), [TC-026204](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L224), [TC-026205](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L225), [TC-026206](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L226)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-025960](#tc-025960) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L70)) | `blocked_verification` | BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved | Happy path: Purchase/Capture (returns Universal Unique Identifier) -> Purchase Reversal sending Table 029 Universal Unique Identifier | [TD-TC-025960.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025960.step1.purchase.json), [TD-TC-025960.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025960.step2.reversal.json) |
| [TC-025972](#tc-025972) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L72)) | `blocked_verification` | BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-025972.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025972.step1.purchase.json), [TD-TC-025972.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025972.step2.reversal.json) |
| [TC-025999](#tc-025999) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L95)) | `blocked_verification` | BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved | Happy path: Purchase/Capture approved | [TD-TC-025999.json](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025999.json) |
| [TC-025976](#tc-025976) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L76)) | `blocked_verification` | BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved | Decision table: Purchase/Capture with avs = true | [TD-TC-025976.json](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025976.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-025960 | 1 | [TD-TC-025960.step1.purchase.json line 7](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025960.step1.purchase.json#L7) → `Loyalty Card Data Segment → SegmentLength` | `120` | Loyalty Card Data Segment: length depends on an unclear Field Separator rule |
| TC-025960 | 1 | [TD-TC-025960.step1.purchase.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025960.step1.purchase.json#L27) → `Loyalty Card Data Segment` | `format_synthesis` | Loyalty Card Data Segment: content is synthesized, not client data |
| TC-025960 | 2 | [TD-TC-025960.step2.reversal.json line 7](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025960.step2.reversal.json#L7) → `Loyalty Card Data Segment → SegmentLength` | `120` | Loyalty Card Data Segment: length depends on an unclear Field Separator rule |
| TC-025960 | 2 | [TD-TC-025960.step2.reversal.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025960.step2.reversal.json#L27) → `Loyalty Card Data Segment` | `format_synthesis` | Loyalty Card Data Segment: content is synthesized, not client data |
| TC-025972 | 1 | [TD-TC-025972.step1.purchase.json line 7](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025972.step1.purchase.json#L7) → `Loyalty Card Data Segment → SegmentLength` | `120` | Loyalty Card Data Segment: length depends on an unclear Field Separator rule |
| TC-025972 | 2 | [TD-TC-025972.step2.reversal.json line 7](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025972.step2.reversal.json#L7) → `Loyalty Card Data Segment → SegmentLength` | `120` | Loyalty Card Data Segment: length depends on an unclear Field Separator rule |
| TC-025999 | 1 | [TD-TC-025999.json line 7](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025999.json#L7) → `Loyalty Card Data Segment → SegmentLength` | `120` | Loyalty Card Data Segment: length depends on an unclear Field Separator rule |
| TC-025999 | 1 | [TD-TC-025999.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025999.json#L27) → `Loyalty Card Data Segment` | `format_synthesis` | Loyalty Card Data Segment: content is synthesized, not client data |
| TC-025976 | 1 | [TD-TC-025976.json line 7](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025976.json#L7) → `Loyalty Card Data Segment → SegmentLength` | `120` | Loyalty Card Data Segment: length depends on an unclear Field Separator rule |
| TC-025976 | 1 | [TD-TC-025976.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025976.json#L27) → `Loyalty Card Data Segment` | `format_synthesis` | Loyalty Card Data Segment: content is synthesized, not client data |

### Expected behavior

- Confirm the Field Separator rule of this segment with BUYPASS.
- Client to supply the merchant's loyalty program data and loyalty card; keep the test case out of 'ready' until then.

### Why it matters

- '120' assumes a Field Separator after every field (120). ATL105 reads differently for this segment - Field Separators up to Field 13 only (literal reading of p.238): 118.
- The test case generated the Segment 108 values itself (format_synthesis); they are placeholders, so BUYPASS cannot be expected to approve them. Needed: the merchant's loyalty program data and loyalty card.

**BA explanation:** "The network token was made up by the generator, the token flag says 'token' while the card number is sent in Element 2, and the segment length depends on a Field Separator rule ATL105 does not state clearly."

### Acceptance criteria

- Client supplies a real provisioned token (table 001) with its expiry (table 002).
- BUYPASS confirms which field carries the token when table 004 = Y, and the Segment 153 length rule.

**Specification reference (ATL105, word for word):**

- Section 12.7 Loyalty Card Data Segment, PDF p.238 (printed 12-21): "All fields are separated by Field Separators, with a Field Separator following Field No. 13." ([ATL105 text line 13746](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L13746))
- Section 12.7 Loyalty Card Data Segment, PDF p.238 (printed 12-21): "It has a maximum length of 142 alphanumeric characters" ([ATL105 text line 13743](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L13743))

**Test data excerpt - [TC-025960](#tc-025960), step 1, `TD-TC-025960.step1.purchase.json` (selected fields, actual then expected):**

```jsonc
// actual - line 7
"SegmentLength": "088",
// expected
"SegmentLength": "088",  // S-03: 120 = a Field Separator after every field; other readings of ATL105 give 118 - confirm with BUYPASS
// actual - line 27
"Loyalty Card Data Segment": {
// expected
"Loyalty Card Data Segment": {  // I-06: Client to supply the merchant's loyalty program data and loyalty card; keep the test case out of 'ready' until then.
```

<a id="d9"></a>

## Defect 9: EMV chip data is generated, not captured from a card or simulator

**Priority:** Medium · **Kind:** Awaiting client input / run-time value · **Test cases:** 5 shown (85 in the run) · **Defect id:** I-04 (also in 27-11 (243 test cases))

<details><summary>All 85 test cases of the run with this defect (click to expand)</summary>

[TC-025889](#tc-025889), [TC-025890](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L2), [TC-025891](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L3), [TC-025892](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L4), [TC-025893](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L5), [TC-025894](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L6), [TC-025895](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L7), [TC-025896](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L8), [TC-025897](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L9), [TC-025898](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L10), [TC-025899](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L11), [TC-025900](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L12), [TC-025901](#tc-025901), [TC-025902](#tc-025902), [TC-025903](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L15), [TC-025904](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L16), [TC-025905](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L17), [TC-025906](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L18), [TC-025907](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L19), [TC-025908](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L20), [TC-025909](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L21), [TC-025910](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L22), [TC-025911](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L23), [TC-025912](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L24), [TC-025913](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L25), [TC-025914](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L26), [TC-025915](#tc-025915), [TC-025916](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L28), [TC-025917](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L29), [TC-025918](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L30), [TC-025919](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L31), [TC-025920](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L32), [TC-025921](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L33), [TC-025922](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L34), [TC-025924](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L35), [TC-025925](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L36), [TC-025926](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L37), [TC-025927](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L38), [TC-025928](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L39), [TC-025929](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L40), [TC-025930](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L41), [TC-025931](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L42), [TC-025932](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L43), [TC-025933](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L44), [TC-025934](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L45), [TC-025935](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L46), [TC-025936](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L47), [TC-025937](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L48), [TC-025938](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L49), [TC-025939](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L50), [TC-025940](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L51), [TC-025941](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L52), [TC-025942](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L53), [TC-025943](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L54), [TC-025944](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L55), [TC-025945](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L56), [TC-025946](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L57), [TC-025947](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L58), [TC-025948](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L59), [TC-025949](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L60), [TC-025950](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L61), [TC-025951](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L62), [TC-025952](#tc-025952), [TC-025953](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L64), [TC-025954](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L65), [TC-025955](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L66), [TC-025956](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L67), [TC-025957](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L68), [TC-025959](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L69), [TC-026177](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L197), [TC-026178](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L198), [TC-026184](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L204), [TC-026185](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L205), [TC-026186](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L206), [TC-026187](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L207), [TC-026188](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L208), [TC-026189](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L209), [TC-026200](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L220), [TC-026201](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L221), [TC-026208](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L228), [TC-026209](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L229), [TC-026210](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L230), [TC-026212](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L231), [TC-026213](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L232), [TC-026215](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L233)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-025901](#tc-025901) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L13)) | `pending_sme` | BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-025901.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025901.step1.purchase.json), [TD-TC-025901.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025901.step2.reversal.json) |
| [TC-025915](#tc-025915) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L27)) | `pending_sme` | BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture -> Purchase Reversal -> Totals Request | [TD-TC-025915.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025915.step1.purchase.json), [TD-TC-025915.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025915.step2.reversal.json), [TD-TC-025915.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025915.step3.totals.json) |
| [TC-025952](#tc-025952) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L63)) | `pending_sme` | BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture -> Purchase Reversal -> Totals Request | [TD-TC-025952.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025952.step1.purchase.json), [TD-TC-025952.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025952.step2.reversal.json), [TD-TC-025952.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025952.step3.totals.json) |
| [TC-025889](#tc-025889) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L1)) | `pending_sme` | BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved | Happy path: Purchase/Capture approved | [TD-TC-025889.json](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025889.json) |
| [TC-025902](#tc-025902) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L14)) | `pending_sme` | BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Terminal Identifier not matching the original -> declined | [TD-TC-025902.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025902.step1.purchase.json), [TD-TC-025902.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025902.step2.reversal.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-025901 | - | [TD-TC-025901.step1.purchase.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025901.step1.purchase.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-025901 | - | [TD-TC-025901.step1.purchase.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025901.step1.purchase.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=42D14428CD8A907A, 9F36=08C6, 9F37=B3D283D9, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-025915 | - | [TD-TC-025915.step1.purchase.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025915.step1.purchase.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-025915 | - | [TD-TC-025915.step1.purchase.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025915.step1.purchase.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=151651F20ADF8248, 9F36=E4D1, 9F37=79E348B1, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-025952 | - | [TD-TC-025952.step1.purchase.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025952.step1.purchase.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-025952 | - | [TD-TC-025952.step1.purchase.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025952.step1.purchase.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=B5D98AFE01B914FF, 9F36=21D1, 9F37=DB3194B1, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-025952 | - | [TD-TC-025952.step1.purchase.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025952.step1.purchase.json#L54) → `EMV Request Data Segment → EMVChipData` | `22 tags, CVM 9F34 = 5E0302` | Contactless chip data reuses the contact tag set |
| TC-025889 | - | [TD-TC-025889.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025889.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-025889 | - | [TD-TC-025889.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025889.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=03D192FD0C9D4A64, 9F36=BAFA, 9F37=DCB82DEB, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-025902 | - | [TD-TC-025902.step1.purchase.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025902.step1.purchase.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-025902 | - | [TD-TC-025902.step1.purchase.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025902.step1.purchase.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=BFC88F4A31515388, 9F36=CB00, 9F37=90365DEC, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |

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

## Defect 10: Expected Response Code not stated for a step, or several codes accepted

**Priority:** Medium · **Kind:** Test case issue to correct · **Test cases:** 3 shown (79 in the run) · **Defect id:** C-04 (also in 27-11 (299 test cases))

<details><summary>All 79 test cases of the run with this defect (click to expand)</summary>

[TC-025908](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L20), [TC-025909](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L21), [TC-025910](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L22), [TC-025912](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L24), [TC-025913](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L25), [TC-025914](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L26), [TC-025915](#tc-025915), [TC-025945](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L56), [TC-025946](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L57), [TC-025947](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L58), [TC-025949](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L60), [TC-025950](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L61), [TC-025951](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L62), [TC-025952](#tc-025952), [TC-025960](#tc-025960), [TC-025979](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L77), [TC-025980](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L78), [TC-025981](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L79), [TC-025983](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L81), [TC-025984](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L82), [TC-025985](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L83), [TC-025986](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L84), [TC-025996](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L92), [TC-025997](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L93), [TC-025998](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L94), [TC-026017](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L101), [TC-026018](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L102), [TC-026019](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L103), [TC-026021](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L105), [TC-026022](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L106), [TC-026023](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L107), [TC-026024](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L108), [TC-026049](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L119), [TC-026050](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L120), [TC-026051](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L121), [TC-026053](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L123), [TC-026054](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L124), [TC-026055](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L125), [TC-026056](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L126), [TC-026081](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L137), [TC-026082](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L138), [TC-026083](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L139), [TC-026085](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L141), [TC-026086](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L142), [TC-026087](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L143), [TC-026088](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L144), [TC-026112](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L155), [TC-026113](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L156), [TC-026114](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L157), [TC-026116](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L159), [TC-026117](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L160), [TC-026118](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L161), [TC-026119](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L162), [TC-026145](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L173), [TC-026146](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L174), [TC-026147](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L175), [TC-026149](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L177), [TC-026150](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L178), [TC-026151](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L179), [TC-026152](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L180), [TC-026159](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L185), [TC-026160](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L186), [TC-026162](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L187), [TC-026163](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L188), [TC-026165](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L189), [TC-026166](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L190), [TC-026168](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L191), [TC-026169](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L192), [TC-026171](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L193), [TC-026172](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L194), [TC-026174](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L195), [TC-026175](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L196), [TC-026185](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L205), [TC-026188](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L208), [TC-026191](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L211), [TC-026193](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L213), [TC-026195](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L215), [TC-026197](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L217), [TC-026199](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L219)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-025960](#tc-025960) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L70)) | `blocked_verification` | BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved | Happy path: Purchase/Capture (returns Universal Unique Identifier) -> Purchase Reversal sending Table 029 Universal Unique Identifier | [TD-TC-025960.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025960.step1.purchase.json), [TD-TC-025960.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025960.step2.reversal.json) |
| [TC-025915](#tc-025915) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L27)) | `pending_sme` | BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture -> Purchase Reversal -> Totals Request | [TD-TC-025915.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025915.step1.purchase.json), [TD-TC-025915.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025915.step2.reversal.json), [TD-TC-025915.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025915.step3.totals.json) |
| [TC-025952](#tc-025952) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L63)) | `pending_sme` | BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture -> Purchase Reversal -> Totals Request | [TD-TC-025952.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025952.step1.purchase.json), [TD-TC-025952.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025952.step2.reversal.json), [TD-TC-025952.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025952.step3.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-025960 | - | test case record [test_cases.jsonl line 70](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L70) → `expected_response.response_code (step 2)` | `expected_response.response_code (step 2)` = `null` | The test case accepts several Response Codes instead of one |
| TC-025915 | - | test case record [test_cases.jsonl line 27](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L27) → `step 2 expected_response` | `step 2 expected_response` = `null` | The test case does not state the expected Response Code |
| TC-025952 | - | test case record [test_cases.jsonl line 63](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L63) → `step 2 expected_response` | `step 2 expected_response` = `null` | The test case does not state the expected Response Code |

### Expected behavior

- State the one expected Response Code for this transaction type (from BUYPASS or a reference run).
- State the expected Response Code for this transaction type (from BUYPASS or a reference run).

### Why it matters

- The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns.
- The expected response is left open ('?'), so a run cannot pass or fail on the Response Code. Element 83 has a separate approval code for each kind of transaction.

### Acceptance criteria

- State the expected Response Code (from BUYPASS or a reference run).

**Specification reference (ATL105, word for word):**

- Element 83 Response Code (Chapter 13), PDF p.404 (printed 13-64): "0 Approved—Purchase/Capture" ([ATL105 text line 23207](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L23207))
- Element 83 Response Code (Chapter 13), PDF p.404 (printed 13-64): "2 Approved—Authorization only" ([ATL105 text line 23210](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L23210))

<a id="d11"></a>

## Defect 11: Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value)

**Priority:** Medium · **Kind:** Awaiting client input / run-time value · **Test cases:** 9 shown (233 in the run) · **Defect id:** I-12 (also in 27-11 (102 test cases))

<details><summary>All 233 test cases of the run with this defect (click to expand)</summary>

[TC-025889](#tc-025889), [TC-025890](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L2), [TC-025891](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L3), [TC-025892](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L4), [TC-025893](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L5), [TC-025894](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L6), [TC-025895](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L7), [TC-025896](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L8), [TC-025897](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L9), [TC-025898](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L10), [TC-025899](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L11), [TC-025900](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L12), [TC-025901](#tc-025901), [TC-025902](#tc-025902), [TC-025903](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L15), [TC-025904](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L16), [TC-025905](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L17), [TC-025906](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L18), [TC-025907](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L19), [TC-025908](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L20), [TC-025909](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L21), [TC-025910](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L22), [TC-025911](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L23), [TC-025912](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L24), [TC-025913](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L25), [TC-025914](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L26), [TC-025915](#tc-025915), [TC-025916](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L28), [TC-025917](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L29), [TC-025918](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L30), [TC-025919](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L31), [TC-025920](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L32), [TC-025921](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L33), [TC-025922](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L34), [TC-025924](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L35), [TC-025925](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L36), [TC-025926](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L37), [TC-025927](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L38), [TC-025928](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L39), [TC-025929](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L40), [TC-025930](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L41), [TC-025931](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L42), [TC-025932](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L43), [TC-025933](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L44), [TC-025934](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L45), [TC-025935](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L46), [TC-025936](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L47), [TC-025937](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L48), [TC-025938](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L49), [TC-025939](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L50), [TC-025940](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L51), [TC-025941](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L52), [TC-025942](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L53), [TC-025943](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L54), [TC-025944](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L55), [TC-025945](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L56), [TC-025946](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L57), [TC-025947](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L58), [TC-025948](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L59), [TC-025949](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L60), [TC-025950](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L61), [TC-025951](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L62), [TC-025952](#tc-025952), [TC-025953](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L64), [TC-025954](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L65), [TC-025955](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L66), [TC-025956](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L67), [TC-025957](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L68), [TC-025959](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L69), [TC-025960](#tc-025960), [TC-025961](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L71), [TC-025972](#tc-025972), [TC-025973](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L73), [TC-025974](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L74), [TC-025975](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L75), [TC-025976](#tc-025976), [TC-025979](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L77), [TC-025980](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L78), [TC-025981](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L79), [TC-025982](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L80), [TC-025983](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L81), [TC-025984](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L82), [TC-025985](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L83), [TC-025986](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L84), [TC-025987](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L85), [TC-025988](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L86), [TC-025989](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L87), [TC-025990](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L88), [TC-025993](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L89), [TC-025994](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L90), [TC-025995](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L91), [TC-025996](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L92), [TC-025997](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L93), [TC-025998](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L94), [TC-025999](#tc-025999), [TC-026010](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L96), [TC-026011](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L97), [TC-026012](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L98), [TC-026013](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L99), [TC-026014](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L100), [TC-026017](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L101), [TC-026018](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L102), [TC-026019](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L103), [TC-026020](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L104), [TC-026021](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L105), [TC-026022](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L106), [TC-026023](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L107), [TC-026024](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L108), [TC-026025](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L109), [TC-026026](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L110), [TC-026027](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L111), [TC-026028](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L112), [TC-026031](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L113), [TC-026042](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L114), [TC-026043](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L115), [TC-026044](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L116), [TC-026045](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L117), [TC-026046](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L118), [TC-026049](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L119), [TC-026050](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L120), [TC-026051](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L121), [TC-026052](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L122), [TC-026053](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L123), [TC-026054](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L124), [TC-026055](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L125), [TC-026056](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L126), [TC-026057](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L127), [TC-026058](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L128), [TC-026059](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L129), [TC-026060](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L130), [TC-026063](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L131), [TC-026074](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L132), [TC-026075](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L133), [TC-026076](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L134), [TC-026077](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L135), [TC-026078](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L136), [TC-026081](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L137), [TC-026082](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L138), [TC-026083](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L139), [TC-026084](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L140), [TC-026085](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L141), [TC-026086](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L142), [TC-026087](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L143), [TC-026088](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L144), [TC-026089](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L145), [TC-026090](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L146), [TC-026091](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L147), [TC-026092](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L148), [TC-026095](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L149), [TC-026106](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L150), [TC-026107](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L151), [TC-026108](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L152), [TC-026109](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L153), [TC-026110](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L154), [TC-026112](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L155), [TC-026113](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L156), [TC-026114](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L157), [TC-026115](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L158), [TC-026116](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L159), [TC-026117](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L160), [TC-026118](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L161), [TC-026119](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L162), [TC-026120](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L163), [TC-026121](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L164), [TC-026122](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L165), [TC-026126](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L166), [TC-026127](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L167), [TC-026138](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L168), [TC-026139](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L169), [TC-026140](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L170), [TC-026141](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L171), [TC-026142](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L172), [TC-026145](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L173), [TC-026146](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L174), [TC-026147](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L175), [TC-026148](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L176), [TC-026149](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L177), [TC-026150](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L178), [TC-026151](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L179), [TC-026152](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L180), [TC-026153](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L181), [TC-026154](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L182), [TC-026155](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L183), [TC-026156](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L184), [TC-026159](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L185), [TC-026160](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L186), [TC-026162](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L187), [TC-026163](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L188), [TC-026165](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L189), [TC-026166](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L190), [TC-026168](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L191), [TC-026169](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L192), [TC-026171](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L193), [TC-026172](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L194), [TC-026174](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L195), [TC-026175](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L196), [TC-026177](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L197), [TC-026178](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L198), [TC-026179](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L199), [TC-026180](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L200), [TC-026181](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L201), [TC-026182](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L202), [TC-026183](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L203), [TC-026184](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L204), [TC-026185](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L205), [TC-026186](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L206), [TC-026187](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L207), [TC-026188](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L208), [TC-026189](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L209), [TC-026190](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L210), [TC-026191](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L211), [TC-026192](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L212), [TC-026193](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L213), [TC-026194](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L214), [TC-026195](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L215), [TC-026196](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L216), [TC-026197](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L217), [TC-026198](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L218), [TC-026199](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L219), [TC-026200](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L220), [TC-026201](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L221), [TC-026202](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L222), [TC-026203](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L223), [TC-026204](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L224), [TC-026205](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L225), [TC-026206](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L226), [TC-026208](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L228), [TC-026209](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L229), [TC-026210](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L230), [TC-026212](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L231), [TC-026213](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L232), [TC-026215](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L233), [TC-026216](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L234)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-025960](#tc-025960) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L70)) | `blocked_verification` | BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved | Happy path: Purchase/Capture (returns Universal Unique Identifier) -> Purchase Reversal sending Table 029 Universal Unique Identifier | [TD-TC-025960.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025960.step1.purchase.json), [TD-TC-025960.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025960.step2.reversal.json) |
| [TC-025901](#tc-025901) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L13)) | `pending_sme` | BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-025901.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025901.step1.purchase.json), [TD-TC-025901.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025901.step2.reversal.json) |
| [TC-025972](#tc-025972) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L72)) | `blocked_verification` | BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-025972.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025972.step1.purchase.json), [TD-TC-025972.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025972.step2.reversal.json) |
| [TC-025915](#tc-025915) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L27)) | `pending_sme` | BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture -> Purchase Reversal -> Totals Request | [TD-TC-025915.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025915.step1.purchase.json), [TD-TC-025915.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025915.step2.reversal.json), [TD-TC-025915.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025915.step3.totals.json) |
| [TC-025952](#tc-025952) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L63)) | `pending_sme` | BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture -> Purchase Reversal -> Totals Request | [TD-TC-025952.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025952.step1.purchase.json), [TD-TC-025952.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025952.step2.reversal.json), [TD-TC-025952.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025952.step3.totals.json) |
| [TC-025889](#tc-025889) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L1)) | `pending_sme` | BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved | Happy path: Purchase/Capture approved | [TD-TC-025889.json](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025889.json) |
| [TC-025999](#tc-025999) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L95)) | `blocked_verification` | BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved | Happy path: Purchase/Capture approved | [TD-TC-025999.json](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025999.json) |
| [TC-025902](#tc-025902) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L14)) | `pending_sme` | BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Terminal Identifier not matching the original -> declined | [TD-TC-025902.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025902.step1.purchase.json), [TD-TC-025902.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025902.step2.reversal.json) |
| [TC-025976](#tc-025976) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L76)) | `blocked_verification` | BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved | Decision table: Purchase/Capture with avs = true | [TD-TC-025976.json](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025976.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-025960 | 1 | [TD-TC-025960.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025960.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | `5560943194688547` | Declared stand-in (awaiting_client_value): Account Number |
| TC-025960 | 1 | [TD-TC-025960.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025960.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `31031019593388021110` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-025960 | 1 | [TD-TC-025960.step1.purchase.json line 40](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025960.step1.purchase.json#L40) → `Loyalty Card Data Segment → LoyaltyTrack2Data` | `25053942068204728356593852548325402785` | Declared stand-in (awaiting_client_value): Loyalty Track 2 Data |
| TC-025960 | 2 | [TD-TC-025960.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025960.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | `5560943194688547` | Declared stand-in (awaiting_client_value): Account Number |
| TC-025960 | 2 | [TD-TC-025960.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025960.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `3103` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-025960 | 2 | [TD-TC-025960.step2.reversal.json line 40](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025960.step2.reversal.json#L40) → `Loyalty Card Data Segment → LoyaltyTrack2Data` | `19375874138676354238218895019277009243` | Declared stand-in (awaiting_client_value): Loyalty Track 2 Data |
| TC-025901 | 1 | [TD-TC-025901.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025901.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | `5567770827052574` | Declared stand-in (awaiting_client_value): Account Number |
| TC-025901 | 1 | [TD-TC-025901.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025901.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `31102010637596204910` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-025901 | 2 | [TD-TC-025901.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025901.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | `5567770827052574` | Declared stand-in (awaiting_client_value): Account Number |
| TC-025901 | 2 | [TD-TC-025901.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025901.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `3110` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-025972 | 1 | [TD-TC-025972.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025972.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | `5561608126061068` | Declared stand-in (awaiting_client_value): Account Number |
| TC-025972 | 1 | [TD-TC-025972.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025972.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `28041011454271708010` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-025972 | 1 | [TD-TC-025972.step1.purchase.json line 40](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025972.step1.purchase.json#L40) → `Loyalty Card Data Segment → LoyaltyTrack2Data` | `81841433859825561229438965383711143639` | Declared stand-in (awaiting_client_value): Loyalty Track 2 Data |
| TC-025972 | 2 | [TD-TC-025972.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025972.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | `5561608126061068` | Declared stand-in (awaiting_client_value): Account Number |
| TC-025972 | 2 | [TD-TC-025972.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025972.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `2804` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-025972 | 2 | [TD-TC-025972.step2.reversal.json line 40](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025972.step2.reversal.json#L40) → `Loyalty Card Data Segment → LoyaltyTrack2Data` | `75407556969287018416743155861645923239` | Declared stand-in (awaiting_client_value): Loyalty Track 2 Data |
| TC-025915 | 1 | [TD-TC-025915.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025915.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | `5560849898377990` | Declared stand-in (awaiting_client_value): Account Number |
| TC-025915 | 1 | [TD-TC-025915.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025915.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `30042010917726595710` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-025915 | 2 | [TD-TC-025915.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025915.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | `5560849898377990` | Declared stand-in (awaiting_client_value): Account Number |
| TC-025915 | 2 | [TD-TC-025915.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025915.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `3004` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-025952 | 1 | [TD-TC-025952.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025952.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | `5567014651899671` | Declared stand-in (awaiting_client_value): Account Number |
| TC-025952 | 1 | [TD-TC-025952.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025952.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `32122011269196562610` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-025952 | 2 | [TD-TC-025952.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025952.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | `5567014651899671` | Declared stand-in (awaiting_client_value): Account Number |
| TC-025952 | 2 | [TD-TC-025952.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025952.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `3212` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| + 4 more with the same kind of finding: [TC-025889](#tc-025889), [TC-025999](#tc-025999), [TC-025902](#tc-025902), [TC-025976](#tc-025976) | | | | |

### Expected behavior

- Client to supply the value; recalculate the segment length when it is filled in.

### Why it matters

- Declared stand-in: test_data_meta/TD-TC-025960.step1.purchase.meta.json lists AccountNumber = '5560943194688547' as awaiting_client_value. The validator reported D-06 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5560943194688547'.
- Declared stand-in: test_data_meta/TD-TC-025960.step1.purchase.meta.json lists CardDiscretionaryBlockData = '31031019593388021110' as awaiting_client_value (replaced by data read from the card (p.371) of the client's test card, together with its Account Number). The validator reported D-06 X_TD_DIFFERS_FROM_TC: Card Discretionary Block Data is sent although the test case omits it - The test case leaves Card Discretionary Block Data out (method awaiting_client_value), but the file sends '31031019593388021110'.
- Declared stand-in: test_data_meta/TD-TC-025960.step1.purchase.meta.json lists LoyaltyTrack2Data = '25053942068204728356593852548325402785' as awaiting_client_value. The validator reported D-06 X_TD_DIFFERS_FROM_TC: Loyalty Track 2 Data is sent although the test case omits it - The test case leaves Loyalty Track 2 Data out (method awaiting_client_value), but the file sends '25053942068204728356593852548325402785'.
- Declared stand-in: test_data_meta/TD-TC-025960.step2.reversal.meta.json lists AccountNumber = '5560943194688547' as awaiting_client_value. The validator reported D-06 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5560943194688547'.
- Declared stand-in: test_data_meta/TD-TC-025960.step2.reversal.meta.json lists CardDiscretionaryBlockData = '3103' as awaiting_client_value (replaced by expiration date YYMM (follow-on, p.105) of the client's test card, together with its Account Number). The validator reported D-06 X_TD_DIFFERS_FROM_TC: Card Discretionary Block Data is sent although the test case omits it - The test case leaves Card Discretionary Block Data out (method awaiting_client_value), but the file sends '3103'.
- Declared stand-in: test_data_meta/TD-TC-025960.step2.reversal.meta.json lists LoyaltyTrack2Data = '19375874138676354238218895019277009243' as awaiting_client_value. The validator reported D-06 X_TD_DIFFERS_FROM_TC: Loyalty Track 2 Data is sent although the test case omits it - The test case leaves Loyalty Track 2 Data out (method awaiting_client_value), but the file sends '19375874138676354238218895019277009243'.
- Declared stand-in: test_data_meta/TD-TC-025889.meta.json lists AccountNumber = '5533294894393242' as awaiting_client_value. The validator reported D-06 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5533294894393242'.
- Declared stand-in: test_data_meta/TD-TC-025889.meta.json lists CardDiscretionaryBlockData = '29022013975403846910' as awaiting_client_value (replaced by data read from the card (p.371) of the client's test card, together with its Account Number). The validator reported D-06 X_TD_DIFFERS_FROM_TC: Card Discretionary Block Data is sent although the test case omits it - The test case leaves Card Discretionary Block Data out (method awaiting_client_value), but the file sends '29022013975403846910'.
- Declared stand-in: test_data_meta/TD-TC-025999.meta.json lists LoyaltyTrack2Data = '86285219914398551246169768944025667548' as awaiting_client_value. The validator reported D-06 X_TD_DIFFERS_FROM_TC: Loyalty Track 2 Data is sent although the test case omits it - The test case leaves Loyalty Track 2 Data out (method awaiting_client_value), but the file sends '86285219914398551246169768944025667548'.

### Acceptance criteria

- Client to supply the value; recalculate the segment length when it is filled in.

**Test data excerpt - [TC-025960](#tc-025960), step 1, `TD-TC-025960.step1.purchase.json` (selected fields, actual then expected):**

```jsonc
// actual - line 14
"AccountNumber": "5560943194688547",
// expected
"AccountNumber": "5560943194688547",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
// actual - line 15
"CardDiscretionaryBlockData": "31031019593388021110",
// expected
"CardDiscretionaryBlockData": "31031019593388021110",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
// actual - line 40
"LoyaltyTrack2Data": "25053942068204728356593852548325402785",
// expected
"LoyaltyTrack2Data": "25053942068204728356593852548325402785",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
```

<a id="d12"></a>

## Defect 12: Totals Request device versions are generated placeholders

**Priority:** Medium · **Kind:** Awaiting client input / run-time value · **Test cases:** 2 shown (22 in the run) · **Defect id:** I-05 (also in 27-11 (74 test cases))

<details><summary>All 22 test cases of the run with this defect (click to expand)</summary>

[TC-025915](#tc-025915), [TC-025916](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L28), [TC-025952](#tc-025952), [TC-025953](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L64), [TC-025986](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L84), [TC-025987](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L85), [TC-026024](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L108), [TC-026025](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L109), [TC-026056](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L126), [TC-026057](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L127), [TC-026088](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L144), [TC-026089](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L145), [TC-026119](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L162), [TC-026120](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L163), [TC-026152](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L180), [TC-026153](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L181), [TC-026160](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L186), [TC-026163](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L188), [TC-026166](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L190), [TC-026169](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L192), [TC-026172](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L194), [TC-026175](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L196)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-025915](#tc-025915) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L27)) | `pending_sme` | BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture -> Purchase Reversal -> Totals Request | [TD-TC-025915.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025915.step1.purchase.json), [TD-TC-025915.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025915.step2.reversal.json), [TD-TC-025915.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025915.step3.totals.json) |
| [TC-025952](#tc-025952) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L63)) | `pending_sme` | BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture -> Purchase Reversal -> Totals Request | [TD-TC-025952.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025952.step1.purchase.json), [TD-TC-025952.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025952.step2.reversal.json), [TD-TC-025952.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025952.step3.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-025915 | 3 | [TD-TC-025915.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025915.step3.totals.json#L5) → `Totals Data Segment` | `REXCJU5R, GZHE3U6N, 7PGHTZ5S` | The device version fields of the Totals Request are generated values |
| TC-025952 | 3 | [TD-TC-025952.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025952.step3.totals.json#L5) → `Totals Data Segment` | `3IWVAMN9, SZUFD4V8, W0INC13T` | The device version fields of the Totals Request are generated values |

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

**Test data excerpt - [TC-025915](#tc-025915), step 3, `TD-TC-025915.step3.totals.json` (selected fields, actual then expected):**

```jsonc
// actual - line 5
"Totals Data Segment": {
// expected
"Totals Data Segment": {  // I-05: Use the versions of the certified device that runs the test.; D-01: Leave out the CC bucket and send Grand Total 00000000
```

<a id="d13"></a>

## Defect 13: Same request as another test case (difference only on the device / response side)

**Priority:** Medium · **Kind:** To confirm with BUYPASS / SME · **Test cases:** 1 shown (6 in the run) · **Defect id:** C-08 (new in this run (0 test cases in 27-11))

<details><summary>All 6 test cases of the run with this defect (click to expand)</summary>

[TC-025976](#tc-025976), [TC-026014](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L100), [TC-026046](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L118), [TC-026078](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L136), [TC-026110](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L154), [TC-026142](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L172)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-025976](#tc-025976) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L76)) | `blocked_verification` | BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved | Decision table: Purchase/Capture with avs = true | [TD-TC-025976.json](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025976.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-025976 | 1 | TD-TC-025976.json vs TD-TC-025961.json | `expected 4 vs 0` | Same request as TC-025961 (BR33_TS3_TC2) |

### Expected behavior

- Check the difference on the device / in the response; optionally use another card.

### Why it matters

- Apart from the Sequence Number the message is identical to TC-025961 (all segments compared). TC-025961 expects 0; this test expects 4. What makes the two tests different is not in the message sent to BUYPASS.

### Acceptance criteria

- Check the difference on the device or in the response; optionally use another card.

<a id="d14"></a>

## Defect 14: ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context

**Priority:** Low · **Kind:** Citation issue · **Test cases:** 2 shown (28 in the run) · **Defect id:** Q-03 (also in 27-11 (95 test cases))

<details><summary>All 28 test cases of the run with this defect (click to expand)</summary>

[TC-025890](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L2), [TC-025896](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L8), [TC-025897](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L9), [TC-025905](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L17), [TC-025926](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L37), [TC-025932](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L43), [TC-025933](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L44), [TC-025941](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L52), [TC-025961](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L71), [TC-025976](#tc-025976), [TC-025999](#tc-025999), [TC-026014](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L100), [TC-026031](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L113), [TC-026046](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L118), [TC-026063](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L131), [TC-026078](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L136), [TC-026095](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L149), [TC-026110](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L154), [TC-026127](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L167), [TC-026142](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L172), [TC-026207](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L227), [TC-026208](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L228), [TC-026209](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L229), [TC-026210](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L230), [TC-026212](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L231), [TC-026213](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L232), [TC-026215](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L233), [TC-026216](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L234)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-025999](#tc-025999) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L95)) | `blocked_verification` | BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved | Happy path: Purchase/Capture approved | [TD-TC-025999.json](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025999.json) |
| [TC-025976](#tc-025976) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L76)) | `blocked_verification` | BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved | Decision table: Purchase/Capture with avs = true | [TD-TC-025976.json](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025976.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-025999 | - | test case record [test_cases.jsonl line 95](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L95) → `spec_basis[7]` | `spec_basis[7]` = `p.153: "stored credential POS Entry Mode value of '10'"` | The quote cited for p.153 is not word-for-word in ATL105 |
| TC-025999 | - | test case record [test_cases.jsonl line 95](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L95) → `spec_basis[19]` | `spec_basis[19]` = p.583: "Value Description 1 Final transaction amount may change on EMV transactions only Country Subdivision Field Attributes Description Table n3 Fixed value:" | The quote cited for p.583 is not word-for-word in ATL105 |
| TC-025976 | - | test case record [test_cases.jsonl line 76](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L76) → `spec_basis[0]` | `spec_basis[0]` = p.622: "Table Data The Service Location Country Code must be present for all transactions when different from the location identified in the Acceptor Country Code." | The quote cited for p.622 is not word-for-word in ATL105 |
| TC-025976 | - | test case record [test_cases.jsonl line 76](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L76) → `spec_basis[1]` | `spec_basis[1]` = p.632: "0 = False 1 = True Sub Table ID "04" Local Tax Included Indicator Field Attributes Description Sub-Table an2 Fixed Value:" | The quote cited for p.632 is not word-for-word in ATL105 |
| TC-025976 | - | test case record [test_cases.jsonl line 76](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L76) → `spec_basis[2]` | `spec_basis[2]` = p.633: "Sub Table ID "10" Other Tax Included Indicator Field Attributes Description Sub-Table an2 Fixed Value:" | The quote cited for p.633 is not word-for-word in ATL105 |

### Expected behavior

- Quote the text exactly as it appears on the page.

### Why it matters

- The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form.
- The test case quotes "0 = False 1 = True Sub Table ID "04" Local Tax Included Indicator Field Attributes Description Sub-Table an2 Fixed Value:" for p.632. Not word-for-word: all its words are on the cited page, but not in this form.

**BA explanation:** "Some quotes the generator wrote into the test cases cite the wrong page, give no page, or are not ATL105 text. They do not change the request, but a reviewer following the citation will not find the rule."

### Acceptance criteria

- Every spec_basis quote is ATL105 text, word for word, on the cited page and about this transaction.

<a id="not-defects"></a>

## Not defects (shown so they are not raised again)

One row per kind of finding with its first example; each test case section below lists its own.

| Kind | Finding (first example) | Test cases | Actual | Where | Why it is correct |
|---|---|---|---|---|---|
| Information | Join Account Number and expiry with '=' in the wire message | [TC-025901](#tc-025901), [TC-025915](#tc-025915), [TC-025952](#tc-025952), [TC-025902](#tc-025902) | `5567770827052574 / 3110` | [TD-TC-025901.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025901.step2.reversal.json#L14), [TD-TC-025901.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025901.step2.reversal.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5567770827052574=3110. No change in the test data. |
| Intended violation of a negative test (correct) | Step 2: same sequence number as the original - check failed | [TC-025901](#tc-025901) | `000002` | [TD-TC-025901.step2.reversal.json line 22](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025901.step2.reversal.json#L22) → `Standard Message Data Segment → SequenceNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `259011`). |
| Intended violation of a negative test (correct) | Step 2: same terminal as the original - check failed | [TC-025902](#tc-025902) | `JX41894821002` | [TD-TC-025902.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025902.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `JX41894821001`). |

<a id="test-data"></a>

## Test data - actual and expected, per test case

For each test case: its findings (actual value, where it is, what it should be), the test data as delivered (click to expand) and the expected test data - the same file with every change; each changed line ends with a `//` comment naming the defect id. Values in `<...>` must come from the client, BUYPASS or the previous response.

<a id="tc-025960"></a>

### TC-025960 (BR33_TS3_TC1) - Happy path: Purchase/Capture (returns Universal Unique Identifier) -> Purchase Reversal sending Table 029 Universal Unique Identifier

**Test name:** BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved. **What the test does:** step 1 sends `0040` (POS Purchase/Capture), expected Response Code `0`; step 2 sends `8040` (Purchase reversal), expected Response Code 0/2.

**Status:** `blocked_verification` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 70](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L70) · **Every field against ATL105:** [Result_MD_Folder/TC-025960.md](Result_MD_Folder/TC-025960.md) · **Step-by-step guide:** [TC-025960-Manual-Validation.md](Manual%20Validation/TC-025960-Manual-Validation.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | The file is not a Financial Transaction Request | Test data defect | `Loyalty Card Transaction Request` | TD-TC-025960.step1.purchase.json | Regenerate the test data file. |
| D-11 | The file is not a Financial Transaction Request | Test data defect | `Loyalty Card Transaction Request` | TD-TC-025960.step2.reversal.json | Regenerate the test data file. |
| D-07 | Test data does not meet the test case's own rule check LEG-ENTRY-MODE | Test data defect | `rule_checks LEG-ENTRY-MODE (step 1)` = `null` | test case record [test_cases.jsonl line 70](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L70) → `rule_checks LEG-ENTRY-MODE (step 1)` | Correct the test data (or the rule check) so that the assertion holds. |
| D-07 | Test data does not meet the test case's own rule check LEG-ENTRY-MODE | Test data defect | `rule_checks LEG-ENTRY-MODE (step 2)` = `null` | test case record [test_cases.jsonl line 70](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L70) → `rule_checks LEG-ENTRY-MODE (step 2)` | Correct the test data (or the rule check) so that the assertion holds. |
| C-10 | The test claims Table 029 Universal Unique Identifier but the request does not send it | Test case defect | `Segment 111 tables sent: ` | [TD-TC-025960.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025960.step1.purchase.json) → `Variable Information Data Segment` | Add Table 029 to Segment 111 with the data its Appendix I layout requires and recalculate the Segment 111 length - or keep the test out of 'ready' with the missing data named as an open item. |
| C-04 | The test case accepts several Response Codes instead of one | Test case issue to correct | `expected_response.response_code (step 2)` = `null` | test case record [test_cases.jsonl line 70](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L70) → `expected_response.response_code (step 2)` | State the one expected Response Code for this transaction type (from BUYPASS or a reference run). |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5560943194688547` | [TD-TC-025960.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025960.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `31031019593388021110` | [TD-TC-025960.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025960.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Loyalty Track 2 Data | Awaiting client input / run-time value | `25053942068204728356593852548325402785` | [TD-TC-025960.step1.purchase.json line 40](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025960.step1.purchase.json#L40) → `Loyalty Card Data Segment → LoyaltyTrack2Data` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5560943194688547` | [TD-TC-025960.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025960.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `3103` | [TD-TC-025960.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025960.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Loyalty Track 2 Data | Awaiting client input / run-time value | `19375874138676354238218895019277009243` | [TD-TC-025960.step2.reversal.json line 40](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025960.step2.reversal.json#L40) → `Loyalty Card Data Segment → LoyaltyTrack2Data` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-06 | Loyalty Card Data Segment: content is synthesized, not client data | Awaiting client input / run-time value | `format_synthesis` | [TD-TC-025960.step1.purchase.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025960.step1.purchase.json#L27) → `Loyalty Card Data Segment` | Client to supply the merchant's loyalty program data and loyalty card; keep the test case out of 'ready' until then. |
| I-06 | Loyalty Card Data Segment: content is synthesized, not client data | Awaiting client input / run-time value | `format_synthesis` | [TD-TC-025960.step2.reversal.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025960.step2.reversal.json#L27) → `Loyalty Card Data Segment` | Client to supply the merchant's loyalty program data and loyalty card; keep the test case out of 'ready' until then. |
| S-03 | Loyalty Card Data Segment: length depends on an unclear Field Separator rule | To confirm with BUYPASS / SME | `120` | [TD-TC-025960.step1.purchase.json line 7](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025960.step1.purchase.json#L7) → `Loyalty Card Data Segment → SegmentLength` | Confirm the Field Separator rule of this segment with BUYPASS. |
| S-03 | Loyalty Card Data Segment: length depends on an unclear Field Separator rule | To confirm with BUYPASS / SME | `120` | [TD-TC-025960.step2.reversal.json line 7](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025960.step2.reversal.json#L7) → `Loyalty Card Data Segment → SegmentLength` | Confirm the Field Separator rule of this segment with BUYPASS. |

<details><summary>Test data - actual, step 1: TD-TC-025960.step1.purchase.json (click to expand)</summary>

```json
{
  "Loyalty Card Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "088",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "040"
      },
      "AccountNumber": "5560943194688547",
      "CardDiscretionaryBlockData": "31031019593388021110",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "259601",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Loyalty Card Data Segment": {
      "SegmentType": "108",
      "SegmentLength": "120",
      "LoyaltyProgramID": "076690",
      "LoyaltyAccountNumber": "",
      "PointstoRedeem": "963947",
      "CouponID": "5220312399542668281",
      "CouponAmount": "54185511",
      "UpdateCode": "",
      "StreetAddress": "",
      "PhoneNumberLoyalty": "",
      "ExpirationDate": "",
      "PaymentTenderType": "VS",
      "LoyaltyTrack2Data": "25053942068204728356593852548325402785",
      "LoyaltyInformationVersion": "1",
      "UnitofWork": "3384975883098741951"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-025960.step1.purchase.json (changed lines end with //)</summary>

```jsonc
{
  "Loyalty Card Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",  // C-10: add Table 029 Universal Unique Identifier - the test claims it
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "088",  // S-03: 120 = a Field Separator after every field; other readings of ATL105 give 118 - confirm with BUYPASS
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "040"
      },
      "AccountNumber": "5560943194688547",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "31031019593388021110",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "259601",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Loyalty Card Data Segment": {  // I-06: Client to supply the merchant's loyalty program data and loyalty card; keep the test case out of 'ready' until then.
      "SegmentType": "108",
      "SegmentLength": "120",
      "LoyaltyProgramID": "076690",
      "LoyaltyAccountNumber": "",
      "PointstoRedeem": "963947",
      "CouponID": "5220312399542668281",
      "CouponAmount": "54185511",
      "UpdateCode": "",
      "StreetAddress": "",
      "PhoneNumberLoyalty": "",
      "ExpirationDate": "",
      "PaymentTenderType": "VS",
      "LoyaltyTrack2Data": "25053942068204728356593852548325402785",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "LoyaltyInformationVersion": "1",
      "UnitofWork": "3384975883098741951"
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-025960.step2.reversal.json (click to expand)</summary>

```json
{
  "Loyalty Card Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "078",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "8",
        "CardType": "040"
      },
      "AccountNumber": "5560943194688547",
      "CardDiscretionaryBlockData": "3103",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "259601",
      "ApprovalNumber": "QUF388",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Loyalty Card Data Segment": {
      "SegmentType": "108",
      "SegmentLength": "120",
      "LoyaltyProgramID": "659366",
      "LoyaltyAccountNumber": "",
      "PointstoRedeem": "404116",
      "CouponID": "9893826249214870770",
      "CouponAmount": "11037145",
      "UpdateCode": "",
      "StreetAddress": "",
      "PhoneNumberLoyalty": "",
      "ExpirationDate": "",
      "PaymentTenderType": "VS",
      "LoyaltyTrack2Data": "19375874138676354238218895019277009243",
      "LoyaltyInformationVersion": "1",
      "UnitofWork": "5842202255131075654"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 2: TD-TC-025960.step2.reversal.json (changed lines end with //)</summary>

```jsonc
{
  "Loyalty Card Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "078",  // S-03: 120 = a Field Separator after every field; other readings of ATL105 give 118 - confirm with BUYPASS
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "8",
        "CardType": "040"
      },
      "AccountNumber": "5560943194688547",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "3103",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "259601",
      "ApprovalNumber": "QUF388",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Loyalty Card Data Segment": {  // I-06: Client to supply the merchant's loyalty program data and loyalty card; keep the test case out of 'ready' until then.
      "SegmentType": "108",
      "SegmentLength": "120",
      "LoyaltyProgramID": "659366",
      "LoyaltyAccountNumber": "",
      "PointstoRedeem": "404116",
      "CouponID": "9893826249214870770",
      "CouponAmount": "11037145",
      "UpdateCode": "",
      "StreetAddress": "",
      "PhoneNumberLoyalty": "",
      "ExpirationDate": "",
      "PaymentTenderType": "VS",
      "LoyaltyTrack2Data": "19375874138676354238218895019277009243",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "LoyaltyInformationVersion": "1",
      "UnitofWork": "5842202255131075654"
    }
  }
}
```

</details>

<a id="tc-025901"></a>

### TC-025901 (BR33_TS1_TC16) - Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined

**Test name:** BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm). **What the test does:** step 1 sends `0040` (POS Purchase/Capture), expected Response Code `0`; step 2 sends `8040` (Purchase reversal), expected Response Code `1`.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 13](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L13) · **Every field against ATL105:** [Result_MD_Folder/TC-025901.md](Result_MD_Folder/TC-025901.md) · **Step-by-step guide:** [TC-025901-Manual-Validation.md](Manual%20Validation/TC-025901-Manual-Validation.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Prompt Code is not valid | Test data defect | `0040` | [TD-TC-025901.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025901.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '040' = see Appendix E. |
| D-09 | Prompt Code is not valid | Test data defect | `8040` | [TD-TC-025901.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025901.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '8' = Purchase reversal; Card Type '040' = see Appendix E. |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-025901.step1.purchase.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025901.step1.purchase.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=42D14428CD8A907A, 9F36=08C6, 9F37=B3D283D9, 95=8000008000` | [TD-TC-025901.step1.purchase.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025901.step1.purchase.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-025901.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025901.step1.purchase.json#L9), [TD-TC-025901.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025901.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5567770827052574` | [TD-TC-025901.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025901.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `31102010637596204910` | [TD-TC-025901.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025901.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5567770827052574` | [TD-TC-025901.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025901.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `3110` | [TD-TC-025901.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025901.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| N-01 | Step 2: same sequence number as the original - check failed | Intended violation of a negative test (correct) | `000002` | [TD-TC-025901.step2.reversal.json line 22](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025901.step2.reversal.json#L22) → `Standard Message Data Segment → SequenceNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `259011`). |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5567770827052574 / 3110` | [TD-TC-025901.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025901.step2.reversal.json#L14), [TD-TC-025901.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025901.step2.reversal.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5567770827052574=3110. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-025901.step1.purchase.json (click to expand)</summary>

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
        "CardType": "040"
      },
      "AccountNumber": "5567770827052574",
      "CardDiscretionaryBlockData": "31102010637596204910",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "259011",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601229C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260842D14428CD8A907A9F2701809F3303E0F0C89F34035E03029F3501229F360208C69F3704B3D283D99F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-025901.step1.purchase.json (changed lines end with //)</summary>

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
      "PromptCode": {  // D-09: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '040' = see Appendix E.
        "TransactionType": "0",
        "CardType": "040"
      },
      "AccountNumber": "5567770827052574",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "31102010637596204910",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "259011",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601229C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260842D14428CD8A907A9F2701809F3303E0F0C89F34035E03029F3501229F360208C69F3704B3D283D99F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-025901.step2.reversal.json (click to expand)</summary>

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
        "CardType": "040"
      },
      "AccountNumber": "5567770827052574",
      "CardDiscretionaryBlockData": "3110",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",
      "ApprovalNumber": "HWUHJZ",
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

<details open><summary>Test data - expected, step 2: TD-TC-025901.step2.reversal.json (changed lines end with //)</summary>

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
      "PromptCode": {  // D-09: A value that meets: Transaction Type '8' = Purchase reversal; Card Type '040' = see Appendix E.
        "TransactionType": "8",
        "CardType": "040"
      },
      "AccountNumber": "5567770827052574",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "3110",  // INFO: the wire message sends AccountNumber '=' this value: 5567770827052574=3110; I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",  // N-01: different from step 1 ('259011') on purpose - the rule this negative test breaks; keep
      "ApprovalNumber": "HWUHJZ",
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

<a id="tc-025972"></a>

### TC-025972 (BR33_TS3_TC3) - Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined

**Test name:** BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm). **What the test does:** step 1 sends `0040` (POS Purchase/Capture), expected Response Code `0`; step 2 sends `8040` (Purchase reversal), expected Response Code `1`.

**Status:** `blocked_verification` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 72](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L72) · **Every field against ATL105:** [Result_MD_Folder/TC-025972.md](Result_MD_Folder/TC-025972.md) · **Step-by-step guide:** [TC-025972-Manual-Validation.md](Manual%20Validation/TC-025972-Manual-Validation.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | The file is not a Financial Transaction Request | Test data defect | `Loyalty Card Transaction Request` | TD-TC-025972.step1.purchase.json | Regenerate the test data file. |
| D-09 | The file is not a Financial Transaction Request | Test data defect | `Loyalty Card Transaction Request` | TD-TC-025972.step2.reversal.json | Regenerate the test data file. |
| D-09 | Test data does not meet the test case's own rule check LEG-ENTRY-MODE | Test data defect | `rule_checks LEG-ENTRY-MODE (step 1)` = `null` | test case record [test_cases.jsonl line 72](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L72) → `rule_checks LEG-ENTRY-MODE (step 1)` | Correct the test data (or the rule check) so that the assertion holds. |
| D-09 | Test data does not meet the test case's own rule check LEG-ENTRY-MODE | Test data defect | `rule_checks LEG-ENTRY-MODE (step 2)` = `null` | test case record [test_cases.jsonl line 72](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L72) → `rule_checks LEG-ENTRY-MODE (step 2)` | Correct the test data (or the rule check) so that the assertion holds. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5561608126061068` | [TD-TC-025972.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025972.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `28041011454271708010` | [TD-TC-025972.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025972.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Loyalty Track 2 Data | Awaiting client input / run-time value | `81841433859825561229438965383711143639` | [TD-TC-025972.step1.purchase.json line 40](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025972.step1.purchase.json#L40) → `Loyalty Card Data Segment → LoyaltyTrack2Data` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5561608126061068` | [TD-TC-025972.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025972.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `2804` | [TD-TC-025972.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025972.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Loyalty Track 2 Data | Awaiting client input / run-time value | `75407556969287018416743155861645923239` | [TD-TC-025972.step2.reversal.json line 40](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025972.step2.reversal.json#L40) → `Loyalty Card Data Segment → LoyaltyTrack2Data` | Client to supply the value; recalculate the segment length when it is filled in. |
| S-03 | Loyalty Card Data Segment: length depends on an unclear Field Separator rule | To confirm with BUYPASS / SME | `120` | [TD-TC-025972.step1.purchase.json line 7](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025972.step1.purchase.json#L7) → `Loyalty Card Data Segment → SegmentLength` | Confirm the Field Separator rule of this segment with BUYPASS. |
| S-03 | Loyalty Card Data Segment: length depends on an unclear Field Separator rule | To confirm with BUYPASS / SME | `120` | [TD-TC-025972.step2.reversal.json line 7](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025972.step2.reversal.json#L7) → `Loyalty Card Data Segment → SegmentLength` | Confirm the Field Separator rule of this segment with BUYPASS. |

<details><summary>Test data - actual, step 1: TD-TC-025972.step1.purchase.json (click to expand)</summary>

```json
{
  "Loyalty Card Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "088",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "040"
      },
      "AccountNumber": "5561608126061068",
      "CardDiscretionaryBlockData": "28041011454271708010",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "259721",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Loyalty Card Data Segment": {
      "SegmentType": "108",
      "SegmentLength": "120",
      "LoyaltyProgramID": "697179",
      "LoyaltyAccountNumber": "",
      "PointstoRedeem": "423575",
      "CouponID": "7244105998041045798",
      "CouponAmount": "72264468",
      "UpdateCode": "",
      "StreetAddress": "",
      "PhoneNumberLoyalty": "",
      "ExpirationDate": "",
      "PaymentTenderType": "VS",
      "LoyaltyTrack2Data": "81841433859825561229438965383711143639",
      "LoyaltyInformationVersion": "1",
      "UnitofWork": "7415175003305447919"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-025972.step1.purchase.json (changed lines end with //)</summary>

```jsonc
{
  "Loyalty Card Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "088",  // S-03: 120 = a Field Separator after every field; other readings of ATL105 give 118 - confirm with BUYPASS
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "040"
      },
      "AccountNumber": "5561608126061068",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "28041011454271708010",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "259721",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Loyalty Card Data Segment": {
      "SegmentType": "108",
      "SegmentLength": "120",
      "LoyaltyProgramID": "697179",
      "LoyaltyAccountNumber": "",
      "PointstoRedeem": "423575",
      "CouponID": "7244105998041045798",
      "CouponAmount": "72264468",
      "UpdateCode": "",
      "StreetAddress": "",
      "PhoneNumberLoyalty": "",
      "ExpirationDate": "",
      "PaymentTenderType": "VS",
      "LoyaltyTrack2Data": "81841433859825561229438965383711143639",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "LoyaltyInformationVersion": "1",
      "UnitofWork": "7415175003305447919"
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-025972.step2.reversal.json (click to expand)</summary>

```json
{
  "Loyalty Card Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "078",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "8",
        "CardType": "040"
      },
      "AccountNumber": "5561608126061068",
      "CardDiscretionaryBlockData": "2804",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",
      "ApprovalNumber": "N95U96",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Loyalty Card Data Segment": {
      "SegmentType": "108",
      "SegmentLength": "120",
      "LoyaltyProgramID": "820788",
      "LoyaltyAccountNumber": "",
      "PointstoRedeem": "031732",
      "CouponID": "5182411478797203625",
      "CouponAmount": "67928256",
      "UpdateCode": "",
      "StreetAddress": "",
      "PhoneNumberLoyalty": "",
      "ExpirationDate": "",
      "PaymentTenderType": "VS",
      "LoyaltyTrack2Data": "75407556969287018416743155861645923239",
      "LoyaltyInformationVersion": "1",
      "UnitofWork": "4467392963301093625"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 2: TD-TC-025972.step2.reversal.json (changed lines end with //)</summary>

```jsonc
{
  "Loyalty Card Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "078",  // S-03: 120 = a Field Separator after every field; other readings of ATL105 give 118 - confirm with BUYPASS
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "8",
        "CardType": "040"
      },
      "AccountNumber": "5561608126061068",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "2804",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",
      "ApprovalNumber": "N95U96",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Loyalty Card Data Segment": {
      "SegmentType": "108",
      "SegmentLength": "120",
      "LoyaltyProgramID": "820788",
      "LoyaltyAccountNumber": "",
      "PointstoRedeem": "031732",
      "CouponID": "5182411478797203625",
      "CouponAmount": "67928256",
      "UpdateCode": "",
      "StreetAddress": "",
      "PhoneNumberLoyalty": "",
      "ExpirationDate": "",
      "PaymentTenderType": "VS",
      "LoyaltyTrack2Data": "75407556969287018416743155861645923239",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "LoyaltyInformationVersion": "1",
      "UnitofWork": "4467392963301093625"
    }
  }
}
```

</details>

<a id="tc-025915"></a>

### TC-025915 (BR33_TS1_TC30) - Running total / state: Purchase/Capture -> Purchase Reversal -> Totals Request

**Test name:** BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved. **What the test does:** step 1 sends `0040` (POS Purchase/Capture), expected Response Code `0`; step 2 sends `8040` (Purchase reversal), expected Response Code 0/2; step 3 sends `` (?), expected Response Code 5/6/B/D/N/W.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 27](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L27) · **Every field against ATL105:** [Result_MD_Folder/TC-025915.md](Result_MD_Folder/TC-025915.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Prompt Code is not valid | Test data defect | `0040` | [TD-TC-025915.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025915.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '040' = see Appendix E. |
| D-11 | Prompt Code is not valid | Test data defect | `8040` | [TD-TC-025915.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025915.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '8' = Purchase reversal; Card Type '040' = see Appendix E. |
| D-01 | The totals do not match the transactions of the flow | Test data defect | `count 00001, amount 00000000, grand total 00000000` | [TD-TC-025915.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025915.step3.totals.json#L5) → `Totals Data Segment` | Leave out the CC bucket and send Grand Total 00000000 |
| C-04 | The test case does not state the expected Response Code | Test case issue to correct | `step 2 expected_response` = `null` | test case record [test_cases.jsonl line 27](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L27) → `step 2 expected_response` | State the expected Response Code for this transaction type (from BUYPASS or a reference run). |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-025915.step1.purchase.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025915.step1.purchase.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=151651F20ADF8248, 9F36=E4D1, 9F37=79E348B1, 95=8000008000` | [TD-TC-025915.step1.purchase.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025915.step1.purchase.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-05 | The device version fields of the Totals Request are generated values | Awaiting client input / run-time value | `REXCJU5R, GZHE3U6N, 7PGHTZ5S` | [TD-TC-025915.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025915.step3.totals.json#L5) → `Totals Data Segment` | Use the versions of the certified device that runs the test. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-025915.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025915.step1.purchase.json#L9), [TD-TC-025915.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025915.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5560849898377990` | [TD-TC-025915.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025915.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `30042010917726595710` | [TD-TC-025915.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025915.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5560849898377990` | [TD-TC-025915.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025915.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `3004` | [TD-TC-025915.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025915.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5560849898377990 / 3004` | [TD-TC-025915.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025915.step2.reversal.json#L14), [TD-TC-025915.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025915.step2.reversal.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5560849898377990=3004. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-025915.step1.purchase.json (click to expand)</summary>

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
        "CardType": "040"
      },
      "AccountNumber": "5560849898377990",
      "CardDiscretionaryBlockData": "30042010917726595710",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "259151",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601119C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608151651F20ADF82489F2701809F3303E0F0C89F34035E03029F3501229F3602E4D19F370479E348B19F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-025915.step1.purchase.json (changed lines end with //)</summary>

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
      "PromptCode": {  // D-11: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '040' = see Appendix E.
        "TransactionType": "0",
        "CardType": "040"
      },
      "AccountNumber": "5560849898377990",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "30042010917726595710",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "259151",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601119C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608151651F20ADF82489F2701809F3303E0F0C89F34035E03029F3501229F3602E4D19F370479E348B19F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-025915.step2.reversal.json (click to expand)</summary>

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
        "CardType": "040"
      },
      "AccountNumber": "5560849898377990",
      "CardDiscretionaryBlockData": "3004",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "259151",
      "ApprovalNumber": "Z5WEY8",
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

<details open><summary>Test data - expected, step 2: TD-TC-025915.step2.reversal.json (changed lines end with //)</summary>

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
      "PromptCode": {  // D-11: A value that meets: Transaction Type '8' = Purchase reversal; Card Type '040' = see Appendix E.
        "TransactionType": "8",
        "CardType": "040"
      },
      "AccountNumber": "5560849898377990",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "3004",  // INFO: the wire message sends AccountNumber '=' this value: 5560849898377990=3004; I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "259151",
      "ApprovalNumber": "Z5WEY8",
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

<details><summary>Test data - actual, step 3: TD-TC-025915.step3.totals.json (click to expand)</summary>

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
      "HardwareVersion": "REXCJU5R",
      "SoftwareVersion": "GZHE3U6N",
      "FirmwareVersion": "7PGHTZ5S",
      "SequenceNumber": "259152",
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

<details open><summary>Test data - expected, step 3: TD-TC-025915.step3.totals.json (changed lines end with //)</summary>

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
      "HardwareVersion": "REXCJU5R",
      "SoftwareVersion": "GZHE3U6N",
      "FirmwareVersion": "7PGHTZ5S",
      "SequenceNumber": "259152",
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

<a id="tc-025952"></a>

### TC-025952 (BR33_TS2_TC30) - Running total / state: Purchase/Capture -> Purchase Reversal -> Totals Request

**Test name:** BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved. **What the test does:** step 1 sends `0040` (POS Purchase/Capture), expected Response Code `0`; step 2 sends `8040` (Purchase reversal), expected Response Code 0/2; step 3 sends `` (?), expected Response Code 5/6/B/D/N/W.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 63](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L63) · **Every field against ATL105:** [Result_MD_Folder/TC-025952.md](Result_MD_Folder/TC-025952.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Prompt Code is not valid | Test data defect | `0040` | [TD-TC-025952.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025952.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '040' = see Appendix E. |
| D-11 | Prompt Code is not valid | Test data defect | `8040` | [TD-TC-025952.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025952.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '8' = Purchase reversal; Card Type '040' = see Appendix E. |
| D-01 | The totals do not match the transactions of the flow | Test data defect | `count 00001, amount 00000000, grand total 00000000` | [TD-TC-025952.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025952.step3.totals.json#L5) → `Totals Data Segment` | Leave out the CC bucket and send Grand Total 00000000 |
| C-04 | The test case does not state the expected Response Code | Test case issue to correct | `step 2 expected_response` = `null` | test case record [test_cases.jsonl line 63](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L63) → `step 2 expected_response` | State the expected Response Code for this transaction type (from BUYPASS or a reference run). |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-025952.step1.purchase.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025952.step1.purchase.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=B5D98AFE01B914FF, 9F36=21D1, 9F37=DB3194B1, 95=8000008000` | [TD-TC-025952.step1.purchase.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025952.step1.purchase.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-04 | Contactless chip data reuses the contact tag set | Awaiting client input / run-time value | `22 tags, CVM 9F34 = 5E0302` | [TD-TC-025952.step1.purchase.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025952.step1.purchase.json#L54) → `EMV Request Data Segment → EMVChipData` | Confirm the contactless chip data with a MasterCard contactless (M/Chip) kernel trace. |
| I-05 | The device version fields of the Totals Request are generated values | Awaiting client input / run-time value | `3IWVAMN9, SZUFD4V8, W0INC13T` | [TD-TC-025952.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025952.step3.totals.json#L5) → `Totals Data Segment` | Use the versions of the certified device that runs the test. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-025952.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025952.step1.purchase.json#L9), [TD-TC-025952.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025952.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5567014651899671` | [TD-TC-025952.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025952.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `32122011269196562610` | [TD-TC-025952.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025952.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5567014651899671` | [TD-TC-025952.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025952.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `3212` | [TD-TC-025952.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025952.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5567014651899671 / 3212` | [TD-TC-025952.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025952.step2.reversal.json#L14), [TD-TC-025952.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025952.step2.reversal.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5567014651899671=3212. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-025952.step1.purchase.json (click to expand)</summary>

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
        "CardType": "040"
      },
      "AccountNumber": "5567014651899671",
      "CardDiscretionaryBlockData": "32122011269196562610",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "259521",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601219C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608B5D98AFE01B914FF9F2701809F3303E0F0C89F34035E03029F3501229F360221D19F3704DB3194B19F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-025952.step1.purchase.json (changed lines end with //)</summary>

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
      "PromptCode": {  // D-11: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '040' = see Appendix E.
        "TransactionType": "0",
        "CardType": "040"
      },
      "AccountNumber": "5567014651899671",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "32122011269196562610",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "259521",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601219C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608B5D98AFE01B914FF9F2701809F3303E0F0C89F34035E03029F3501229F360221D19F3704DB3194B19F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-025952.step2.reversal.json (click to expand)</summary>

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
        "CardType": "040"
      },
      "AccountNumber": "5567014651899671",
      "CardDiscretionaryBlockData": "3212",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "259521",
      "ApprovalNumber": "HN1I92",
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

<details open><summary>Test data - expected, step 2: TD-TC-025952.step2.reversal.json (changed lines end with //)</summary>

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
      "PromptCode": {  // D-11: A value that meets: Transaction Type '8' = Purchase reversal; Card Type '040' = see Appendix E.
        "TransactionType": "8",
        "CardType": "040"
      },
      "AccountNumber": "5567014651899671",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "3212",  // INFO: the wire message sends AccountNumber '=' this value: 5567014651899671=3212; I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "259521",
      "ApprovalNumber": "HN1I92",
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

<details><summary>Test data - actual, step 3: TD-TC-025952.step3.totals.json (click to expand)</summary>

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
      "HardwareVersion": "3IWVAMN9",
      "SoftwareVersion": "SZUFD4V8",
      "FirmwareVersion": "W0INC13T",
      "SequenceNumber": "259522",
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

<details open><summary>Test data - expected, step 3: TD-TC-025952.step3.totals.json (changed lines end with //)</summary>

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
      "HardwareVersion": "3IWVAMN9",
      "SoftwareVersion": "SZUFD4V8",
      "FirmwareVersion": "W0INC13T",
      "SequenceNumber": "259522",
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

<a id="tc-025889"></a>

### TC-025889 (BR33_TS1_TC4) - Happy path: Purchase/Capture approved

**Test name:** BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved. **What the test does:** step 1 sends `0040` (POS Purchase/Capture), expected Response Code `0`.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 1](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L1) · **Every field against ATL105:** [Result_MD_Folder/TC-025889.md](Result_MD_Folder/TC-025889.md) · **Step-by-step guide:** [TC-025889-Manual-Validation.md](Manual%20Validation/TC-025889-Manual-Validation.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Prompt Code is not valid | Test data defect | `0040` | [TD-TC-025889.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025889.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '040' = see Appendix E. |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-025889.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025889.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=03D192FD0C9D4A64, 9F36=BAFA, 9F37=DCB82DEB, 95=8000008000` | [TD-TC-025889.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025889.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-025889.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025889.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5533294894393242` | [TD-TC-025889.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025889.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `29022013975403846910` | [TD-TC-025889.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025889.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |

<details><summary>Test data - actual, step 1: TD-TC-025889.json (click to expand)</summary>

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
        "CardType": "040"
      },
      "AccountNumber": "5533294894393242",
      "CardDiscretionaryBlockData": "29022013975403846910",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "258891",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601109C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260803D192FD0C9D4A649F2701809F3303E0F0C89F34035E03029F3501229F3602BAFA9F3704DCB82DEB9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-025889.json (changed lines end with //)</summary>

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
      "PromptCode": {  // D-11: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '040' = see Appendix E.
        "TransactionType": "0",
        "CardType": "040"
      },
      "AccountNumber": "5533294894393242",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "29022013975403846910",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "258891",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601109C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260803D192FD0C9D4A649F2701809F3303E0F0C89F34035E03029F3501229F3602BAFA9F3704DCB82DEB9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<a id="tc-025999"></a>

### TC-025999 (BR33_TS4_TC1) - Happy path: Purchase/Capture approved

**Test name:** BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved. **What the test does:** step 1 sends `0040` (POS Purchase/Capture), expected Response Code `0`.

**Status:** `blocked_verification` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 95](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L95) · **Every field against ATL105:** [Result_MD_Folder/TC-025999.md](Result_MD_Folder/TC-025999.md) · **Step-by-step guide:** [TC-025999-Manual-Validation.md](Manual%20Validation/TC-025999-Manual-Validation.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | The file is not a Financial Transaction Request | Test data defect | `Loyalty Card Transaction Request` | TD-TC-025999.json | Regenerate the test data file. |
| D-07 | Test data does not meet the test case's own rule check LEG-ENTRY-MODE | Test data defect | `rule_checks LEG-ENTRY-MODE (step 1)` = `null` | test case record [test_cases.jsonl line 95](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L95) → `rule_checks LEG-ENTRY-MODE (step 1)` | Correct the test data (or the rule check) so that the assertion holds. |
| Q-03 | The quote cited for p.153 is not word-for-word in ATL105 | Citation issue | `spec_basis[7]` = `p.153: "stored credential POS Entry Mode value of '10'"` | test case record [test_cases.jsonl line 95](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L95) → `spec_basis[7]` | Quote the text exactly as it appears on the page. |
| Q-03 | The quote cited for p.583 is not word-for-word in ATL105 | Citation issue | `spec_basis[19]` = p.583: "Value Description 1 Final transaction amount may change on EMV transactions only Country Subdivision Field Attributes Description Table n3 Fixed value:" | test case record [test_cases.jsonl line 95](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L95) → `spec_basis[19]` | Quote the text exactly as it appears on the page. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5532506247919329` | [TD-TC-025999.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025999.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `28092011636383777010` | [TD-TC-025999.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025999.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Loyalty Track 2 Data | Awaiting client input / run-time value | `86285219914398551246169768944025667548` | [TD-TC-025999.json line 40](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025999.json#L40) → `Loyalty Card Data Segment → LoyaltyTrack2Data` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-06 | Loyalty Card Data Segment: content is synthesized, not client data | Awaiting client input / run-time value | `format_synthesis` | [TD-TC-025999.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025999.json#L27) → `Loyalty Card Data Segment` | Client to supply the merchant's loyalty program data and loyalty card; keep the test case out of 'ready' until then. |
| S-03 | Loyalty Card Data Segment: length depends on an unclear Field Separator rule | To confirm with BUYPASS / SME | `120` | [TD-TC-025999.json line 7](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025999.json#L7) → `Loyalty Card Data Segment → SegmentLength` | Confirm the Field Separator rule of this segment with BUYPASS. |

<details><summary>Test data - actual, step 1: TD-TC-025999.json (click to expand)</summary>

```json
{
  "Loyalty Card Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "088",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "040"
      },
      "AccountNumber": "5532506247919329",
      "CardDiscretionaryBlockData": "28092011636383777010",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "259991",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Loyalty Card Data Segment": {
      "SegmentType": "108",
      "SegmentLength": "120",
      "LoyaltyProgramID": "404881",
      "LoyaltyAccountNumber": "",
      "PointstoRedeem": "114060",
      "CouponID": "5947186004189780842",
      "CouponAmount": "75863416",
      "UpdateCode": "",
      "StreetAddress": "",
      "PhoneNumberLoyalty": "",
      "ExpirationDate": "",
      "PaymentTenderType": "VS",
      "LoyaltyTrack2Data": "86285219914398551246169768944025667548",
      "LoyaltyInformationVersion": "1",
      "UnitofWork": "5557587983853965719"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-025999.json (changed lines end with //)</summary>

```jsonc
{
  "Loyalty Card Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "088",  // S-03: 120 = a Field Separator after every field; other readings of ATL105 give 118 - confirm with BUYPASS
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "040"
      },
      "AccountNumber": "5532506247919329",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "28092011636383777010",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "259991",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Loyalty Card Data Segment": {  // I-06: Client to supply the merchant's loyalty program data and loyalty card; keep the test case out of 'ready' until then.
      "SegmentType": "108",
      "SegmentLength": "120",
      "LoyaltyProgramID": "404881",
      "LoyaltyAccountNumber": "",
      "PointstoRedeem": "114060",
      "CouponID": "5947186004189780842",
      "CouponAmount": "75863416",
      "UpdateCode": "",
      "StreetAddress": "",
      "PhoneNumberLoyalty": "",
      "ExpirationDate": "",
      "PaymentTenderType": "VS",
      "LoyaltyTrack2Data": "86285219914398551246169768944025667548",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "LoyaltyInformationVersion": "1",
      "UnitofWork": "5557587983853965719"
    }
  }
}
```

</details>

<a id="tc-025902"></a>

### TC-025902 (BR33_TS1_TC17) - Single rule broken: Purchase/Capture -> Purchase Reversal with Terminal Identifier not matching the original -> declined

**Test name:** BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm). **What the test does:** step 1 sends `0040` (POS Purchase/Capture), expected Response Code `0`; step 2 sends `8040` (Purchase reversal), expected Response Code `1`.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 14](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L14) · **Every field against ATL105:** [Result_MD_Folder/TC-025902.md](Result_MD_Folder/TC-025902.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Prompt Code is not valid | Test data defect | `0040` | [TD-TC-025902.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025902.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '040' = see Appendix E. |
| D-09 | Prompt Code is not valid | Test data defect | `8040` | [TD-TC-025902.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025902.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '8' = Purchase reversal; Card Type '040' = see Appendix E. |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-025902.step1.purchase.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025902.step1.purchase.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=BFC88F4A31515388, 9F36=CB00, 9F37=90365DEC, 95=8000008000` | [TD-TC-025902.step1.purchase.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025902.step1.purchase.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-025902.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025902.step1.purchase.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5568560503666139` | [TD-TC-025902.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025902.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `31122012381040851110` | [TD-TC-025902.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025902.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5568560503666139` | [TD-TC-025902.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025902.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `3112` | [TD-TC-025902.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025902.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| C-07 | The 'different terminal' is a generated value not set up at BUYPASS | To confirm with BUYPASS / SME | `JX41894821002` | [TD-TC-025902.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025902.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Use a second real terminal of the same merchant. |
| N-01 | Step 2: same terminal as the original - check failed | Intended violation of a negative test (correct) | `JX41894821002` | [TD-TC-025902.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025902.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `JX41894821001`). |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5568560503666139 / 3112` | [TD-TC-025902.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025902.step2.reversal.json#L14), [TD-TC-025902.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025902.step2.reversal.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5568560503666139=3112. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-025902.step1.purchase.json (click to expand)</summary>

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
        "CardType": "040"
      },
      "AccountNumber": "5568560503666139",
      "CardDiscretionaryBlockData": "31122012381040851110",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "259021",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601159C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608BFC88F4A315153889F2701809F3303E0F0C89F34035E03029F3501229F3602CB009F370490365DEC9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-025902.step1.purchase.json (changed lines end with //)</summary>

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
      "PromptCode": {  // D-09: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '040' = see Appendix E.
        "TransactionType": "0",
        "CardType": "040"
      },
      "AccountNumber": "5568560503666139",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "31122012381040851110",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "259021",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601159C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608BFC88F4A315153889F2701809F3303E0F0C89F34035E03029F3501229F3602CB009F370490365DEC9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-025902.step2.reversal.json (click to expand)</summary>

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
        "CardType": "040"
      },
      "AccountNumber": "5568560503666139",
      "CardDiscretionaryBlockData": "3112",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "259021",
      "ApprovalNumber": "B4H5OB",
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

<details open><summary>Test data - expected, step 2: TD-TC-025902.step2.reversal.json (changed lines end with //)</summary>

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
      "PromptCode": {  // D-09: A value that meets: Transaction Type '8' = Purchase reversal; Card Type '040' = see Appendix E.
        "TransactionType": "8",
        "CardType": "040"
      },
      "AccountNumber": "5568560503666139",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "3112",  // INFO: the wire message sends AccountNumber '=' this value: 5568560503666139=3112; I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "259021",
      "ApprovalNumber": "B4H5OB",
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

<a id="tc-025976"></a>

### TC-025976 (BR33_TS3_TC7) - Decision table: Purchase/Capture with avs = true

**Test name:** BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved. **What the test does:** step 1 sends `0040` (POS Purchase/Capture), expected Response Code `4`.

**Status:** `blocked_verification` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 76](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L76) · **Every field against ATL105:** [Result_MD_Folder/TC-025976.md](Result_MD_Folder/TC-025976.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | The file is not a Financial Transaction Request | Test data defect | `Loyalty Card Transaction Request` | TD-TC-025976.json | Regenerate the test data file. |
| D-07 | Test data does not meet the test case's own rule check LEG-ENTRY-MODE | Test data defect | `rule_checks LEG-ENTRY-MODE (step 1)` = `null` | test case record [test_cases.jsonl line 76](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L76) → `rule_checks LEG-ENTRY-MODE (step 1)` | Correct the test data (or the rule check) so that the assertion holds. |
| Q-03 | The quote cited for p.622 is not word-for-word in ATL105 | Citation issue | `spec_basis[0]` = p.622: "Table Data The Service Location Country Code must be present for all transactions when different from the location identified in the Acceptor Country Code." | test case record [test_cases.jsonl line 76](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L76) → `spec_basis[0]` | Quote the text exactly as it appears on the page. |
| Q-03 | The quote cited for p.632 is not word-for-word in ATL105 | Citation issue | `spec_basis[1]` = p.632: "0 = False 1 = True Sub Table ID "04" Local Tax Included Indicator Field Attributes Description Sub-Table an2 Fixed Value:" | test case record [test_cases.jsonl line 76](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L76) → `spec_basis[1]` | Quote the text exactly as it appears on the page. |
| Q-03 | The quote cited for p.633 is not word-for-word in ATL105 | Citation issue | `spec_basis[2]` = p.633: "Sub Table ID "10" Other Tax Included Indicator Field Attributes Description Sub-Table an2 Fixed Value:" | test case record [test_cases.jsonl line 76](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L76) → `spec_basis[2]` | Quote the text exactly as it appears on the page. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5569741381310276` | [TD-TC-025976.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025976.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `32071012796528502410` | [TD-TC-025976.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025976.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Loyalty Track 2 Data | Awaiting client input / run-time value | `13942483966465884607167639622614494851` | [TD-TC-025976.json line 40](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025976.json#L40) → `Loyalty Card Data Segment → LoyaltyTrack2Data` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-06 | Loyalty Card Data Segment: content is synthesized, not client data | Awaiting client input / run-time value | `format_synthesis` | [TD-TC-025976.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025976.json#L27) → `Loyalty Card Data Segment` | Client to supply the merchant's loyalty program data and loyalty card; keep the test case out of 'ready' until then. |
| S-03 | Loyalty Card Data Segment: length depends on an unclear Field Separator rule | To confirm with BUYPASS / SME | `120` | [TD-TC-025976.json line 7](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025976.json#L7) → `Loyalty Card Data Segment → SegmentLength` | Confirm the Field Separator rule of this segment with BUYPASS. |
| C-08 | Same request as TC-025961 (BR33_TS3_TC2) | To confirm with BUYPASS / SME | `expected 4 vs 0` | TD-TC-025976.json vs TD-TC-025961.json | Check the difference on the device / in the response; optionally use another card. |

<details><summary>Test data - actual, step 1: TD-TC-025976.json (click to expand)</summary>

```json
{
  "Loyalty Card Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "088",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "040"
      },
      "AccountNumber": "5569741381310276",
      "CardDiscretionaryBlockData": "32071012796528502410",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "259761",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Loyalty Card Data Segment": {
      "SegmentType": "108",
      "SegmentLength": "120",
      "LoyaltyProgramID": "952249",
      "LoyaltyAccountNumber": "",
      "PointstoRedeem": "280778",
      "CouponID": "1953227481757723232",
      "CouponAmount": "94214483",
      "UpdateCode": "",
      "StreetAddress": "",
      "PhoneNumberLoyalty": "",
      "ExpirationDate": "",
      "PaymentTenderType": "VS",
      "LoyaltyTrack2Data": "13942483966465884607167639622614494851",
      "LoyaltyInformationVersion": "1",
      "UnitofWork": "8118602509591055728"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-025976.json (changed lines end with //)</summary>

```jsonc
{
  "Loyalty Card Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "088",  // S-03: 120 = a Field Separator after every field; other readings of ATL105 give 118 - confirm with BUYPASS
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "040"
      },
      "AccountNumber": "5569741381310276",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "32071012796528502410",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "259761",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Loyalty Card Data Segment": {  // I-06: Client to supply the merchant's loyalty program data and loyalty card; keep the test case out of 'ready' until then.
      "SegmentType": "108",
      "SegmentLength": "120",
      "LoyaltyProgramID": "952249",
      "LoyaltyAccountNumber": "",
      "PointstoRedeem": "280778",
      "CouponID": "1953227481757723232",
      "CouponAmount": "94214483",
      "UpdateCode": "",
      "StreetAddress": "",
      "PhoneNumberLoyalty": "",
      "ExpirationDate": "",
      "PaymentTenderType": "VS",
      "LoyaltyTrack2Data": "13942483966465884607167639622614494851",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "LoyaltyInformationVersion": "1",
      "UnitofWork": "8118602509591055728"
    }
  }
}
```

</details>

## How to demonstrate the defects during the BA discussion

1. **Table 029 Universal Unique Identifier is claimed by the test but not sent in the request** - open [TC-025960](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L70) and read the test name and objective, then open [TD-TC-025960.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025960.step1.purchase.json) → `Variable Information Data Segment`: actual `Segment 111 tables sent: `; expected: Add Table 029 to Segment 111 with the data its Appendix I layout requires and recalculate the Segment 111 length - or keep the test out of 'ready' with the missing data named as an open item.
2. **Other negative tests that break a second rule besides the one under test** - open [TC-025901](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L13) and read the test name and objective, then open [TD-TC-025901.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025901.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode`: actual `0040`; expected: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '040' = see Appendix E.
3. **Totals Request does not match the transactions of the flow** - open [TC-025915](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L27) and read the test name and objective, then open [TD-TC-025915.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025915.step3.totals.json#L5) → `Totals Data Segment`: actual `count 00001, amount 00000000, grand total 00000000`; expected: Leave out the CC bucket and send Grand Total 00000000
4. **The Terminal Identifier is a generated placeholder, yet the test cases are marked ready** - open [TC-025901](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L13) and read the test name and objective, then open [TD-TC-025901.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025901.step1.purchase.json#L9), [TD-TC-025901.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025901.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier`: actual `JX41894821001`; expected: Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier.
5. **Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)** - open [TC-025960](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L70) and read the test name and objective, then open TD-TC-025960.step1.purchase.json: actual `Loyalty Card Transaction Request`; expected: Regenerate the test data file.
6. **Test data does not meet a rule check written in its own test case** - open [TC-025960](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L70) and read the test name and objective, then open test case record [test_cases.jsonl line 70](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L70) → `rule_checks LEG-ENTRY-MODE (step 1)`: actual `rule_checks LEG-ENTRY-MODE (step 1)` = `null`; expected: Correct the test data (or the rule check) so that the assertion holds.
7. **'Different terminal' negative tests use a terminal BUYPASS does not know** - open [TC-025902](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L14) and read the test name and objective, then open [TD-TC-025902.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025902.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier`: actual `JX41894821002`; expected: Use a second real terminal of the same merchant.
8. **Network token data (Segment 153) is synthesized, and its indicator and length need confirmation** - open [TC-025960](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L70) and read the test name and objective, then open [TD-TC-025960.step1.purchase.json line 7](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025960.step1.purchase.json#L7) → `Loyalty Card Data Segment → SegmentLength`: actual `120`; expected: Confirm the Field Separator rule of this segment with BUYPASS.
9. **EMV chip data is generated, not captured from a card or simulator** - open [TC-025901](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L13) and read the test name and objective, then open [TD-TC-025901.step1.purchase.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025901.step1.purchase.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum`: actual `2012091700000100000102171`; expected: Confirm the checksum of the host's current CA Public Key file before execution.
10. **Expected Response Code not stated for a step, or several codes accepted** - open [TC-025960](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L70) and read the test name and objective, then open test case record [test_cases.jsonl line 70](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L70) → `expected_response.response_code (step 2)`: actual `expected_response.response_code (step 2)` = `null`; expected: State the one expected Response Code for this transaction type (from BUYPASS or a reference run).
11. **Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value)** - open [TC-025960](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L70) and read the test name and objective, then open [TD-TC-025960.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025960.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber`: actual `5560943194688547`; expected: Client to supply the value; recalculate the segment length when it is filled in.
12. **Totals Request device versions are generated placeholders** - open [TC-025915](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L27) and read the test name and objective, then open [TD-TC-025915.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025915.step3.totals.json#L5) → `Totals Data Segment`: actual `REXCJU5R, GZHE3U6N, 7PGHTZ5S`; expected: Use the versions of the certified device that runs the test.
13. **Same request as another test case (difference only on the device / response side)** - open [TC-025976](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L76) and read the test name and objective, then open TD-TC-025976.json vs TD-TC-025961.json: actual `expected 4 vs 0`; expected: Check the difference on the device / in the response; optionally use another card.
14. **ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context** - open [TC-025999](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L95) and read the test name and objective, then open test case record [test_cases.jsonl line 95](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L95) → `spec_basis[7]`: actual `spec_basis[7]` = `p.153: "stored credential POS Entry Mode value of '10'"`; expected: Quote the text exactly as it appears on the page.

## Summary for BA

**14 defects in 9 of the 9 test cases; 6 of them are high priority.**

High priority:

- Table 029 Universal Unique Identifier is claimed by the test but not sent in the request - 1 test case(s) (new in this run (0 test cases in 27-11)).
- Other negative tests that break a second rule besides the one under test - 3 test case(s) (also in 27-11 (3 test cases)).
- Totals Request does not match the transactions of the flow - 2 test case(s) (also in 27-11 (28 test cases)).
- The Terminal Identifier is a generated placeholder, yet the test cases are marked ready - 5 test case(s) (also in 27-11 (838 test cases)).
- Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator) - 6 test case(s) (also in 27-11 (11 test cases)).
- Test data does not meet a rule check written in its own test case - 3 test case(s) (new in this run (0 test cases in 27-11)).

Medium and low priority: 'Different terminal' negative tests use a terminal BUYPASS does not know (1); Network token data (Segment 153) is synthesized, and its indicator and length need confirmation (4); EMV chip data is generated, not captured from a card or simulator (5); Expected Response Code not stated for a step, or several codes accepted (3); Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value) (9); Totals Request device versions are generated placeholders (2); Same request as another test case (difference only on the device / response side) (1); ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context (2).

The risk is misleading test results and coverage, not a demonstrated host defect: the requests must match the scenario each test claims, and nothing can run before the real client values are supplied.

## ATL105 v2026-5 compendium grounding

The validator quotes the ATL105 specification text of release 2026-4 (above). Every defect kind of this sheet is also linked to the rules of the BUYPASS ATL105 v2026-5 Reference Compendium (847 rules, recorded in `knowledge_base/atl105_knowledge.db`). **Basis** = the compendium rule states the requirement the defect checks; **related** = rules to read with the finding; **outside the compendium** = the requirement is in a chapter the compendium does not cover, so the 2026-4 text quoted above is the only basis. Each rule id below was checked against the knowledge base when this sheet was written.

| Defect id | Defect | Test cases in the run | Compendium basis (v2026-5) | Related rules | Outside the compendium |
|---|---|---:|---|---|---|
| C-10 | Positive test does not send the condition it claims (table, segment or field value) | 1 | SEG-RULE-136, SEG-RULE-137, SEG-RULE-144 | - | - |
| D-09 | A negative test breaks more than the one rule it is meant to break | 60 | - | VARINFO-RULE-044, ELEM-A-RULE-112, CODE-RULE-033, ELEM-A-RULE-016 | - |
| D-01 | Totals Request: card bucket count/amount does not match the transactions of the flow | 10 | CODE-RULE-052, CODE-RULE-053, SEG-RULE-058, SEG-RULE-059 | SEG-RULE-057 | - |
| I-01 | Terminal Identifier is a generated placeholder | 104 | - | ELEM-A-RULE-111, ELEM-A-RULE-112, SEG-RULE-008 | - |
| D-11 | Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator) | 171 | - | SEG-RULE-007, SEG-RULE-012, VARINFO-RULE-013, VARINFO-RULE-044, VARINFO-RULE-098, VARINFO-RULE-059, SEG-RULE-116 | - |
| D-07 | Test data does not meet a rule check written in its own test case | 106 | - | - | - |
| C-07 | 'Different terminal' negative uses a generated terminal that is not set up at BUYPASS | 17 | - | ELEM-A-RULE-112, CODE-RULE-033, VARINFO-RULE-084 | - |
| I-06 | Optional segment content is synthesized - real client data needed before an approval can be expected | 106 | - | SEG-RULE-182, SEG-RULE-183, SEG-RULE-184, SEG-RULE-061 | - |
| S-03 | Segment length: ATL105 Field Separator rule of the segment is unclear | 147 | - | SEG-RULE-002, SEG-RULE-235, SEG-RULE-247 | - |
| I-04 | EMV chip data is generated, not from a card / simulator | 85 | - | SEG-RULE-116, ELEM-B-RULE-083 | - |
| I-12 | Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value) | 233 | - | SEG-RULE-073, SEG-RULE-002 | - |
| C-04 | Expected Response Code not stated for a step, or several codes accepted | 79 | - | ELEM-A-RULE-090, ELEM-A-RULE-091, ELEM-A-RULE-092 | - |
| I-05 | Totals Request device versions are generated placeholders | 22 | - | SEG-RULE-055, SEG-RULE-056 | - |
| C-08 | Same request as another test case (difference only on the device / response side) | 6 | - | - | - |
| Q-03 | Quote is not word-for-word | 27 | - | - | - |
| Q-04 | Citation or device checkpoint from an unrelated section or document | 1 | - | - | - |

Basis rules, word for word from the compendium:

- **SEG-RULE-136** (compendium p.42; spec p12-68): "Seg 143 present -> Seg 102 must also be present. (p12-68)"
- **SEG-RULE-137** (compendium p.42; spec p12-68): "Seg 143 -> each Seg 102 product should have an entry, in the same order. (p12-68)"
- **SEG-RULE-144** (compendium p.42; spec p12-68): "Seg 143 Canadian transaction -> Tax Type must be GST, HST, or PST; 0-3 per product. (p12-68)"
- **CODE-RULE-052** (compendium p.292; spec p9-8): "Local totals: Purchase +count/+amount; Reversal −count/−amount; Merchandise Return +count/−amount; Account Verify +count only. p9-8"
- **CODE-RULE-053** (compendium p.292; spec p9-8): "Grand total excludes AO, SV1, SV3, SV4, HD; non-gift card cancellations subtract from AO. p9-8"
- **SEG-RULE-058** (compendium p.39; spec p12-20): "Seg 105 card type with no data -> its category total is not sent (sent only when data occurs). (p12-20)"
- **SEG-RULE-059** (compendium p.39; spec p12-20): "Seg 105 category totals -> identified by Card Label (4), Count (5), Amount (8). (p12-20)"

What v2026-5 changes for these defects:

- **S-03**: For Segment 153, v2026-5 now states the separator rule (SEG-RULE-235): a Field Separator only between Field 1 and Field 2. Re-check S-03 findings on Segment 153 against it.

### v2026-5 rule changes that touch this run

Segments sent by the run's requests: 100 (368), 105 (22), 108 (248), 111 (121), 130 (86). Appendix I tables sent in Segment 111: 003 (4), 005 (121), 006 (2), 007 (2), 012 (2), 014 (2), 018 (2), 030 (87), 031 (121), 040 (2), 041 (2), 042 (2), 055 (2), 060 (2), 082 (2).

5 rule(s) of these segments / tables are new or updated in v2026-5 - the AI review checks each one against the test data ([ATL105_AI_Review_Worklist.md](ATL105_AI_Review_Worklist.md), part A):

- **CODE-RULE-063** (compendium p.293; spec pAF-1, pI-88) [new in v2026-5]: "Incremental Auth (App AF): Seg 111 Table 082 Incremental Auth Data (Terminal Transaction Number, unique per terminal for each open IA) should be on all IA transaction types; mandatory for Discover; optional but strongly recommended for Visa/MC/Amex (with Table 063). (new v2026-5) pAF-1, pI-88" - about segment 111
- **ELEM-B-RULE-140** (compendium p.215; spec p13-159) [new in v2026-5]: "Non-Fuel products in DS 102 (especially MasterCard Enhanced Fleet EMV) 243 identifies the Non-Fuel product measurement code; repeated for up to 10 Non-Fuel products; carried in Variable Information Data Segment (DS 111) Table ID 78, sub-table ID 14 (new v2026-5) p13-159" - about segment 111
- **VARINFO-RULE-195** (compendium p.263; spec pI-87–pI-88) [new in v2026-5]: "Discover Original/Estimated Auth and all subsequent txns (Incremental Auths, partial/full reversals, IA completions) → Table 082 Terminal Transaction Number (length 004) mandatory (new v2026-5) pI-87–pI-88" - about info table I-082
- **VARINFO-RULE-196** (compendium p.263; spec pI-88) [new in v2026-5]: "Table 082 → TTN unique per Original (Estimated) Auth; identical value on all subsequent txns tied to that original until the IA series completes (new v2026-5) pI-88" - about info table I-082
- **VARINFO-RULE-197** (compendium p.263; spec pI-88) [new in v2026-5]: "Visa/MasterCard/Amex → Table 082 optional (highly encouraged with Table 063); absence not an error (new v2026-5) pI-88" - about info table I-082

Retired in v2026-5 and never used as a basis: VARINFO-RULE-063, VARINFO-RULE-160 (Online Refund - Table 032 sub-table 11 and Appendix X are Reserved).

## AI review (Copilot) - recorded in the ATL105 knowledge base

<!-- ATL105-KB:AI-REVIEW:BEGIN -->
Run key `first_data_loyalty_solutions_loyalty:main:20261130-173725-08f3db` - 16 result(s) recorded by the AI / SME review between 2026-11-30T18:10 and 2026-11-30T18:10: CONFIRMED 6 · COMPLIANT 4 · NEEDS_SME 3 · REJECTED 3. Every rule id and quote was checked against the ATL105 v2026-5 compendium when it was recorded (`add-finding` refuses anything else); corrected results are replaced by their correction.

| # | Result id | Verdict | Test case | Defect id | Field | Observed | Expected | Compendium basis | Confidence | Rationale | By |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | `65570549` | **COMPLIANT** | TC-025889 | NONE | Segment 111 -> Table 082 | `Table 082 (absent)` | Table 082 on Incremental Authorization transaction types | CODE-RULE-063 | high | Worklist main A1: Opened TD-TC-025889.json and its sidecar. The test case is a Purchase/Capture approved (BR33_TS1_TC4), not an Incremental Authorization series, so the rule's Table 082 expectation does not apply to this request. | copilot |
| 2 | `77e5cc07` | **COMPLIANT** | TC-025889 | NONE | Segments 102/111 -> non-fuel product measurement | `No Segment 102 or Table 078` | Apply when non-fuel product data is carried | ELEM-B-RULE-140 | high | Worklist main A2: Opened TD-TC-025889.json and its sidecar. The request has no product-code segment or Table 078; compliance is limited to the absence of this conditional payload - no fleet product payload was validated. | copilot |
| 3 | `98c8edf6` | **COMPLIANT** | TC-025907 | NONE | Segment 111 -> Table 082 | `Present, length 004, value 9150` | Table 082 with a 4-character Terminal Transaction Number | VARINFO-RULE-195 | high | Worklist main A3: Opened TD-TC-025907.json and its sidecar. The 'Decision table: Purchase/Capture with incremental = original' (BR33_TS1_TC22) request sends Table 082 with length 004 (9150, an awaited client value). The mandate is for Discover only; the First Data Loyalty solutions Loyalty request c | copilot |
| 4 | `22a151a0` | **NEEDS_SME** | TC-025907 | NONE | Segment 111 -> Table 082 | `9150; awaiting_client_value` | Unique TTN per open original IA; retained across its series | VARINFO-RULE-196 | medium | Worklist main A4: Opened TD-TC-025907.json and its sidecar, which explicitly awaits a unique client/simulator transaction ID for Table 082. A single original request with a provisional value cannot establish terminal-wide uniqueness or retention across subsequent transactions of the series. | copilot |
| 5 | `e0f881da` | **COMPLIANT** | TC-025907 | NONE | Segment 111 -> Table 082 | `Present, length 004, value 9150` | Table 082 may be sent; the optionality statement covers Visa / MasterCard / Amex | VARINFO-RULE-197 | high | Worklist main A5: Opened TD-TC-025907.json and its sidecar. The rule makes Table 082 optional for Visa, MasterCard and Amex; the First Data Loyalty solutions Loyalty request sends it anyway, so its presence cannot break the rule. | copilot |
| 6 | `e805f88a` | **CONFIRMED** | TC-025960 | C-10 (X_CONDITION_NOT_SENT) | Segment 111 (all steps) | `TD-TC-025960.step1.purchase.json: no Segment 111 tables; TD-TC-025960.step2.reversal.json: no Segment 111 tables` | Send Table 029 where the objective claims it, or correct the objective | - | high | Worklist main C1: Opened TD-TC-025960.step1.purchase.json, TD-TC-025960.step2.reversal.json and their sidecars. The objective says the flow sends Table 029, but no step carries it and the test case names no missing input, so an approval would not prove the claimed behaviour. | copilot |
| 7 | `d654aeeb` | **REJECTED** | TC-025901 | D-09 (FIELD_78) | Segment 100 -> PromptCode -> CardType | `0040 (card type 040)` | An Appendix E-2b financial card type of the loyalty card family (040 is listed as '040 Loyalty Proprietary'); not 020 Credit | - | high | Worklist main C2: Opened TD-TC-025901.step1.purchase.json. The validator expects card type 020 (Credit) on every request, but this is a First Data Loyalty solutions Loyalty test and Appendix E-2b lists 040 as a financial Prompt Code card type of the loyalty card family; the 'not 020' finding is a fr | copilot |
| 8 | `3ea3d770` | **CONFIRMED** | TC-025915 | D-01 (TOTALS_FLOW_MISMATCH) | Step 3 Segment 105 -> totals | `CC count 00001, amount 00000000, grand total 00000000` | bucket not sent, grand total 00000000 for this flow | CODE-RULE-052 | high | Worklist main C3: Opened all 3 requests and sidecars and recomputed the Section 9.2 effect of the financial legs (step1 type 0 purchase 1500; step2 type 8 reversal 1500): the expected card bucket is bucket not sent, grand total 00000000, but the totals request sends count 00001, amount 00000000, gra | copilot |
| 9 | `d5ee8727` | **REJECTED** | TC-025889 | D-11 (FIELD_78) | Segment 100 -> PromptCode -> CardType | `0040 (card type 040)` | An Appendix E-2b financial card type of the loyalty card family (040 is listed as '040 Loyalty Proprietary'); not 020 Credit | - | high | Worklist main C4: Opened TD-TC-025889.json. The validator expects card type 020 (Credit) on every request, but this is a First Data Loyalty solutions Loyalty test and Appendix E-2b lists 040 as a financial Prompt Code card type of the loyalty card family; the 'not 020' finding is a framework false p | copilot |
| 10 | `9d8ff68b` | **CONFIRMED** | TC-025960 | D-07 (X_RULE_CHECK) | Segment 111 -> Table 005 (test case rule check LEG-ENTRY-MODE) | `Table 005 not sent in any step` | Table 005 sent as the test case's own rule check asserts, or the rule check removed | - | high | Worklist main C5: Opened TD-TC-025960.step1.purchase.json, TD-TC-025960.step2.reversal.json: no step carries Table 005, while the test case's own rule check asserts its PAN entry mode. The test artifacts contradict each other. | copilot |
| 11 | `d1c4acf9` | **REJECTED** | TC-025902 | C-07 (X_NEG_RANDOM_TERMINAL) | Step 2 Segment 100 -> TerminalIdentifier | `JX41894821002 (step 1 JX41894821001)` | A second terminal assigned and set up by BUYPASS for execution | - | high | Worklist main C6: Opened TD-TC-025902.step1.purchase.json, TD-TC-025902.step2.reversal.json and their sidecars. The different-terminal step deliberately uses a second generated Terminal Identifier (JX41894821002); the recorded BA/dev decision for C-07 classes this generated terminal as an environmen | copilot |
| 12 | `8436ccef` | **NEEDS_SME** | TC-025960 | S-03 (X_SEGMENT_LENGTH_UNCLEAR) | Loyalty Card Data Segment -> SegmentLength | `120` | BUYPASS-confirmed Field Separator rule (and so the length) of this segment | - | medium | Worklist main C7: Opened TD-TC-025960.step1.purchase.json, TD-TC-025960.step2.reversal.json. '120' assumes a Field Separator after every field (120). ATL105 reads differently for this segment - Field Separators up to Field 13 only (literal reading of p.238): 118. The two readings give different leng | copilot |
| 13 | `4ac36d5a` | **NEEDS_SME** | TC-025915 | C-04 (EXPECTED_RESPONSE_OPEN) | Expected Response Code | `? (FLAG)` | An operation-specific Response Code oracle | - | medium | Worklist main C8: Opened the test case definition, its request(s) and sidecar(s); the definition leaves the expected Response Code open (? (FLAG)). Keep the unresolved oracle for the SME rather than assert a code not supplied by verified evidence. Files opened: TD-TC-025915.step1.purchase.json, TD-T | copilot |
| 14 | `0c407f7a` | **CONFIRMED** | TC-025976 | C-08 (X_SAME_REQUEST) | Request message (TC-025976 vs TC-025961) | `expected 4 vs 0` | The request of TC-025976 must carry the condition it tests, or the two tests must not expect different results | - | high | Worklist main C9: Opened both definitions, requests and sidecars. 'alty MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved' and 'ty solutions Loyalty MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved' send the same message apart from the Sequence Number, yet expect | copilot |
| 15 | `54563c21` | **CONFIRMED** | TC-025889 | I-12 (KB_DECLARED_STAND_IN) | Standard Message Data Segment -> AccountNumber | `5533294894393242` | Replace with the client value declared by the matching sidecar | - | high | Worklist main E1: Opened TD-TC-025889.json (line 14) and its test_data_meta sidecar; valueSubstitutions declares this exact wireKey and sentValue as awaiting_client_value. The comparison-only finding is awaiting input, not a test-data defect; unrelated format/content findings are not rejected. | copilot |
| 16 | `f8366cfb` | **CONFIRMED** | TC-025901 | I-12 (KB_DECLARED_STAND_IN) | Standard Message Data Segment -> AccountNumber | `5567770827052574` | Replace with the client value declared by the matching sidecar | - | high | Worklist main E2: Opened TD-TC-025901.step1.purchase.json (line 14) and its test_data_meta sidecar; valueSubstitutions declares this exact wireKey and sentValue as awaiting_client_value. The comparison-only finding is awaiting input, not a test-data defect; unrelated format/content findings are not  | copilot |

Quoted compendium text (word for word, with the source it was verified in):

- **CODE-RULE-063** (compendium p.293; spec pAF-1, pI-88) [result 1]: "should be on all IA transaction types; mandatory for Discover; optional but strongly recommended for Visa/MC/Amex (with Table 063)"
- **ELEM-B-RULE-140** (compendium p.215; spec p13-159) [result 2]: "carried in Variable Information Data Segment (DS 111) Table ID 78, sub-table ID 14"
- **VARINFO-RULE-195** (compendium p.263; spec pI-87–pI-88) [result 3]: "Table 082 Terminal Transaction Number (length 004) mandatory"
- **VARINFO-RULE-196** (compendium p.263; spec pI-88) [result 4]: "TTN unique per Original (Estimated) Auth; identical value on all subsequent txns tied to that original until the IA series completes"
- **VARINFO-RULE-197** (compendium p.263; spec pI-88) [result 5]: "Table 082 optional (highly encouraged with Table 063); absence not an error"
- **compendium p.274** [result 7]: "040 Loyalty Proprietary"
- **CODE-RULE-052** (compendium p.292; spec p9-8) [result 8]: "Local totals: Purchase +count/+amount; Reversal −count/−amount; Merchandise Return +count/−amount"
- **compendium p.274** [result 9]: "040 Loyalty Proprietary"
<!-- ATL105-KB:AI-REVIEW:END -->

<a id="appendix"></a>

## Appendix - run files checked, documents and how this sheet was produced

The run's `MANIFEST.json` lists 854 files with their SHA-256; 854 of them are in the folder. Files these test cases use:

| File | SHA-256 | Same as MANIFEST.json |
|---|---|---|
| [test_cases/test_cases.jsonl](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl) | `7220ce95eaf3832f…` | yes |
| [test_data/TD-TC-025960.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025960.step1.purchase.json) | `f1a2c8ca4c7d91fd…` | yes |
| [test_data/TD-TC-025960.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025960.step2.reversal.json) | `129d852bcbc285df…` | yes |
| [test_data/TD-TC-025901.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025901.step1.purchase.json) | `5c1c0203881402a6…` | yes |
| [test_data/TD-TC-025901.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025901.step2.reversal.json) | `73527716a213301e…` | yes |
| [test_data/TD-TC-025972.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025972.step1.purchase.json) | `deb67d7660f4d532…` | yes |
| [test_data/TD-TC-025972.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025972.step2.reversal.json) | `b2d037238e502288…` | yes |
| [test_data/TD-TC-025915.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025915.step1.purchase.json) | `54914eae4c2187ca…` | yes |
| [test_data/TD-TC-025915.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025915.step2.reversal.json) | `2ea82fa10b9a9923…` | yes |
| [test_data/TD-TC-025915.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025915.step3.totals.json) | `e430da0b4640d9d8…` | yes |
| [test_data/TD-TC-025952.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025952.step1.purchase.json) | `dd9fe3dd84e2de89…` | yes |
| [test_data/TD-TC-025952.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025952.step2.reversal.json) | `1b1b70fbaf5cd454…` | yes |
| [test_data/TD-TC-025952.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025952.step3.totals.json) | `51b85464abb3c589…` | yes |
| [test_data/TD-TC-025889.json](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025889.json) | `007ebc8ee41e191d…` | yes |
| [test_data/TD-TC-025999.json](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025999.json) | `6e56cbf133f6d3cf…` | yes |
| [test_data/TD-TC-025902.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025902.step1.purchase.json) | `7ea2203e85d98b3c…` | yes |
| [test_data/TD-TC-025902.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025902.step2.reversal.json) | `0cb289fc83a5e23e…` | yes |
| [test_data/TD-TC-025976.json](../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025976.json) | `f0133b93a87b087e…` | yes |

The other 374 test data files of the run were read as well, for the checks across test cases (Sequence Number per terminal, identical requests).

| Document | What it is |
|---|---|
| [Result_MD_Folder/ATL105-TD-Validation-Summary.md](Result_MD_Folder/ATL105-TD-Validation-Summary.md) | Summary: every finding with the ATL105 section, PDF page, printed page and exact text, how to check it by hand and the fix |
| [Result_MD_Folder/TC-025960.md](Result_MD_Folder/TC-025960.md) | BR33_TS3_TC1: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-025901.md](Result_MD_Folder/TC-025901.md) | BR33_TS1_TC16: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-025972.md](Result_MD_Folder/TC-025972.md) | BR33_TS3_TC3: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-025915.md](Result_MD_Folder/TC-025915.md) | BR33_TS1_TC30: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-025952.md](Result_MD_Folder/TC-025952.md) | BR33_TS2_TC30: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-025889.md](Result_MD_Folder/TC-025889.md) | BR33_TS1_TC4: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-025999.md](Result_MD_Folder/TC-025999.md) | BR33_TS4_TC1: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-025902.md](Result_MD_Folder/TC-025902.md) | BR33_TS1_TC17: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-025976.md](Result_MD_Folder/TC-025976.md) | BR33_TS3_TC7: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Manual Validation/TC-025960-Manual-Validation.md](Manual%20Validation/TC-025960-Manual-Validation.md) | BR33_TS3_TC1: step-by-step manual validation guide with the ATL105 extracts |
| [Manual Validation/TC-025901-Manual-Validation.md](Manual%20Validation/TC-025901-Manual-Validation.md) | BR33_TS1_TC16: step-by-step manual validation guide with the ATL105 extracts |
| [Manual Validation/TC-025972-Manual-Validation.md](Manual%20Validation/TC-025972-Manual-Validation.md) | BR33_TS3_TC3: step-by-step manual validation guide with the ATL105 extracts |
| [Manual Validation/TC-025889-Manual-Validation.md](Manual%20Validation/TC-025889-Manual-Validation.md) | BR33_TS1_TC4: step-by-step manual validation guide with the ATL105 extracts |
| [Manual Validation/TC-025999-Manual-Validation.md](Manual%20Validation/TC-025999-Manual-Validation.md) | BR33_TS4_TC1: step-by-step manual validation guide with the ATL105 extracts |

Produced with (from `core-auth-ai-validation-framework/regression-artifact-validator`): `python knowledge_base/atl105_kb.py validate-run --run C:\Users\F5QGZOJ\Downloads\65_BR_dump_27_11\first_data_loyalty_solutions_loyalty --out "C:\Users\F5QGZOJ\OneDrive - Fiserv Corp\Desktop\TestAISol\core-auth-ai-validation-framework\regression-artifact-validator\65_BR_dump_27_11_output\first_data_loyalty_solutions_loyalty" --label 65BR-27-11 --compare-to mastercard_Credit_27_11_24:main:20261127-171107-62a3bc`. The validator ran on all 234 test cases of the run; this sheet covers the test cases above.

