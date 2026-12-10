# ATL105 validation of 9 test cases of the run and their 17 test data files

**Run:** [first_data_loyalty_solutions_loyalty](../../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/) (MasterCard Credit run of 27 Nov 2026), build `atl105-full-generated-dca57bd4bb`  
**Specification:** BUYPASS Platform ATL105 Message Format Specifications, release 2026-4 (October 09, 2026). The attached PDF (`BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-4 (1).pdf`) is byte-identical (SHA-256) to the 2026-4 PDF whose text the validator reads, so every page number below can be opened in that PDF.  
**PDF p.** = page number in the PDF viewer; **printed** = page number in the ATL105 page footer.

ATL105 result of each test case, every segment and field: [TC-025960](TC-025960.md), [TC-025901](TC-025901.md), [TC-025972](TC-025972.md), [TC-025915](TC-025915.md), [TC-025952](TC-025952.md), [TC-025889](TC-025889.md), [TC-025999](TC-025999.md), [TC-025902](TC-025902.md), [TC-025976](TC-025976.md). Detailed step-by-step guides for 5 test cases: [TC-025960](../Manual%20Validation/TC-025960-Manual-Validation.md), [TC-025901](../Manual%20Validation/TC-025901-Manual-Validation.md), [TC-025972](../Manual%20Validation/TC-025972-Manual-Validation.md), [TC-025889](../Manual%20Validation/TC-025889-Manual-Validation.md), [TC-025999](../Manual%20Validation/TC-025999-Manual-Validation.md).

## 1. Result at a glance

| Result | Test cases | Meaning |
|---|---:|---|
| **FAIL** | 9 | At least one test data or test case defect that must be fixed |
| **BLOCKED** | 0 | No defect, but a client value or a run-time value is still missing |
| **REVIEW** | 0 | No defect; a citation must be corrected or a point confirmed with BUYPASS |
| **PASS** | 0 | Nothing found |
| **DEVICE** | 0 | Device-only test: no message to BUYPASS; only its ATL105 citations could be checked |
| Total | 9 | 9 send a message to BUYPASS (17 test data files); 0 are device-only or have no test data |

Findings by kind (a test case can have several):

| Kind | Findings | Test cases | Effect on the result |
|---|---:|---:|---|
| Test data defect | 23 | 9 | FAIL |
| Test case defect | 1 | 1 | FAIL |
| Test case issue to correct | 3 | 3 | REVIEW |
| Citation issue | 5 | 2 | REVIEW |
| Awaiting client input / run-time value | 58 | 9 | BLOCKED |
| To confirm with BUYPASS / SME | 8 | 5 | REVIEW |
| Intended violation of a negative test (correct) | 2 | 2 | none |
| Information | 4 | 4 | none |

Data segments in the test data: 100 (15 files), 105 (2 files), 108 (6 files), 111 (9 files), 130 (5 files).

## 2. How every test case and test data file was checked

1. **Trained AI validator** (`scripts/validate-td-against-atl105-spec.py`, the rules built in the earlier MasterCard, Interlink and Maestro reviews): Data Section 1, all 17 fields of Segment 100, Segment 111 with Tables 005/031/030 and the Credential on File tables, Segment 130 (EMV) with its TLV chip data, Segment 105 (Totals), links between steps (Sequence Number, card, terminal, entry mode), expected Response Codes, and every ATL105 quote in the test case (`spec_basis`) against the page it cites.
2. **Extended checks for this run** (`scripts/validate-run-and-build-manual-validation.py`): the other data segments (101, 102, 104, 108, 123, 145, 153 - Segment Type, Segment Length with each segment's Field Separator rule, Chapter 13 format of every field, TLV structure), every Variable Information table ID, values awaited from the client, each test case's own `rule_checks`, test data vs test case value fidelity for all segments, identical requests across all test cases, Sequence Number uniqueness per terminal, Time-out Reversal flows, negative-test premises and conditional fields.
3. **Classification**: every finding was sorted into the kinds in section 1. Findings of negative tests that are the rule the test deliberately breaks are listed as *intended* (correct). Where the trained rule did not fit a new flow of this run, the value was checked against ATL105 and the finding listed as *AI rule not applicable* (section 9) with the reason.
4. Every ATL105 text quoted in this report (listed in section 11) was found word for word on the stated page when this report was generated.

## 3. Defects in the test data (must be fixed)

### 3.1 D-01 - Totals Request: card bucket count/amount does not match the transactions of the flow

**2 test cases, 2 findings, 2 test data files** - kind: Test data defect

Rules: `TOTALS_FLOW_MISMATCH` (2).

ATL105:

- Section 9.2 Local Totals, PDF p.72 (printed 9-8): "The grand total includes all transactions except the non-financial transactions grouped in the following categories: • AO—Authorization only"
- Section 9.2 Local Totals, PDF p.72 (printed 9-8): "A Purchase/Capture increases the count and dollar amount of the corresponding category as well as the grand total."
- Section 9.2 Local Totals, PDF p.72 (printed 9-8): "A Reversal decreases the count and dollar amount of the corresponding category as well as the grand total."
- Section 12.6 Totals Data Segment, PDF p.237 (printed 12-20): "Field Nos. 15–17 are sent up to a maximum of 18 times—once for each of the following card types—in the order shown and only when data occurs for a card type."
- Element 16 Card Type Total Count (Chapter 13), PDF p.375 (printed 13-35): "Fixed length of five digits"
- Element 15 Card Type Total Amount (Chapter 13), PDF p.374 (printed 13-34): "Fixed length of eight digits with two assumed decimal places"
- Section 9.2 Local Totals, PDF p.72 (printed 9-8): "A Merchandise Return increases the count and decreases the dollar amount for the corresponding category as well as the grand total."

What is wrong (one example per kind of problem):

- `TOTALS_FLOW_MISMATCH` (TC-025915) - Section 9.2 counts each approved transaction into its card bucket: step 1 purchase $15.00: count +1, amount +$15.00; step 2 reversal $15.00: count -1, amount -$15.00. The CC bucket nets to count 0 and amount 0 (so it is not sent at all), but the file has count 00001 and amount 00000000.

| Test case | Step | Rule | Where (test data file / field) | Value | Expected / fix |
|---|---|---|---|---|---|
| [TC-025915](../../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L27) (BR33_TS1_TC30) | 3 | `TOTALS_FLOW_MISMATCH` | [TD-TC-025915.step3.totals.json](../../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025915.step3.totals.json) | `count 00001, amount 00000000, grand total 00000000` | Leave out the CC bucket and send Grand Total 00000000 |
| [TC-025952](../../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L63) (BR33_TS2_TC30) | 3 | `TOTALS_FLOW_MISMATCH` | [TD-TC-025952.step3.totals.json](../../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025952.step3.totals.json) | `count 00001, amount 00000000, grand total 00000000` | Leave out the CC bucket and send Grand Total 00000000 |

Scenarios: BR33_TS1 (1), BR33_TS2 (1)

**How to check by hand:** Open the Totals Request file, read CardLabel / CardTypeTotalCount / CardTypeTotalAmount / GrandTotal and recompute them from the earlier steps of the same test case (Section 9.2).

**Fix:** Compute the totals from the approved steps of the flow; an Authorization Only goes to the AO bucket and is left out of the grand total; a bucket with net count 0 is not sent; count and amount must agree.

### 3.2 D-07 - Test data does not meet a rule check written in its own test case

**3 test cases, 4 findings, 4 test data files** - kind: Test data defect

Rules: `X_RULE_CHECK` (4).

What is wrong (one example per kind of problem):

- `X_RULE_CHECK` (TC-025960) - The test case asserts 'Appendix J PAN Entry Mode (Table 005 positions 1-2, p.638; follow-on 90 -> 02)' (table_slice_in, expect hold), but in the test data: Table 005 is not sent.

| Test case | Step | Rule | Where (test data file / field) | Value | Expected / fix |
|---|---|---|---|---|---|
| [TC-025960](../../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L70) (BR33_TS3_TC1) | 1 | `X_RULE_CHECK` | test case rule_checks LEG-ENTRY-MODE (step 1) | `Table 005 is not sent` | Correct the test data (or the rule check) so that the assertion holds. |
| [TC-025960](../../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L70) (BR33_TS3_TC1) | 2 | `X_RULE_CHECK` | test case rule_checks LEG-ENTRY-MODE (step 2) | `Table 005 is not sent` | Correct the test data (or the rule check) so that the assertion holds. |
| [TC-025999](../../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L95) (BR33_TS4_TC1) | 1 | `X_RULE_CHECK` | test case rule_checks LEG-ENTRY-MODE (step 1) | `Table 005 is not sent` | Correct the test data (or the rule check) so that the assertion holds. |
| [TC-025976](../../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L76) (BR33_TS3_TC7) | 1 | `X_RULE_CHECK` | test case rule_checks LEG-ENTRY-MODE (step 1) | `Table 005 is not sent` | Correct the test data (or the rule check) so that the assertion holds. |

Scenarios: BR33_TS3 (3), BR33_TS4 (1)

**How to check by hand:** Read the rule_checks entry in test_cases.jsonl and apply it to the test data file.

**Fix:** Correct the test data (or the rule check) so that the test case's own assertion holds.

### 3.3 D-09 - A negative test breaks more than the one rule it is meant to break

**3 test cases, 8 findings, 6 test data files** - kind: Test data defect

Rules: `FIELD_78` (4), `MESSAGE_TYPE` (2), `X_RULE_CHECK` (2).

ATL105:

- Element 78 Prompt Code (Chapter 13), PDF p.400 (printed 13-60): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)."
- Appendix G. Valid Transaction Type Codes, PDF p.545 (printed Appendix G-1): "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion"
- Appendix E. Valid Card Type Codes, PDF p.521 (printed Appendix E-4): "020 Credit Credit"
- Section 11.1 Financial Transactions (Data Section No. 1), PDF p.167 (printed 11-4): "All Financial Transaction Requests contain Element Nos. 55 and 63."

What is wrong (one example per kind of problem):

- `FIELD_78` (TC-025901) - '0040' has Card Type '040', not 020 (Credit).
- `MESSAGE_TYPE` (TC-025972) - The test data root must be 'Financial Transaction Request' or 'EMV Financial Transaction Request'.
- `X_RULE_CHECK` (TC-025972) - The test case asserts 'Appendix J PAN Entry Mode (Table 005 positions 1-2, p.638; follow-on 90 -> 02)' (table_slice_in, expect hold), but in the test data: Table 005 is not sent.

| Test case | Step | Rule | Where (test data file / field) | Value | Expected / fix |
|---|---|---|---|---|---|
| [TC-025901](../../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L13) (BR33_TS1_TC16) | 1 | `FIELD_78` | [TD-TC-025901.step1.purchase.json](../../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025901.step1.purchase.json#L10) | `0040` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '040' = see Appendix E. |
| [TC-025972](../../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L72) (BR33_TS3_TC3) | 1 | `MESSAGE_TYPE` | TD-TC-025972.step1.purchase.json | `Loyalty Card Transaction Request` | Regenerate the test data file. |
| [TC-025972](../../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L72) (BR33_TS3_TC3) | 1 | `X_RULE_CHECK` | test case rule_checks LEG-ENTRY-MODE (step 1) | `Table 005 is not sent` | Correct the test data (or the rule check) so that the assertion holds. |
| [TC-025901](../../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L13) (BR33_TS1_TC16) | 2 | `FIELD_78` | [TD-TC-025901.step2.reversal.json](../../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025901.step2.reversal.json#L10) | `8040` | A value that meets: Transaction Type '8' = Purchase reversal; Card Type '040' = see Appendix E. |
| [TC-025972](../../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L72) (BR33_TS3_TC3) | 2 | `MESSAGE_TYPE` | TD-TC-025972.step2.reversal.json | `Loyalty Card Transaction Request` | Regenerate the test data file. |
| [TC-025972](../../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L72) (BR33_TS3_TC3) | 2 | `X_RULE_CHECK` | test case rule_checks LEG-ENTRY-MODE (step 2) | `Table 005 is not sent` | Correct the test data (or the rule check) so that the assertion holds. |
| [TC-025902](../../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L14) (BR33_TS1_TC17) | 1 | `FIELD_78` | [TD-TC-025902.step1.purchase.json](../../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025902.step1.purchase.json#L10) | `0040` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '040' = see Appendix E. |
| [TC-025902](../../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L14) (BR33_TS1_TC17) | 2 | `FIELD_78` | [TD-TC-025902.step2.reversal.json](../../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025902.step2.reversal.json#L10) | `8040` | A value that meets: Transaction Type '8' = Purchase reversal; Card Type '040' = see Appendix E. |

Scenarios: BR33_TS1 (4), BR33_TS3 (4)

**How to check by hand:** Compare the failing field with the field the test case deliberately changes (flags DELIBERATE_CONSTRAINT_VIOLATION / method deliberate_violation_*).

**Fix:** Keep every other field valid so the decline can only come from the rule under test.

### 3.4 D-11 - Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)

**6 test cases, 9 findings, 9 test data files** - kind: Test data defect

Rules: `FIELD_78` (5), `MESSAGE_TYPE` (4).

ATL105:

- Section 11.1 Financial Transactions (Data Section No. 1), PDF p.167 (printed 11-4): "All Financial Transaction Requests contain Element Nos. 55 and 63."
- Element 78 Prompt Code (Chapter 13), PDF p.400 (printed 13-60): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)."
- Appendix G. Valid Transaction Type Codes, PDF p.545 (printed Appendix G-1): "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion"
- Appendix E. Valid Card Type Codes, PDF p.521 (printed Appendix E-4): "020 Credit Credit"

What is wrong (one example per kind of problem):

- `MESSAGE_TYPE` (TC-025960) - The test data root must be 'Financial Transaction Request' or 'EMV Financial Transaction Request'.
- `FIELD_78` (TC-025915) - '0040' has Card Type '040', not 020 (Credit).

| Test case | Step | Rule | Where (test data file / field) | Value | Expected / fix |
|---|---|---|---|---|---|
| [TC-025960](../../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L70) (BR33_TS3_TC1) | 1 | `MESSAGE_TYPE` | TD-TC-025960.step1.purchase.json | `Loyalty Card Transaction Request` | Regenerate the test data file. |
| [TC-025915](../../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L27) (BR33_TS1_TC30) | 1 | `FIELD_78` | [TD-TC-025915.step1.purchase.json](../../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025915.step1.purchase.json#L10) | `0040` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '040' = see Appendix E. |
| [TC-025960](../../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L70) (BR33_TS3_TC1) | 2 | `MESSAGE_TYPE` | TD-TC-025960.step2.reversal.json | `Loyalty Card Transaction Request` | Regenerate the test data file. |
| [TC-025915](../../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L27) (BR33_TS1_TC30) | 2 | `FIELD_78` | [TD-TC-025915.step2.reversal.json](../../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025915.step2.reversal.json#L10) | `8040` | A value that meets: Transaction Type '8' = Purchase reversal; Card Type '040' = see Appendix E. |
| [TC-025952](../../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L63) (BR33_TS2_TC30) | 1 | `FIELD_78` | [TD-TC-025952.step1.purchase.json](../../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025952.step1.purchase.json#L10) | `0040` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '040' = see Appendix E. |
| [TC-025952](../../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L63) (BR33_TS2_TC30) | 2 | `FIELD_78` | [TD-TC-025952.step2.reversal.json](../../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025952.step2.reversal.json#L10) | `8040` | A value that meets: Transaction Type '8' = Purchase reversal; Card Type '040' = see Appendix E. |
| [TC-025889](../../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L1) (BR33_TS1_TC4) | 1 | `FIELD_78` | [TD-TC-025889.json](../../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025889.json#L10) | `0040` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '040' = see Appendix E. |
| [TC-025999](../../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L95) (BR33_TS4_TC1) | 1 | `MESSAGE_TYPE` | TD-TC-025999.json | `Loyalty Card Transaction Request` | Regenerate the test data file. |
| [TC-025976](../../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L76) (BR33_TS3_TC7) | 1 | `MESSAGE_TYPE` | TD-TC-025976.json | `Loyalty Card Transaction Request` | Regenerate the test data file. |

Scenarios: BR33_TS3 (3), BR33_TS1 (3), BR33_TS2 (2), BR33_TS4 (1)

**How to check by hand:** Open the field named in the finding and apply the ATL105 rule quoted with it.

**Fix:** Correct the value as stated in the finding.

## 4. Defects and issues in the test cases (design, status, expected results)

### 4.1 C-04 - Expected Response Code not stated for a step, or several codes accepted

**3 test cases, 3 findings** - kind: Test case issue to correct

Rules: `EXPECTED_RESPONSE_OPEN` (3).

ATL105:

- Element 83 Response Code (Chapter 13), PDF p.404 (printed 13-64): "0 Approved—Purchase/Capture"
- Element 83 Response Code (Chapter 13), PDF p.404 (printed 13-64): "2 Approved—Authorization only"

What is wrong (one example per kind of problem):

- `EXPECTED_RESPONSE_OPEN` (TC-025960) - The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns.
- `EXPECTED_RESPONSE_OPEN` (TC-025915) - The expected response is left open ('?'), so a run cannot pass or fail on the Response Code. Element 83 has a separate approval code for each kind of transaction.

| Test case | Step | Rule | Where (test data file / field) | Value | Expected / fix |
|---|---|---|---|---|---|
| [TC-025960](../../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L70) (BR33_TS3_TC1) | - | `EXPECTED_RESPONSE_OPEN` | test case expected_response.response_code (step 2) | `any of 0, 2` | State the one expected Response Code for this transaction type (from BUYPASS or a reference run). |
| [TC-025915](../../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L27) (BR33_TS1_TC30) | - | `EXPECTED_RESPONSE_OPEN` | test case step 2 expected_response | `? (FLAG)` | State the expected Response Code for this transaction type (from BUYPASS or a reference run). |
| [TC-025952](../../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L63) (BR33_TS2_TC30) | - | `EXPECTED_RESPONSE_OPEN` | test case step 2 expected_response | `? (FLAG)` | State the expected Response Code for this transaction type (from BUYPASS or a reference run). |

Scenarios: BR33_TS3 (1), BR33_TS1 (1), BR33_TS2 (1)

**How to check by hand:** Open tx_legs[i].expect / steps[i].expected_response: no response_code value; or expected_response.response_code.acceptable_values lists several approval codes (e.g. 0 and 2) for a non-totals step. Approved-Totals codes 5/6/B/D/N/W for a Totals Request are accepted (Element 83, p.404-405).

**Fix:** State the expected Response Code (from BUYPASS or a reference run).

### 4.2 C-10 - Positive test does not send the condition it claims (table, segment or field value)

**1 test case, 1 finding, 1 test data file** - kind: Test case defect

Rules: `X_CONDITION_NOT_SENT` (1).

ATL105:

- Element 111 Variable Information Indicator (Chapter 13), PDF p.422 (printed 13-82): "Fixed length of 3 alphanumeric characters"

What is wrong (one example per kind of problem):

- `X_CONDITION_NOT_SENT` (TC-025960) - The objective "Happy path: Purchase/Capture (returns Universal Unique Identifier) -> Purchase Reversal sending Table 029 Universal Unique Identifier" says the request carries Table 029 Universal Unique Identifier, but the test data does not contain it and the test case names no missing input (status `blocked_verification`). An approval would only prove that the request without Table 029 Universal Unique Identifier is approved - not that Table 029 Universal Unique Identifier is handled.

| Test case | Step | Rule | Where (test data file / field) | Value | Expected / fix |
|---|---|---|---|---|---|
| [TC-025960](../../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L70) (BR33_TS3_TC1) | 1 | `X_CONDITION_NOT_SENT` | [TD-TC-025960.step1.purchase.json](../../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025960.step1.purchase.json) | `Segment 111 tables sent: ` | Add Table 029 to Segment 111 with the data its Appendix I layout requires and recalculate the Segment 111 length - or keep the test out of 'ready' with the missing data named as an open item. |

Scenarios: BR33_TS3 (1)

**How to check by hand:** Read test_objective and the name, then open the test data: the claimed table, segment or value is not in the request, and open_items / awaiting_inputs do not ask for it.

**Fix:** Send the claimed data with the segments it depends on, or keep the test out of 'ready' with the missing input named, or re-scope / withdraw it when the condition does not apply.

## 5. Citation issues (the ATL105 text quoted in the test cases)

### 5.1 Q-03 - Quote is not word-for-word

**2 test cases, 5 findings** - kind: Citation issue

Rules: `QUOTE_PARAPHRASED` (5).

What is wrong (one example per kind of problem):

- `QUOTE_PARAPHRASED` (TC-025999) - The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form.
- `QUOTE_PARAPHRASED` (TC-025999) - The test case quotes "Value Description 1 Final transaction amount may change on EMV transactions only Country Subdivision Field Attributes Description Table n3 Fixed value:" for p.583. Not word-for-word: all its words are on the cited page, but not in this form.
- `QUOTE_PARAPHRASED` (TC-025976) - The test case quotes "Table Data The Service Location Country Code must be present for all transactions when different from the location identified in the Acceptor Country Code." for p.622. Not word-for-word: all its words are on the cited page, but not in this form.
- `QUOTE_PARAPHRASED` (TC-025976) - The test case quotes "0 = False 1 = True Sub Table ID "04" Local Tax Included Indicator Field Attributes Description Sub-Table an2 Fixed Value:" for p.632. Not word-for-word: all its words are on the cited page, but not in this form.
- `QUOTE_PARAPHRASED` (TC-025976) - The test case quotes "Sub Table ID "10" Other Tax Included Indicator Field Attributes Description Sub-Table an2 Fixed Value:" for p.633. Not word-for-word: all its words are on the cited page, but not in this form.

| Test case | Step | Rule | Where (test data file / field) | Value | Expected / fix |
|---|---|---|---|---|---|
| [TC-025999](../../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L95) (BR33_TS4_TC1) | - | `QUOTE_PARAPHRASED` | test case spec_basis | `stored credential POS Entry Mode value of '10'` | Quote the text exactly as it appears on the page. |
| [TC-025999](../../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L95) (BR33_TS4_TC1) | - | `QUOTE_PARAPHRASED` | test case spec_basis | `Value Description 1 Final transaction am…Fixed value:` | Quote the text exactly as it appears on the page. |
| [TC-025976](../../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L76) (BR33_TS3_TC7) | - | `QUOTE_PARAPHRASED` | test case spec_basis | `Table Data The Service Location Country …ountry Code.` | Quote the text exactly as it appears on the page. |
| [TC-025976](../../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L76) (BR33_TS3_TC7) | - | `QUOTE_PARAPHRASED` | test case spec_basis | `0 = False 1 = True Sub Table ID "04" Loc…Fixed Value:` | Quote the text exactly as it appears on the page. |
| [TC-025976](../../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L76) (BR33_TS3_TC7) | - | `QUOTE_PARAPHRASED` | test case spec_basis | `Sub Table ID "10" Other Tax Included Ind…Fixed Value:` | Quote the text exactly as it appears on the page. |

Scenarios: BR33_TS3 (3), BR33_TS4 (2)

**How to check by hand:** Compare the quote with the page text.

**Fix:** Quote word for word.

## 6. Values awaiting client input or run-time values (BLOCKED, not defects)

### 6.1 I-01 - Terminal Identifier is a generated placeholder

**5 test cases, 5 findings** - kind: Awaiting client input / run-time value

Rules: `TERMINAL_PLACEHOLDER` (5).

ATL105:

- Element 102 Terminal Identifier (Chapter 13), PDF p.417 (printed 13-77): "The Terminal Identifier must be assigned by and set up at BUYPASS."
- Element 102 Terminal Identifier (Chapter 13), PDF p.417 (printed 13-77): "State Code (Pos. Nos. 3–4) Any valid 2-character State Code (ANSI® Code)."
- Appendix D. Valid State Codes, PDF p.515 (printed Appendix D-2): "Oregon OR 41"

What is wrong (one example per kind of problem):

- `TERMINAL_PLACEHOLDER` (TC-025901) - The test case flags the merchant as a placeholder (MERCHANT_PLACEHOLDER), so 'JX41894821001' was generated, not assigned by BUYPASS. Its State Code (positions 3-4) '41' = Oregon (OR), United States.

| Test case | Step | Rule | Where (test data file / field) | Value | Expected / fix |
|---|---|---|---|---|---|
| [TC-025901](../../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L13) (BR33_TS1_TC16) | - | `TERMINAL_PLACEHOLDER` | Standard Message Data Segment -> TerminalIdentifier (every step) | `JX41894821001` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. |
| [TC-025915](../../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L27) (BR33_TS1_TC30) | - | `TERMINAL_PLACEHOLDER` | Standard Message Data Segment -> TerminalIdentifier (every step) | `JX41894821001` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. |
| [TC-025952](../../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L63) (BR33_TS2_TC30) | - | `TERMINAL_PLACEHOLDER` | Standard Message Data Segment -> TerminalIdentifier (every step) | `JX41894821001` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. |
| [TC-025889](../../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L1) (BR33_TS1_TC4) | - | `TERMINAL_PLACEHOLDER` | Standard Message Data Segment -> TerminalIdentifier (every step) | `JX41894821001` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. |
| [TC-025902](../../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L14) (BR33_TS1_TC17) | - | `TERMINAL_PLACEHOLDER` | Standard Message Data Segment -> TerminalIdentifier (every step) | `JX41894821001` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. |

Scenarios: BR33_TS1 (4), BR33_TS2 (1)

**How to check by hand:** merchant_provenance = placeholder; flags MERCHANT_PLACEHOLDER.

**Fix:** Client / BUYPASS to supply the real Terminal Identifier.

### 6.2 I-04 - EMV chip data is generated, not from a card / simulator

**5 test cases, 11 findings** - kind: Awaiting client input / run-time value

Rules: `EMV_CA_CHECKSUM_SAMPLE` (5), `EMV_PLACEHOLDER_CRYPTO` (5), `EMV_CONTACTLESS_TEMPLATE` (1).

ATL105:

- Element 190 EMV Chip Data (Chapter 13), PDF p.478 (printed 13-138): "All data elements must contain the exact values that were present on the card to terminal interface."
- Element 187 CA Public Key File Checksum (Chapter 13), PDF p.477 (printed 13-137): "Once received, the checksum must be used for all subsequent EMV transaction requests from this device."
- Appendix R. EMV Chip Data Example, PDF p.697 (printed Appendix R-1): "The below table does not contain complete list of tags."

What is wrong (one example per kind of problem):

- `EMV_CA_CHECKSUM_SAMPLE` (TC-025901) - The format is right (25 digits), but the value must be the checksum received in the device's last CA Public Key File Load; the test case marks it as a configured test-data value.
- `EMV_PLACEHOLDER_CRYPTO` (TC-025901) - ATL105 requires the exact values from the card-to-terminal interface; generated values cannot be authenticated by the issuer.
- `EMV_CONTACTLESS_TEMPLATE` (TC-025952) - The contactless request carries the same tags as the contact requests and no contactless-specific tag (9F6E, 9F6D, 9F7C, 9F66). ATL105 Appendix R lists an example only, so this cannot be decided from the spec.

| Test case | Step | Rule | Where (test data file / field) | Value | Expected / fix |
|---|---|---|---|---|---|
| [TC-025901](../../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L13) (BR33_TS1_TC16) | - | `EMV_CA_CHECKSUM_SAMPLE` | EMV Request Data Segment -> CAPublicKeyFileChecksum (every EMV request) | `2012091700000100000102171` | Confirm the checksum of the host's current CA Public Key file before execution. |
| [TC-025901](../../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L13) (BR33_TS1_TC16) | - | `EMV_PLACEHOLDER_CRYPTO` | EMV Request Data Segment -> EMVChipData (every EMV request) | `9F26=42D14428CD8A907A, 9F36=08C6, 9F37=B…5=8000008000` | Produce the chip data with a card simulator / HSM before execution. |
| [TC-025952](../../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L63) (BR33_TS2_TC30) | - | `EMV_CONTACTLESS_TEMPLATE` | EMV Request Data Segment -> EMVChipData (every EMV request) | `22 tags, CVM 9F34 = 5E0302` | Confirm the contactless chip data with a MasterCard contactless (M/Chip) kernel trace. |
| [TC-025915](../../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L27) (BR33_TS1_TC30) | - | `EMV_CA_CHECKSUM_SAMPLE` | EMV Request Data Segment -> CAPublicKeyFileChecksum (every EMV request) | `2012091700000100000102171` | Confirm the checksum of the host's current CA Public Key file before execution. |
| [TC-025915](../../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L27) (BR33_TS1_TC30) | - | `EMV_PLACEHOLDER_CRYPTO` | EMV Request Data Segment -> EMVChipData (every EMV request) | `9F26=151651F20ADF8248, 9F36=E4D1, 9F37=7…5=8000008000` | Produce the chip data with a card simulator / HSM before execution. |
| [TC-025952](../../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L63) (BR33_TS2_TC30) | - | `EMV_CA_CHECKSUM_SAMPLE` | EMV Request Data Segment -> CAPublicKeyFileChecksum (every EMV request) | `2012091700000100000102171` | Confirm the checksum of the host's current CA Public Key file before execution. |
| [TC-025952](../../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L63) (BR33_TS2_TC30) | - | `EMV_PLACEHOLDER_CRYPTO` | EMV Request Data Segment -> EMVChipData (every EMV request) | `9F26=B5D98AFE01B914FF, 9F36=21D1, 9F37=D…5=8000008000` | Produce the chip data with a card simulator / HSM before execution. |
| [TC-025889](../../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L1) (BR33_TS1_TC4) | - | `EMV_CA_CHECKSUM_SAMPLE` | EMV Request Data Segment -> CAPublicKeyFileChecksum (every EMV request) | `2012091700000100000102171` | Confirm the checksum of the host's current CA Public Key file before execution. |
| [TC-025889](../../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L1) (BR33_TS1_TC4) | - | `EMV_PLACEHOLDER_CRYPTO` | EMV Request Data Segment -> EMVChipData (every EMV request) | `9F26=03D192FD0C9D4A64, 9F36=BAFA, 9F37=D…5=8000008000` | Produce the chip data with a card simulator / HSM before execution. |
| [TC-025902](../../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L14) (BR33_TS1_TC17) | - | `EMV_CA_CHECKSUM_SAMPLE` | EMV Request Data Segment -> CAPublicKeyFileChecksum (every EMV request) | `2012091700000100000102171` | Confirm the checksum of the host's current CA Public Key file before execution. |
| [TC-025902](../../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L14) (BR33_TS1_TC17) | - | `EMV_PLACEHOLDER_CRYPTO` | EMV Request Data Segment -> EMVChipData (every EMV request) | `9F26=BFC88F4A31515388, 9F36=CB00, 9F37=9…5=8000008000` | Produce the chip data with a card simulator / HSM before execution. |

Scenarios: BR33_TS1 (8), BR33_TS2 (3)

**How to check by hand:** See the EMV finding text in the guide / sheet.

**Fix:** Use chip data captured from the client's test card or card simulator.

### 6.3 I-05 - Totals Request device versions are generated placeholders

**2 test cases, 2 findings, 2 test data files** - kind: Awaiting client input / run-time value

Rules: `TOTALS_VERSION_PLACEHOLDER` (2).

ATL105:

- Element 43 Hardware Version (Chapter 13), PDF p.386 (printed 13-46): "Fixed length of four or eight alphanumeric characters"
- Element 96 Software Version (Chapter 13), PDF p.414 (printed 13-74): "Fixed length of eight alphanumeric characters"
- Element 39 Firmware Version (Chapter 13), PDF p.384 (printed 13-44): "Fixed length of eight alphanumeric characters"

What is wrong (one example per kind of problem):

- `TOTALS_VERSION_PLACEHOLDER` (TC-025915) - ATL105 requires the device's hardware, software and firmware versions on a Totals Request. The test case generated random values, so they do not identify a certified device.

| Test case | Step | Rule | Where (test data file / field) | Value | Expected / fix |
|---|---|---|---|---|---|
| [TC-025915](../../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L27) (BR33_TS1_TC30) | 3 | `TOTALS_VERSION_PLACEHOLDER` | [TD-TC-025915.step3.totals.json](../../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025915.step3.totals.json) | `REXCJU5R, GZHE3U6N, 7PGHTZ5S` | Use the versions of the certified device that runs the test. |
| [TC-025952](../../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L63) (BR33_TS2_TC30) | 3 | `TOTALS_VERSION_PLACEHOLDER` | [TD-TC-025952.step3.totals.json](../../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025952.step3.totals.json) | `3IWVAMN9, SZUFD4V8, W0INC13T` | Use the versions of the certified device that runs the test. |

Scenarios: BR33_TS1 (1), BR33_TS2 (1)

**How to check by hand:** Hardware/Software/Firmware Version hold random strings.

**Fix:** Client to supply the versions of the certified device.

### 6.4 I-06 - Optional segment content is synthesized - real client data needed before an approval can be expected

**3 test cases, 4 findings, 4 test data files** - kind: Awaiting client input / run-time value

Rules: `X_SYNTHESIZED_CONTENT` (4).

ATL105:

- Section 12.7 Loyalty Card Data Segment, PDF p.238 (printed 12-21): "It has a maximum length of 142 alphanumeric characters"

What is wrong (one example per kind of problem):

- `X_SYNTHESIZED_CONTENT` (TC-025960) - The test case generated the Segment 108 values itself (format_synthesis); they are placeholders, so BUYPASS cannot be expected to approve them. Needed: the merchant's loyalty program data and loyalty card.

| Test case | Step | Rule | Where (test data file / field) | Value | Expected / fix |
|---|---|---|---|---|---|
| [TC-025960](../../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L70) (BR33_TS3_TC1) | 1 | `X_SYNTHESIZED_CONTENT` | [TD-TC-025960.step1.purchase.json](../../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025960.step1.purchase.json) | `format_synthesis` | Client to supply the merchant's loyalty program data and loyalty card; keep the test case out of 'ready' until then. |
| [TC-025960](../../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L70) (BR33_TS3_TC1) | 2 | `X_SYNTHESIZED_CONTENT` | [TD-TC-025960.step2.reversal.json](../../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025960.step2.reversal.json) | `format_synthesis` | Client to supply the merchant's loyalty program data and loyalty card; keep the test case out of 'ready' until then. |
| [TC-025999](../../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L95) (BR33_TS4_TC1) | 1 | `X_SYNTHESIZED_CONTENT` | [TD-TC-025999.json](../../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025999.json) | `format_synthesis` | Client to supply the merchant's loyalty program data and loyalty card; keep the test case out of 'ready' until then. |
| [TC-025976](../../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L76) (BR33_TS3_TC7) | 1 | `X_SYNTHESIZED_CONTENT` | [TD-TC-025976.json](../../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025976.json) | `format_synthesis` | Client to supply the merchant's loyalty program data and loyalty card; keep the test case out of 'ready' until then. |

Scenarios: BR33_TS3 (3), BR33_TS4 (1)

**How to check by hand:** In test_cases.jsonl the segment fields have method format_synthesis / spec_tlv_composite.

**Fix:** Client to supply the data listed in the finding; keep the test case out of 'ready' until then.

### 6.5 I-12 - Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value)

**9 test cases, 36 findings, 15 test data files** - kind: Awaiting client input / run-time value

Rules: `KB_DECLARED_STAND_IN` (36).

What is wrong (one example per kind of problem):

- `KB_DECLARED_STAND_IN` (TC-025960) - Declared stand-in: test_data_meta/TD-TC-025960.step1.purchase.meta.json lists AccountNumber = '5560943194688547' as awaiting_client_value. The validator reported D-06 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5560943194688547'.
- `KB_DECLARED_STAND_IN` (TC-025960) - Declared stand-in: test_data_meta/TD-TC-025960.step1.purchase.meta.json lists CardDiscretionaryBlockData = '31031019593388021110' as awaiting_client_value (replaced by data read from the card (p.371) of the client's test card, together with its Account Number). The validator reported D-06 X_TD_DIFFERS_FROM_TC: Card Discretionary Block Data is sent although the test case omits it - The test case leaves Card Discretionary Block Data out (method awaiting_client_value), but the file sends '31031019593388021110'.
- `KB_DECLARED_STAND_IN` (TC-025960) - Declared stand-in: test_data_meta/TD-TC-025960.step1.purchase.meta.json lists LoyaltyTrack2Data = '25053942068204728356593852548325402785' as awaiting_client_value. The validator reported D-06 X_TD_DIFFERS_FROM_TC: Loyalty Track 2 Data is sent although the test case omits it - The test case leaves Loyalty Track 2 Data out (method awaiting_client_value), but the file sends '25053942068204728356593852548325402785'.
- `KB_DECLARED_STAND_IN` (TC-025960) - Declared stand-in: test_data_meta/TD-TC-025960.step2.reversal.meta.json lists AccountNumber = '5560943194688547' as awaiting_client_value. The validator reported D-06 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5560943194688547'.
- `KB_DECLARED_STAND_IN` (TC-025960) - Declared stand-in: test_data_meta/TD-TC-025960.step2.reversal.meta.json lists CardDiscretionaryBlockData = '3103' as awaiting_client_value (replaced by expiration date YYMM (follow-on, p.105) of the client's test card, together with its Account Number). The validator reported D-06 X_TD_DIFFERS_FROM_TC: Card Discretionary Block Data is sent although the test case omits it - The test case leaves Card Discretionary Block Data out (method awaiting_client_value), but the file sends '3103'.
- `KB_DECLARED_STAND_IN` (TC-025960) - Declared stand-in: test_data_meta/TD-TC-025960.step2.reversal.meta.json lists LoyaltyTrack2Data = '19375874138676354238218895019277009243' as awaiting_client_value. The validator reported D-06 X_TD_DIFFERS_FROM_TC: Loyalty Track 2 Data is sent although the test case omits it - The test case leaves Loyalty Track 2 Data out (method awaiting_client_value), but the file sends '19375874138676354238218895019277009243'.
- `KB_DECLARED_STAND_IN` (TC-025889) - Declared stand-in: test_data_meta/TD-TC-025889.meta.json lists AccountNumber = '5533294894393242' as awaiting_client_value. The validator reported D-06 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5533294894393242'.
- `KB_DECLARED_STAND_IN` (TC-025889) - Declared stand-in: test_data_meta/TD-TC-025889.meta.json lists CardDiscretionaryBlockData = '29022013975403846910' as awaiting_client_value (replaced by data read from the card (p.371) of the client's test card, together with its Account Number). The validator reported D-06 X_TD_DIFFERS_FROM_TC: Card Discretionary Block Data is sent although the test case omits it - The test case leaves Card Discretionary Block Data out (method awaiting_client_value), but the file sends '29022013975403846910'.
- `KB_DECLARED_STAND_IN` (TC-025999) - Declared stand-in: test_data_meta/TD-TC-025999.meta.json lists LoyaltyTrack2Data = '86285219914398551246169768944025667548' as awaiting_client_value. The validator reported D-06 X_TD_DIFFERS_FROM_TC: Loyalty Track 2 Data is sent although the test case omits it - The test case leaves Loyalty Track 2 Data out (method awaiting_client_value), but the file sends '86285219914398551246169768944025667548'.

| Test case | Step | Rule | Where (test data file / field) | Value | Expected / fix |
|---|---|---|---|---|---|
| [TC-025960](../../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L70) (BR33_TS3_TC1) | 1 | `KB_DECLARED_STAND_IN` | [TD-TC-025960.step1.purchase.json](../../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025960.step1.purchase.json#L14) | `5560943194688547` | Client to supply the value; recalculate the segment length when it is filled in. |
| [TC-025960](../../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L70) (BR33_TS3_TC1) | 1 | `KB_DECLARED_STAND_IN` | [TD-TC-025960.step1.purchase.json](../../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025960.step1.purchase.json#L15) | `31031019593388021110` | Client to supply the value; recalculate the segment length when it is filled in. |
| [TC-025960](../../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L70) (BR33_TS3_TC1) | 1 | `KB_DECLARED_STAND_IN` | TD-TC-025960.step1.purchase.json -> Loyalty Card Data Segment -> LoyaltyTrack2Data | `25053942068204728356593852548325402785` | Client to supply the value; recalculate the segment length when it is filled in. |
| [TC-025960](../../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L70) (BR33_TS3_TC1) | 2 | `KB_DECLARED_STAND_IN` | [TD-TC-025960.step2.reversal.json](../../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025960.step2.reversal.json#L14) | `5560943194688547` | Client to supply the value; recalculate the segment length when it is filled in. |
| [TC-025960](../../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L70) (BR33_TS3_TC1) | 2 | `KB_DECLARED_STAND_IN` | [TD-TC-025960.step2.reversal.json](../../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025960.step2.reversal.json#L15) | `3103` | Client to supply the value; recalculate the segment length when it is filled in. |
| [TC-025960](../../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L70) (BR33_TS3_TC1) | 2 | `KB_DECLARED_STAND_IN` | TD-TC-025960.step2.reversal.json -> Loyalty Card Data Segment -> LoyaltyTrack2Data | `19375874138676354238218895019277009243` | Client to supply the value; recalculate the segment length when it is filled in. |
| [TC-025889](../../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L1) (BR33_TS1_TC4) | 1 | `KB_DECLARED_STAND_IN` | [TD-TC-025889.json](../../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025889.json#L14) | `5533294894393242` | Client to supply the value; recalculate the segment length when it is filled in. |
| [TC-025889](../../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L1) (BR33_TS1_TC4) | 1 | `KB_DECLARED_STAND_IN` | [TD-TC-025889.json](../../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025889.json#L15) | `29022013975403846910` | Client to supply the value; recalculate the segment length when it is filled in. |
| [TC-025999](../../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L95) (BR33_TS4_TC1) | 1 | `KB_DECLARED_STAND_IN` | TD-TC-025999.json -> Loyalty Card Data Segment -> LoyaltyTrack2Data | `86285219914398551246169768944025667548` | Client to supply the value; recalculate the segment length when it is filled in. |
| [TC-025901](../../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L13) (BR33_TS1_TC16) | 1 | `KB_DECLARED_STAND_IN` | [TD-TC-025901.step1.purchase.json](../../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025901.step1.purchase.json#L14) | `5567770827052574` | Client to supply the value; recalculate the segment length when it is filled in. |
| [TC-025901](../../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L13) (BR33_TS1_TC16) | 1 | `KB_DECLARED_STAND_IN` | [TD-TC-025901.step1.purchase.json](../../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025901.step1.purchase.json#L15) | `31102010637596204910` | Client to supply the value; recalculate the segment length when it is filled in. |
| [TC-025901](../../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L13) (BR33_TS1_TC16) | 2 | `KB_DECLARED_STAND_IN` | [TD-TC-025901.step2.reversal.json](../../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025901.step2.reversal.json#L14) | `5567770827052574` | Client to supply the value; recalculate the segment length when it is filled in. |
| … | | 24 more in the sheet (Findings, filter on I-12) | | | |

Scenarios: BR33_TS3 (15), BR33_TS1 (14), BR33_TS2 (4), BR33_TS4 (3)

**How to check by hand:** Open the step's test_data_meta/<file>.meta.json: valueSubstitutions lists the field with kind awaiting_client_value; the test case lists it in awaiting_inputs.

**Fix:** Client to supply the value; recalculate the segment length when it is filled in.

## 7. Points to confirm with BUYPASS / SME

### 7.1 C-07 - 'Different terminal' negative uses a generated terminal that is not set up at BUYPASS

**1 test case, 1 finding, 1 test data file** - kind: To confirm with BUYPASS / SME

Rules: `X_NEG_RANDOM_TERMINAL` (1).

ATL105:

- Element 102 Terminal Identifier (Chapter 13), PDF p.417 (printed 13-77): "The Terminal Identifier must be assigned by and set up at BUYPASS."
- Section 2.3.1 Time-out by Customer's Host/Controller/POS System, PDF p.40 (printed 2-5): "A TOR must be sent from the same device as the original financial transaction request that resulted in the TOR."

What is wrong (one example per kind of problem):

- `X_NEG_RANDOM_TERMINAL` (TC-025902) - Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule.

| Test case | Step | Rule | Where (test data file / field) | Value | Expected / fix |
|---|---|---|---|---|---|
| [TC-025902](../../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L14) (BR33_TS1_TC17) | 2 | `X_NEG_RANDOM_TERMINAL` | [TD-TC-025902.step2.reversal.json](../../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025902.step2.reversal.json#L9) | `JX41894821002` | Use a second real terminal of the same merchant. |

Scenarios: BR33_TS1 (1)

**How to check by hand:** Read the follow-on step's Terminal Identifier: method deliberate_violation_missing_carry, a generated value.

**Fix:** Use a second real terminal of the same merchant so the decline proves the same-device rule.

### 7.2 C-08 - Same request as another test case (difference only on the device / response side)

**1 test case, 1 finding, 1 test data file** - kind: To confirm with BUYPASS / SME

Rules: `X_SAME_REQUEST` (1).

What is wrong (one example per kind of problem):

- `X_SAME_REQUEST` (TC-025976) - Apart from the Sequence Number the message is identical to TC-025961 (all segments compared). TC-025961 expects 0; this test expects 4. What makes the two tests different is not in the message sent to BUYPASS.

| Test case | Step | Rule | Where (test data file / field) | Value | Expected / fix |
|---|---|---|---|---|---|
| [TC-025976](../../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L76) (BR33_TS3_TC7) | 1 | `X_SAME_REQUEST` | TD-TC-025976.json vs TD-TC-025961.json | `expected 4 vs 0` | Check the difference on the device / in the response; optionally use another card. |

Scenarios: BR33_TS3 (1)

**How to check by hand:** Compare both test data files: identical apart from the Sequence Number.

**Fix:** Check the difference on the device or in the response; optionally use another card.

### 7.3 S-03 - Segment length: ATL105 Field Separator rule of the segment is unclear

**4 test cases, 6 findings, 6 test data files** - kind: To confirm with BUYPASS / SME

Rules: `X_SEGMENT_LENGTH_UNCLEAR` (6).

ATL105:

- Section 12.38 Network Token Data Request Segment, PDF p.310 (printed 12-93): "There is a Field Separator between Field Nos. 1 and 2."
- Section 12.38 Network Token Data Request Segment, PDF p.310 (printed 12-93): "Field Separators are not there between the elements in Network Token Data Layouts."
- Section 12.7 Loyalty Card Data Segment, PDF p.238 (printed 12-21): "All fields are separated by Field Separators, with a Field Separator following Field No. 13."
- Section 12.7 Loyalty Card Data Segment, PDF p.238 (printed 12-21): "It has a maximum length of 142 alphanumeric characters"

What is wrong (one example per kind of problem):

- `X_SEGMENT_LENGTH_UNCLEAR` (TC-025960) - '120' assumes a Field Separator after every field (120). ATL105 reads differently for this segment - Field Separators up to Field 13 only (literal reading of p.238): 118.

| Test case | Step | Rule | Where (test data file / field) | Value | Expected / fix |
|---|---|---|---|---|---|
| [TC-025960](../../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L70) (BR33_TS3_TC1) | 1 | `X_SEGMENT_LENGTH_UNCLEAR` | [TD-TC-025960.step1.purchase.json](../../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025960.step1.purchase.json#L7) | `120` | Confirm the Field Separator rule of this segment with BUYPASS. |
| [TC-025960](../../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L70) (BR33_TS3_TC1) | 2 | `X_SEGMENT_LENGTH_UNCLEAR` | [TD-TC-025960.step2.reversal.json](../../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025960.step2.reversal.json#L7) | `120` | Confirm the Field Separator rule of this segment with BUYPASS. |
| [TC-025972](../../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L72) (BR33_TS3_TC3) | 1 | `X_SEGMENT_LENGTH_UNCLEAR` | [TD-TC-025972.step1.purchase.json](../../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025972.step1.purchase.json#L7) | `120` | Confirm the Field Separator rule of this segment with BUYPASS. |
| [TC-025972](../../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L72) (BR33_TS3_TC3) | 2 | `X_SEGMENT_LENGTH_UNCLEAR` | [TD-TC-025972.step2.reversal.json](../../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025972.step2.reversal.json#L7) | `120` | Confirm the Field Separator rule of this segment with BUYPASS. |
| [TC-025999](../../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L95) (BR33_TS4_TC1) | 1 | `X_SEGMENT_LENGTH_UNCLEAR` | [TD-TC-025999.json](../../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025999.json#L7) | `120` | Confirm the Field Separator rule of this segment with BUYPASS. |
| [TC-025976](../../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L76) (BR33_TS3_TC7) | 1 | `X_SEGMENT_LENGTH_UNCLEAR` | [TD-TC-025976.json](../../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025976.json#L7) | `120` | Confirm the Field Separator rule of this segment with BUYPASS. |

Scenarios: BR33_TS3 (5), BR33_TS4 (1)

**How to check by hand:** Recalculate the length under both readings shown in the finding.

**Fix:** Confirm with BUYPASS.

## 8. Negative tests - intended violations (correct)

2 negative test cases break their rule as designed (2 findings). They are not defects; check that each test breaks only that rule.

| Rule | Findings | Example |
|---|---:|---|
| `LINK_SEQUENCENUMBER` | 1 | TC-025901 step 2: Step 2: same sequence number as the original - check failed - Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined |
| `LINK_TERMINALIDENTIFIER` | 1 | TC-025902 step 2: Step 2: same terminal as the original - check failed - Single rule broken: Purchase/Capture -> Purchase Reversal with Terminal Identifier not matching the original -> declined |

## 9. AI validator rules that did not apply to this run (value checked - correct)

| Rule | Findings | Test cases | Why the value is correct |
|---|---:|---:|---|

Replaced by the extended checks for this run: `SAME_REQUEST_AS_OTHER_TC` (compared only Segment 100 and Tables 005/031, so test cases with extra segments looked identical) and `EXTRA_SEGMENTS` (the trained validator did not read segments 101-153; section 2 point 2 now checks them).

Run-wide checks (all 234 test cases of the run were validated so that these checks see every test case): 19 single-step test cases send the same request as an earlier test case (all segments compared); 232 new transactions checked for a unique Sequence Number per terminal, 0 duplicate(s).

## 10. Result per scenario

| Scenario | Name | Context | Test cases | FAIL | BLOCKED | REVIEW | PASS | DEVICE | Main defects |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| BR33_TS1 | Purchase/Capture – EMV Contact Chip | GENERAL | 4 | 4 | 0 | 0 | 0 | 0 | D-09 (4), D-11 (3), D-01 (1) |
| BR33_TS2 | Purchase/Capture – EMV Contactless Chip | GENERAL | 1 | 1 | 0 | 0 | 0 | 0 | D-11 (2), D-01 (1) |
| BR33_TS3 | Purchase/Capture – Magnetic Stripe | GENERAL | 3 | 3 | 0 | 0 | 0 | 0 | D-09 (4), D-11 (3), D-07 (3) |
| BR33_TS4 | Purchase/Capture – Contactless Magnetic Stripe | GENERAL | 1 | 1 | 0 | 0 | 0 | 0 | D-11 (1), D-07 (1) |

## 11. ATL105 references used

| Reference | Section | PDF p. | Printed | Text (verified on the page) |
|---|---|---:|---|---|
| APPD-41 | Appendix D. Valid State Codes | 515 | Appendix D-2 | Oregon OR 41 |
| APPE-020 | Appendix E. Valid Card Type Codes | 521 | Appendix E-4 | 020 Credit Credit |
| APPG-0 | Appendix G. Valid Transaction Type Codes | 545 | Appendix G-1 | 0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion |
| APPG-8 | Appendix G. Valid Transaction Type Codes | 546 | Appendix G-2 | 8 Purchase reversal Purchase reversal/void |
| APPI-005 | Appendix I. Variable Information Data Layouts - Point-of-Service Entry Mode Information (Table 005) | 555 | Appendix I-6 | Point-of-Service Entry Mode Information |
| APPI-006 | Appendix I. Variable Information Data Layouts - Currency Code Information (Table 006) | 555 | Appendix I-6 | Identifies the currency of the country in which the transaction originated. [Default value: 840 (United States)] |
| APPI-030 | Appendix I. Variable Information Data Layouts - POS Condition Code (Table 030) | 568 | Appendix I-19 | Required for all EMV transactions, all internet based transactions (Ex: Mobile Commerce, ecommerce and In App), and all Credential on File transactions. |
| APPI-031 | Appendix I. Variable Information Data Layouts - Point-of-Service Terminal Capability Codes (Table 031) | 569 | Appendix I-20 | Terminal Capability values must be populated for all transactions |
| APPI-031-12 | Appendix I. Variable Information Data Layouts - Point-of-Service Terminal Capability Codes (Table 031) | 569 | Appendix I-20 | 12 = Hybrid Integrated Circuit Card Reader (Contact Chip & Contactless Chip) Capabilities |
| APPJ-05 | Appendix J. Valid Point-of-Service Entry Mode Codes | 638 | Appendix J-1 | 05 Integrated circuit card (ICC) read – CVV data reliable (used for EMV chip read) |
| APPJ-07 | Appendix J. Valid Point-of-Service Entry Mode Codes | 638 | Appendix J-1 | 07 Contactless chip read (used for contactless chip) |
| APPJ-PERSIST | Appendix J. Valid Point-of-Service Entry Mode Codes | 638 | Appendix J-1 | These transactions will use the same PAN Entry Mode code as their corresponding original Purchase or Authorization transaction |
| APPJ-PIN1 | Appendix J. Valid Point-of-Service Entry Mode Codes | 639 | Appendix J-2 | 1 PIN entry capability (including both EMV Contact and Contactless) |
| APPQ | Appendix Q. Valid National Point-of-Service Condition Codes | 690 | Appendix Q-1 | This appendix lists valid entries for Variable Information (Element No. 113), Table ID 030 The National Point-of-Service Condition Codes data element contains the following elements: • Terminal Class (Position Nos. 1–3) • Presentation Type (Position Nos. 4–7) • Security Condition (Position No. 8) • Terminal Type (Position Nos. 9–10) |
| APPQ-010-04 | Appendix Q. Valid National Point-of-Service Condition Codes | 693 | Appendix Q-4 | 010 04 Attended on premise Card acceptor-operated ECR |
| APPQ-CLASS | Appendix Q. Valid National Point-of-Service Condition Codes | 691 | Appendix Q-2 | Position No. 1 Value Description 0 Attended 1 Unattended 2–7 Reserved for national use 8–9 Reserved for private use Position No. 2 Value Description 0 Customer-operated 1 Card acceptor-operated 2 Administrative 3–7 Reserved for national use 8–9 Reserved for private use Position No. 3 Value Description 0 On premise 1 Off premise |
| APPQ-PRES | Appendix Q. Valid National Point-of-Service Condition Codes | 696 | Appendix Q-7 | Position Nos. 4–7 Presentation Type Description 0000 Customer and card present 0100 Customer present; card not present 1000 Customer not present; card present 1100 Customer not present; card not present 2100 Mail and/or telephone order 8800 Preauthorized purchase |
| APPQ-SEC | Appendix Q. Valid National Point-of-Service Condition Codes | 696 | Appendix Q-7 | Security Condition Value Description 0 No security concern 1 Suspected fraud 2 Identification verified 3 Electronic commerce transaction with digital signature |
| APPQ-TYPE | Appendix Q. Valid National Point-of-Service Condition Codes | 692 | Appendix Q-3 | Value Description 00 Administrative terminal 01 Point-of-service terminal 02 ATM 03 Home terminal 04 ECR 05 Dial terminal 06 Traveler's check machine 07 Fuel machine |
| APPR-9C | Appendix R. EMV Chip Data Example | 697 | Appendix R-1 | 9C\01\00\ Transaction type |
| APPR-9F02 | Appendix R. EMV Chip Data Example | 697 | Appendix R-1 | 9F\02\06\00\00\00\00\09\00\ Amount, authorized (numeric) |
| APPR-NOTE | Appendix R. EMV Chip Data Example | 697 | Appendix R-1 | The below table does not contain complete list of tags. |
| APPR-PKT | Appendix R. EMV Chip Data Example | 697 | Appendix R-1 | 01\06 EMV/Chip Data length (BCD packed) |
| APPT-1 | Appendix T. EMV Additional Information Data Layouts - EMV Table Data | 701 | Appendix T-1 | EMVYES This code indicates that the device is able to receive EMV Table Data. |
| APPT-1-LEN | Appendix T. EMV Additional Information Data Layouts - EMV Table Data | 701 | Appendix T-1 | Maximum Length n6 Len.: 6 |
| APPT-1-NOT | Appendix T. EMV Additional Information Data Layouts - EMV Table Data | 701 | Appendix T-1 | EMVNOT This code indicates that the device is unable to receive EMV Table Data. |
| EL102 | Element 102 Terminal Identifier (Chapter 13) | 417 | 13-77 | The Terminal Identifier must be assigned by and set up at BUYPASS. |
| EL102-STATE | Element 102 Terminal Identifier (Chapter 13) | 417 | 13-77 | State Code (Pos. Nos. 3–4) Any valid 2-character State Code (ANSI® Code). |
| EL105 | Element 105 Totals Date (Chapter 13) | 419 | 13-79 | Fixed length of six digits |
| EL111 | Element 111 Variable Information Indicator (Chapter 13) | 422 | 13-82 | Fixed length of 3 alphanumeric characters |
| EL118-EMV | Element 118 EMV Additional Information (Chapter 13) | 439 | 13-99 | When EMV Additional Information Indicator has a value of 001, EMV table data is included here. |
| EL12-MAX | Element 12 Card Discretionary Block Data (Chapter 13) | 371 | 13-31 | Account Number and Card Discretionary Block Data combined do not exceed 76 characters for Track 1 or 37 characters for Track 2. |
| EL12-TRACK2 | Element 12 Card Discretionary Block Data (Chapter 13) | 371 | 13-31 | Account Number is considered the data before the = character, and Card Discretionary Block Data is considered the data after the = character. |
| EL121 | Element 121 Partial Approval Indicator (Chapter 13) | 440 | 13-100 | This value indicates that the Merchant supports credit/debit/fleet Partial Approval transactions. |
| EL13 | Element 13 Card Label (Chapter 13) | 372 | 13-32 | Fixed length of four alphanumeric characters; left-aligned and space-filled |
| EL15 | Element 15 Card Type Total Amount (Chapter 13) | 374 | 13-34 | Fixed length of eight digits with two assumed decimal places |
| EL16 | Element 16 Card Type Total Count (Chapter 13) | 375 | 13-35 | Fixed length of five digits |
| EL16-VAL | Element 16 Card Type Total Count (Chapter 13) | 375 | 13-35 | Valid Codes/Values: 00001–99999 |
| EL17 | Element 17 Cash Amount (Chapter 13) | 375 | 13-35 | Identifies the cash back amount of a transaction. |
| EL187 | Element 187 CA Public Key File Checksum (Chapter 13) | 476 | 13-136 | Fixed length of 25 bytes |
| EL187-REQ | Element 187 CA Public Key File Checksum (Chapter 13) | 476 | 13-136 | Required in the EMV Financial Transaction Request. |
| EL187-USE | Element 187 CA Public Key File Checksum (Chapter 13) | 477 | 13-137 | Once received, the checksum must be used for all subsequent EMV transaction requests from this device. |
| EL188 | Element 188 EMV Card Sequence Number (Chapter 13) | 477 | 13-137 | Fixed length of three bytes, right-aligned and padded with zeroes |
| EL188-VAL | Element 188 EMV Card Sequence Number (Chapter 13) | 477 | 13-137 | Valid Codes/Values: 000—099 EMV Card Sequence Number is supplied by the EMV chip card |
| EL189 | Element 189 EMV Chip Data Length (Chapter 13) | 477 | 13-137 | Identifies the length of the following field, EMV Chip Data, in an EMV transaction request and response. |
| EL190-AID | Element 190 EMV Chip Data (Chapter 13) | 478 | 13-138 | the Application ID (AID) TLV (tag 9F06) or Dedicated File Name (tag 84) must be included in Data Element No. 190 (EMV Chip Data). |
| EL190-BIN | Element 190 EMV Chip Data (Chapter 13) | 478 | 13-138 | All fields after the table length are in binary format. |
| EL190-EXACT | Element 190 EMV Chip Data (Chapter 13) | 478 | 13-138 | All data elements must contain the exact values that were present on the card to terminal interface. |
| EL190-NO5A57 | Element 190 EMV Chip Data (Chapter 13) | 478 | 13-138 | Tag ‘5A’ (PAN) and Tag ‘57’ (Track 2 equivalent data) must not be included in Data Element 190 — EMV Chip Data. |
| EL190-TLV | Element 190 EMV Chip Data (Chapter 13) | 478 | 13-138 | EMV data elements include a series of TLV (Tag/Length/Value) combinations which are required for processing EMV transactions. |
| EL191 | Element 191 EMV Additional Information Indicator (Chapter 13) | 479 | 13-139 | 001 EMV table data |
| EL192 | Element 192 EMV Additional Information Length (Chapter 13) | 480 | 13-140 | Valid Codes/Values: 001–985 |
| EL2 | Element 2 Account Number (Chapter 13) | 364 | 13-24 | a variable length (up to 24 alphanumeric bytes) Account Number |
| EL20 | Element 20 Currency Code (Chapter 13) | 376 | 13-36 | Fixed length of three digits |
| EL39 | Element 39 Firmware Version (Chapter 13) | 384 | 13-44 | Fixed length of eight alphanumeric characters |
| EL42 | Element 42 Grand Total (Chapter 13) | 386 | 13-46 | Fixed length of eight digits with two assumed decimal places |
| EL43 | Element 43 Hardware Version (Chapter 13) | 386 | 13-46 | Fixed length of four or eight alphanumeric characters |
| EL44 | Element 44 Information Byte (Chapter 13) | 386 | 13-46 | 0 Single-message transmission |
| EL5-FMT | Element 5 Approval Number (Chapter 13) | 368 | 13-28 | Fixed length of six alphanumeric characters; space-filled |
| EL5-PRE | Element 5 Approval Number (Chapter 13) | 368 | 13-28 | If it is included in a Purchase Request, then the Purchase Request is considered preauthorized, and BUYPASS does not go out for authorization. |
| EL5-REV | Element 5 Approval Number (Chapter 13) | 368 | 13-28 | Required on reversals for matching information to the original purchase. |
| EL55 | Element 55 Message Format Version Identifier (Chapter 13) | 391 | 13-51 | Fixed length of six alphanumeric characters |
| EL58 | Element 58 Nonfuel Amount (Chapter 13) | 393 | 13-53 | A maximum length of 7 bytes is allowed for all other card types. |
| EL63 | Element 63 Number of Segments (Chapter 13) | 395 | 13-55 | Variable length of up to two digits |
| EL78 | Element 78 Prompt Code (Chapter 13) | 400 | 13-60 | this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters). |
| EL83-0 | Element 83 Response Code (Chapter 13) | 404 | 13-64 | 0 Approved—Purchase/Capture |
| EL83-1 | Element 83 Response Code (Chapter 13) | 404 | 13-64 | 1 Approved—Communications Test Declined—All other transactions |
| EL83-2 | Element 83 Response Code (Chapter 13) | 404 | 13-64 | 2 Approved—Authorization only |
| EL83-4 | Element 83 Response Code (Chapter 13) | 404 | 13-64 | 4 Approved—Purchase/Capture with AVS |
| EL83-5 | Element 83 Response Code (Chapter 13) | 404 | 13-64 | 5 Approved—Totals |
| EL83-6 | Element 83 Response Code (Chapter 13) | 404 | 13-64 | 6 Approved—Totals with electronic mail retrieval pending |
| EL83-B | Element 83 Response Code (Chapter 13) | 404 | 13-64 | B Approved—Totals with electronic mail retrieval pending and proprietary data pending |
| EL83-D | Element 83 Response Code (Chapter 13) | 404 | 13-64 | D Approved—Totals with proprietary data pending |
| EL83-N | Element 83 Response Code (Chapter 13) | 404 | 13-64 | N Approved—Totals with Proprietary Host Discount data pending |
| EL83-W | Element 83 Response Code (Chapter 13) | 405 | 13-65 | W Approved—Totals with Proprietary Custom Receipt Text pending |
| EL84 | Element 84 Segment Length (Chapter 13) | 406 | 13-66 | This figure is calculated using the lengths of all data elements in the segment plus all Field Separators/Product Data Field Delimiters related to those elements. |
| EL86-FMT | Element 86 Sequence Number (Chapter 13) | 409 | 13-69 | Valid Codes/Values: 000001–999999 |
| EL86-REV | Element 86 Sequence Number (Chapter 13) | 409 | 13-69 | In the case of a purchase reversal/void or time-out reversal transaction, the Sequence Number must be the same as in the original transaction request. |
| EL96 | Element 96 Software Version (Chapter 13) | 414 | 13-74 | Fixed length of eight alphanumeric characters |
| S10.1.1.2-FOLLOW | Section 10.1.1.2 Track Support | 81 | 10-2 | All follow-up transactions should use truncated Track 2 or truncated Track 2 facsimile. |
| S10.1.2.1-SEQ | Section 10.1.2.1 Partial Approval Transaction | 84 | 10-5 | The Sequence Number must be the Sequence Number contained in the original transaction request. |
| S10.1.8.2 | Section 10.1.8.2 Track Support Requirements | 94 | 10-15 | The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date (Storage format – YYMM). |
| S10.14.2.4-REV | Section 10.14.2.4 Supported Transaction Types (EMV) | 161 | 10-82 | EMV data is not required on Reversal transactions. |
| S11.1-DS1 | Section 11.1 Financial Transactions (Data Section No. 1) | 167 | 11-4 | All Financial Transaction Requests contain Element Nos. 55 and 63. |
| S11.4-TOTALS | Section 11.4.1.1 Totals Request | 178 | 11-15 | Note: Totals Request messages do not contain Data Section No. 2 [Standard Message Data Segment (Data Segment No. 100)]. |
| S11.8-EMV | Section 11.8.1 EMV Financial Transaction Request | 205 | 11-42 | The following table illustrates the layout of an EMV Financial Transaction Request: |
| S12.1-FS | Section 12.1 Standard Message Data Segment | 223 | 12-6 | When a field is not populated, still send the Field Separator. |
| S12.1-LEN | Section 12.1 Standard Message Data Segment | 223 | 12-6 | Identifies the data segment's length, including Segment Type's length and Field Separators. |
| S12.1-TYPE | Section 12.1 Standard Message Data Segment | 223 | 12-6 | Fixed value: 100 |
| S12.10-FS | Section 12.10 Variable Information Data Segment | 246 | 12-29 | A Field Separator follows the final Variable Information Section. |
| S12.10-LEN | Section 12.10 Variable Information Data Segment | 246 | 12-29 | Identifies the length of Variable Information (Element No. 113). |
| S12.10-TYPE | Section 12.10 Variable Information Data Segment | 246 | 12-29 | Fixed value: 111 |
| S12.20-ALWAYS | Section 12.20 EMV Request Data Segment | 270 | 12-53 | It always appears in Data Section No. 3 of an EMV Financial Transaction Request. |
| S12.20-FS | Section 12.20 EMV Request Data Segment | 270 | 12-53 | A Field Separator follows the final EMV Additional Information Section. |
| S12.20-LEN | Section 12.20 EMV Request Data Segment | 270 | 12-53 | Identifies the data segment's length, including Segment Type's length and Field Separators. |
| S12.20-TYPE | Section 12.20 EMV Request Data Segment | 270 | 12-53 | Fixed value: 130 |
| S12.38-FS | Section 12.38 Network Token Data Request Segment | 310 | 12-93 | There is a Field Separator between Field Nos. 1 and 2. |
| S12.38-NOFS | Section 12.38 Network Token Data Request Segment | 310 | 12-93 | Field Separators are not there between the elements in Network Token Data Layouts. |
| S12.6-CAT | Section 12.6 Totals Data Segment | 237 | 12-20 | Field Nos. 15–17 are sent up to a maximum of 18 times—once for each of the following card types—in the order shown and only when data occurs for a card type. |
| S12.6-FS | Section 12.6 Totals Data Segment | 235 | 12-18 | Field Nos. 1–14 are separated by Field Separators, with a Field Separator following Field No. 14. |
| S12.6-NOFS | Section 12.6 Totals Data Segment | 235 | 12-18 | Field Nos. 15–17 are not separated by Field Separators. |
| S12.6-PROMPT | Section 12.6 Totals Data Segment | 235 | 12-18 | Identifies the format type for the requested totals. Fixed value: 990 |
| S12.6-TYPE | Section 12.6 Totals Data Segment | 235 | 12-18 | Identifies the type of data segment being formatted. Fixed value: 105 |
| S12.7-FS | Section 12.7 Loyalty Card Data Segment | 238 | 12-21 | All fields are separated by Field Separators, with a Field Separator following Field No. 13. |
| S12.7-MAX | Section 12.7 Loyalty Card Data Segment | 238 | 12-21 | It has a maximum length of 142 alphanumeric characters |
| S2.3.1-DEVICE | Section 2.3.1 Time-out by Customer's Host/Controller/POS System | 40 | 2-5 | A TOR must be sent from the same device as the original financial transaction request that resulted in the TOR. |
| S2.3.1-MATCH | Section 2.3.1 Time-out by Customer's Host/Controller/POS System | 40 | 2-5 | The Sequence Number, Account Number, and dollar amount—assigned by the customer's host/controller/POS system—are the elements used to match a request with its respective response. |
| S9.2-GT | Section 9.2 Local Totals | 72 | 9-8 | The grand total includes all transactions except the non-financial transactions grouped in the following categories: • AO—Authorization only |
| S9.2-PUR | Section 9.2 Local Totals | 72 | 9-8 | A Purchase/Capture increases the count and dollar amount of the corresponding category as well as the grand total. |
| S9.2-RET | Section 9.2 Local Totals | 72 | 9-8 | A Merchandise Return increases the count and decreases the dollar amount for the corresponding category as well as the grand total. |
| S9.2-REV | Section 9.2 Local Totals | 72 | 9-8 | A Reversal decreases the count and dollar amount of the corresponding category as well as the grand total. |

Regenerate: `python knowledge_base/atl105_kb.py validate-run --run C:\Users\F5QGZOJ\Downloads\65_BR_dump_27_11\first_data_loyalty_solutions_loyalty --out "C:\Users\F5QGZOJ\OneDrive - Fiserv Corp\Desktop\TestAISol\core-auth-ai-validation-framework\regression-artifact-validator\65_BR_dump_27_11_output\first_data_loyalty_solutions_loyalty" --label 65BR-27-11 --compare-to mastercard_Credit_27_11_24:main:20261127-171107-62a3bc`.

