# ATL105 validation of 9 test cases of the run and their 18 test data files

**Run:** [bank_of_america_paypoint_debit](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/) (MasterCard Credit run of 27 Nov 2026), build `atl105-full-generated-ef2f2fd8b9`  
**Specification:** BUYPASS Platform ATL105 Message Format Specifications, release 2026-4 (October 09, 2026). The attached PDF (`BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-4 (1).pdf`) is byte-identical (SHA-256) to the 2026-4 PDF whose text the validator reads, so every page number below can be opened in that PDF.  
**PDF p.** = page number in the PDF viewer; **printed** = page number in the ATL105 page footer.

ATL105 result of each test case, every segment and field: [TC-029390](TC-029390.md), [TC-029695](TC-029695.md), [TC-029491](TC-029491.md), [TC-029530](TC-029530.md), [TC-029500](TC-029500.md), [TC-029388](TC-029388.md), [TC-029404](TC-029404.md), [TC-029391](TC-029391.md), [TC-029614](TC-029614.md). Detailed step-by-step guides for 5 test cases: [TC-029390](../Manual%20Validation/TC-029390-Manual-Validation.md), [TC-029695](../Manual%20Validation/TC-029695-Manual-Validation.md), [TC-029500](../Manual%20Validation/TC-029500-Manual-Validation.md), [TC-029388](../Manual%20Validation/TC-029388-Manual-Validation.md), [TC-029391](../Manual%20Validation/TC-029391-Manual-Validation.md).

## 1. Result at a glance

| Result | Test cases | Meaning |
|---|---:|---|
| **FAIL** | 9 | At least one test data or test case defect that must be fixed |
| **BLOCKED** | 0 | No defect, but a client value or a run-time value is still missing |
| **REVIEW** | 0 | No defect; a citation must be corrected or a point confirmed with BUYPASS |
| **PASS** | 0 | Nothing found |
| **DEVICE** | 0 | Device-only test: no message to BUYPASS; only its ATL105 citations could be checked |
| Total | 9 | 9 send a message to BUYPASS (18 test data files); 0 are device-only or have no test data |

Findings by kind (a test case can have several):

| Kind | Findings | Test cases | Effect on the result |
|---|---:|---:|---|
| Test data defect | 21 | 9 | FAIL |
| Test case defect | 1 | 1 | FAIL |
| Test case issue to correct | 2 | 2 | REVIEW |
| Citation issue | 1 | 1 | REVIEW |
| Awaiting client input / run-time value | 49 | 9 | BLOCKED |
| To confirm with BUYPASS / SME | 4 | 4 | REVIEW |
| Intended violation of a negative test (correct) | 3 | 3 | none |
| Information | 6 | 6 | none |

Data segments in the test data: 100 (14 files), 105 (4 files), 111 (14 files).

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

- `TOTALS_FLOW_MISMATCH` (TC-029491) - Section 9.2 counts each approved transaction into its card bucket: step 1 auth only $15.00: Authorization Only - AO bucket, not in the grand total; step 2 completion $15.00: count +1, amount +$15.00. Card Type Total Amount should be 00001500 ($15.00), the file has 00000000; Grand Total should be 00001500, the file has 00000000.

| Test case | Step | Rule | Where (test data file / field) | Value | Expected / fix |
|---|---|---|---|---|---|
| [TC-029491](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L91) (BR42_TS5_TC26) | 3 | `TOTALS_FLOW_MISMATCH` | [TD-TC-029491.step3.totals.json](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029491.step3.totals.json) | `count 00001, amount 00000000, grand total 00000000` | Count 00001, amount 00001500, grand total 00001500 |
| [TC-029530](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L123) (BR42_TS6_TC24) | 3 | `TOTALS_FLOW_MISMATCH` | [TD-TC-029530.step3.totals.json](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029530.step3.totals.json) | `count 00001, amount 00000000, grand total 00000000` | Count 00001, amount 00001500, grand total 00001500 |

Scenarios: BR42_TS5 (1), BR42_TS6 (1)

**How to check by hand:** Open the Totals Request file, read CardLabel / CardTypeTotalCount / CardTypeTotalAmount / GrandTotal and recompute them from the earlier steps of the same test case (Section 9.2).

**Fix:** Compute the totals from the approved steps of the flow; an Authorization Only goes to the AO bucket and is left out of the grand total; a bucket with net count 0 is not sent; count and amount must agree.

### 3.2 D-09 - A negative test breaks more than the one rule it is meant to break

**4 test cases, 7 findings, 6 test data files** - kind: Test data defect

Rules: `FIELD_78` (6), `TABLE_005` (1).

ATL105:

- Element 78 Prompt Code (Chapter 13), PDF p.400 (printed 13-60): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)."
- Appendix G. Valid Transaction Type Codes, PDF p.545 (printed Appendix G-1): "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion"
- Appendix E. Valid Card Type Codes, PDF p.521 (printed Appendix E-4): "020 Credit Credit"
- Appendix I. Variable Information Data Layouts - Point-of-Service Entry Mode Information (Table 005), PDF p.555 (printed Appendix I-6): "Point-of-Service Entry Mode Information"
- Appendix J. Valid Point-of-Service Entry Mode Codes, PDF p.638 (printed Appendix J-1): "02 Magnetic stripe read with partial track data"
- Appendix J. Valid Point-of-Service Entry Mode Codes, PDF p.639 (printed Appendix J-2): "1 PIN entry capability (including both EMV Contact and Contactless)"

What is wrong (one example per kind of problem):

- `FIELD_78` (TC-029390) - '0011' has Card Type '011', not 020 (Credit).
- `TABLE_005` (TC-029695) - '021' has entry mode '02', which does not fit the MAGSTRIPE scenario (expected 90).

| Test case | Step | Rule | Where (test data file / field) | Value | Expected / fix |
|---|---|---|---|---|---|
| [TC-029390](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L3) (BR42_TS1_TC3) | 1 | `FIELD_78` | [TD-TC-029390.step1.purchase.json](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029390.step1.purchase.json#L10) | `0011` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E. |
| [TC-029695](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L250) (BR42_TS13_TC1) | 1 | `TABLE_005` | TD-TC-029695.json -> Variable Information Data Segment -> VariableInformationSection[0] | `021` | 021 |
| [TC-029390](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L3) (BR42_TS1_TC3) | 2 | `FIELD_78` | [TD-TC-029390.step2.reversal.json](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029390.step2.reversal.json#L10) | `8011` | A value that meets: Transaction Type '8' = Purchase reversal; Card Type '011' = see Appendix E. |
| [TC-029695](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L250) (BR42_TS13_TC1) | 1 | `FIELD_78` | [TD-TC-029695.json](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029695.json#L10) | `E011` | A value that meets: Transaction Type 'E' = Balance Inquiry; Card Type '011' = see Appendix E. |
| [TC-029500](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L98) (BR42_TS5_TC33) | 1 | `FIELD_78` | [TD-TC-029500.json](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029500.json#L10) | `C011` | A value that meets: Transaction Type 'C' = Mail/Phone Reversal; Card Type '011' = see Appendix E. |
| [TC-029391](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L4) (BR42_TS1_TC4) | 1 | `FIELD_78` | [TD-TC-029391.step1.purchase.json](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029391.step1.purchase.json#L10) | `0011` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E. |
| [TC-029391](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L4) (BR42_TS1_TC4) | 2 | `FIELD_78` | [TD-TC-029391.step2.reversal.json](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029391.step2.reversal.json#L10) | `8011` | A value that meets: Transaction Type '8' = Purchase reversal; Card Type '011' = see Appendix E. |

Scenarios: BR42_TS1 (4), BR42_TS13 (2), BR42_TS5 (1)

**How to check by hand:** Compare the failing field with the field the test case deliberately changes (flags DELIBERATE_CONSTRAINT_VIOLATION / method deliberate_violation_*).

**Fix:** Keep every other field valid so the decline can only come from the rule under test.

### 3.3 D-11 - Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)

**5 test cases, 12 findings, 12 test data files** - kind: Test data defect

Rules: `FIELD_78` (8), `FIELD_105_13` (4).

ATL105:

- Element 78 Prompt Code (Chapter 13), PDF p.400 (printed 13-60): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)."
- Appendix G. Valid Transaction Type Codes, PDF p.545 (printed Appendix G-1): "3 POS Authorization Only Point-of-sale authorization only (no draft capture)"
- Appendix E. Valid Card Type Codes, PDF p.521 (printed Appendix E-4): "020 Credit Credit"
- Element 13 Card Label (Chapter 13), PDF p.372 (printed 13-32): "Fixed length of four alphanumeric characters; left-aligned and space-filled"
- Section 12.6 Totals Data Segment, PDF p.237 (printed 12-20): "Field Nos. 15–17 are sent up to a maximum of 18 times—once for each of the following card types—in the order shown and only when data occurs for a card type."

What is wrong (one example per kind of problem):

- `FIELD_78` (TC-029491) - '3011' has Card Type '011', not 020 (Credit).
- `FIELD_105_13` (TC-029491) - 'DB  ' is not the CC bucket of a MasterCard Credit card.

| Test case | Step | Rule | Where (test data file / field) | Value | Expected / fix |
|---|---|---|---|---|---|
| [TC-029491](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L91) (BR42_TS5_TC26) | 1 | `FIELD_78` | [TD-TC-029491.step1.auth-only.json](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029491.step1.auth-only.json#L10) | `3011` | A value that meets: Transaction Type '3' = POS Authorization Only; Card Type '011' = see Appendix E. |
| [TC-029491](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L91) (BR42_TS5_TC26) | 3 | `FIELD_105_13` | [TD-TC-029491.step3.totals.json](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029491.step3.totals.json#L20) | `DB  ` | A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket. |
| [TC-029491](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L91) (BR42_TS5_TC26) | 2 | `FIELD_78` | [TD-TC-029491.step2.completion.json](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029491.step2.completion.json#L10) | `0011` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E. |
| [TC-029530](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L123) (BR42_TS6_TC24) | 1 | `FIELD_78` | [TD-TC-029530.step1.auth-only.json](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029530.step1.auth-only.json#L10) | `3011` | A value that meets: Transaction Type '3' = POS Authorization Only; Card Type '011' = see Appendix E. |
| [TC-029530](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L123) (BR42_TS6_TC24) | 2 | `FIELD_78` | [TD-TC-029530.step2.completion.json](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029530.step2.completion.json#L10) | `0011` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E. |
| [TC-029530](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L123) (BR42_TS6_TC24) | 3 | `FIELD_105_13` | [TD-TC-029530.step3.totals.json](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029530.step3.totals.json#L20) | `DB  ` | A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket. |
| [TC-029388](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L1) (BR42_TS1_TC1) | 1 | `FIELD_78` | [TD-TC-029388.step1.purchase.json](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029388.step1.purchase.json#L10) | `0011` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E. |
| [TC-029388](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L1) (BR42_TS1_TC1) | 2 | `FIELD_78` | [TD-TC-029388.step2.reversal.json](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029388.step2.reversal.json#L10) | `8011` | A value that meets: Transaction Type '8' = Purchase reversal; Card Type '011' = see Appendix E. |
| [TC-029404](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L17) (BR42_TS1_TC17) | 1 | `FIELD_78` | [TD-TC-029404.step1.purchase.json](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029404.step1.purchase.json#L10) | `0011` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E. |
| [TC-029404](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L17) (BR42_TS1_TC17) | 2 | `FIELD_105_13` | [TD-TC-029404.step2.totals.json](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029404.step2.totals.json#L20) | `DB  ` | A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket. |
| [TC-029614](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L191) (BR42_TS9_TC8) | 1 | `FIELD_78` | [TD-TC-029614.step1.return.json](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029614.step1.return.json#L10) | `7011` | A value that meets: Transaction Type '7' = Merchandise return; Card Type '011' = see Appendix E. |
| [TC-029614](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L191) (BR42_TS9_TC8) | 2 | `FIELD_105_13` | [TD-TC-029614.step2.totals.json](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029614.step2.totals.json#L20) | `DB  ` | A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket. |

Scenarios: BR42_TS1 (4), BR42_TS5 (3), BR42_TS6 (3), BR42_TS9 (2)

**How to check by hand:** Open the field named in the finding and apply the ATL105 rule quoted with it.

**Fix:** Correct the value as stated in the finding.

## 4. Defects and issues in the test cases (design, status, expected results)

### 4.1 C-02 - Negative test premise contradicts ATL105 (the rule it claims to break does not exist)

**1 test case, 1 finding** - kind: Test case defect

Rules: `X_NEG_PREMISE` (1).

ATL105:

- Section 10.1.2 Supported Transaction Types, PDF p.83 (printed 10-4): "The following point-of-sale transactions are supported for credit card processing: Purchase/Capture Purchase Reversal Authorization Only Merchandise Return Time-out Reversal Mail/Phone Purchase Mail/Phone Authorization Only Mail/Phone Reversal"
- Section 10.14.3 EMV PIN (Personal Identification Number) Processing, PDF p.162 (printed 10-83): "Online PIN: This is applicable for credit or debit transactions, in which the PIN is electronically sent to and validated by the card issuer."
- Section 12.1 Standard Message Data Segment, PDF p.223 (printed 12-6): "3 44 Information Byte 1 R"
- Section 12.3 Product Code Data Segment, PDF p.230 (printed 12-13): "3 87 Service Level 1 R Identifies the type of sale."
- Section 12.7 Loyalty Card Data Segment, PDF p.239 (printed 12-22): "12 148 Payment Tender Type 2 R Used to determine whether the transaction is a multiple-card transaction involving a loyalty card."

What is wrong (one example per kind of problem):

- `X_NEG_PREMISE` (TC-029500) - ATL105 Section 10.1.2 lists Mail/Phone Reversal among the point-of-sale transactions supported for credit card processing.

| Test case | Step | Rule | Where (test data file / field) | Value | Expected / fix |
|---|---|---|---|---|---|
| [TC-029500](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L98) (BR42_TS5_TC33) | - | `X_NEG_PREMISE` | test case test_objective | `Single rule broken: Mail/Phone Reversal … -> declined` | Remove or rewrite the test around a rule ATL105 states. |

Scenarios: BR42_TS5 (1)

**How to check by hand:** Read the test objective, then the cited ATL105 rule: the transaction/field is supported or required.

**Fix:** Remove the test or rewrite it around a rule ATL105 states.

### 4.2 C-04 - Expected Response Code not stated for a step, or several codes accepted

**2 test cases, 2 findings** - kind: Test case issue to correct

Rules: `EXPECTED_RESPONSE_OPEN` (2).

ATL105:

- Element 83 Response Code (Chapter 13), PDF p.404 (printed 13-64): "0 Approved—Purchase/Capture"
- Element 83 Response Code (Chapter 13), PDF p.404 (printed 13-64): "2 Approved—Authorization only"

What is wrong (one example per kind of problem):

- `EXPECTED_RESPONSE_OPEN` (TC-029388) - The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns.
- `EXPECTED_RESPONSE_OPEN` (TC-029614) - The expected response is left open ('?'), so a run cannot pass or fail on the Response Code. Element 83 has a separate approval code for each kind of transaction.

| Test case | Step | Rule | Where (test data file / field) | Value | Expected / fix |
|---|---|---|---|---|---|
| [TC-029388](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L1) (BR42_TS1_TC1) | - | `EXPECTED_RESPONSE_OPEN` | test case expected_response.response_code (step 2) | `any of 0, 2` | State the one expected Response Code for this transaction type (from BUYPASS or a reference run). |
| [TC-029614](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L191) (BR42_TS9_TC8) | - | `EXPECTED_RESPONSE_OPEN` | test case step 1 expected_response | `? (FLAG)` | State the expected Response Code for this transaction type (from BUYPASS or a reference run). |

Scenarios: BR42_TS1 (1), BR42_TS9 (1)

**How to check by hand:** Open tx_legs[i].expect / steps[i].expected_response: no response_code value; or expected_response.response_code.acceptable_values lists several approval codes (e.g. 0 and 2) for a non-totals step. Approved-Totals codes 5/6/B/D/N/W for a Totals Request are accepted (Element 83, p.404-405).

**Fix:** State the expected Response Code (from BUYPASS or a reference run).

## 5. Citation issues (the ATL105 text quoted in the test cases)

### 5.1 Q-03 - Quote is not word-for-word

**1 test case, 1 finding** - kind: Citation issue

Rules: `QUOTE_PARAPHRASED` (1).

What is wrong (one example per kind of problem):

- `QUOTE_PARAPHRASED` (TC-029695) - The test case quotes "Product Code: N max 3" for p.400. Not word-for-word: all its words are on the cited page, but not in this form.

| Test case | Step | Rule | Where (test data file / field) | Value | Expected / fix |
|---|---|---|---|---|---|
| [TC-029695](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L250) (BR42_TS13_TC1) | - | `QUOTE_PARAPHRASED` | test case spec_basis | `Product Code: N max 3` | Quote the text exactly as it appears on the page. |

Scenarios: BR42_TS13 (1)

**How to check by hand:** Compare the quote with the page text.

**Fix:** Quote word for word.

## 6. Values awaiting client input or run-time values (BLOCKED, not defects)

### 6.1 I-01 - Terminal Identifier is a generated placeholder

**9 test cases, 9 findings** - kind: Awaiting client input / run-time value

Rules: `TERMINAL_PLACEHOLDER` (9).

ATL105:

- Element 102 Terminal Identifier (Chapter 13), PDF p.417 (printed 13-77): "The Terminal Identifier must be assigned by and set up at BUYPASS."
- Element 102 Terminal Identifier (Chapter 13), PDF p.417 (printed 13-77): "State Code (Pos. Nos. 3–4) Any valid 2-character State Code (ANSI® Code)."
- Appendix D. Valid State Codes, PDF p.515 (printed Appendix D-2): "Oregon OR 41"

What is wrong (one example per kind of problem):

- `TERMINAL_PLACEHOLDER` (TC-029390) - The test case flags the merchant as a placeholder (MERCHANT_PLACEHOLDER), so 'JX41894821001' was generated, not assigned by BUYPASS. Its State Code (positions 3-4) '41' = Oregon (OR), United States.

| Test case | Step | Rule | Where (test data file / field) | Value | Expected / fix |
|---|---|---|---|---|---|
| [TC-029390](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L3) (BR42_TS1_TC3) | - | `TERMINAL_PLACEHOLDER` | Standard Message Data Segment -> TerminalIdentifier (every step) | `JX41894821001` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. |
| [TC-029695](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L250) (BR42_TS13_TC1) | - | `TERMINAL_PLACEHOLDER` | Standard Message Data Segment -> TerminalIdentifier (every step) | `JX41894821001` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. |
| [TC-029491](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L91) (BR42_TS5_TC26) | - | `TERMINAL_PLACEHOLDER` | Standard Message Data Segment -> TerminalIdentifier (every step) | `JX41894821001` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. |
| [TC-029530](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L123) (BR42_TS6_TC24) | - | `TERMINAL_PLACEHOLDER` | Standard Message Data Segment -> TerminalIdentifier (every step) | `JX41894821001` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. |
| [TC-029500](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L98) (BR42_TS5_TC33) | - | `TERMINAL_PLACEHOLDER` | Standard Message Data Segment -> TerminalIdentifier (every step) | `JX41894821001` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. |
| [TC-029388](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L1) (BR42_TS1_TC1) | - | `TERMINAL_PLACEHOLDER` | Standard Message Data Segment -> TerminalIdentifier (every step) | `JX41894821001` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. |
| [TC-029404](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L17) (BR42_TS1_TC17) | - | `TERMINAL_PLACEHOLDER` | Standard Message Data Segment -> TerminalIdentifier (every step) | `JX41894821001` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. |
| [TC-029391](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L4) (BR42_TS1_TC4) | - | `TERMINAL_PLACEHOLDER` | Standard Message Data Segment -> TerminalIdentifier (every step) | `JX41894821001` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. |
| [TC-029614](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L191) (BR42_TS9_TC8) | - | `TERMINAL_PLACEHOLDER` | Standard Message Data Segment -> TerminalIdentifier (every step) | `JX41894821001` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. |

Scenarios: BR42_TS1 (4), BR42_TS5 (2), BR42_TS13 (1), BR42_TS6 (1), BR42_TS9 (1)

**How to check by hand:** merchant_provenance = placeholder; flags MERCHANT_PLACEHOLDER.

**Fix:** Client / BUYPASS to supply the real Terminal Identifier.

### 6.2 I-05 - Totals Request device versions are generated placeholders

**4 test cases, 4 findings, 4 test data files** - kind: Awaiting client input / run-time value

Rules: `TOTALS_VERSION_PLACEHOLDER` (4).

ATL105:

- Element 43 Hardware Version (Chapter 13), PDF p.386 (printed 13-46): "Fixed length of four or eight alphanumeric characters"
- Element 96 Software Version (Chapter 13), PDF p.414 (printed 13-74): "Fixed length of eight alphanumeric characters"
- Element 39 Firmware Version (Chapter 13), PDF p.384 (printed 13-44): "Fixed length of eight alphanumeric characters"

What is wrong (one example per kind of problem):

- `TOTALS_VERSION_PLACEHOLDER` (TC-029491) - ATL105 requires the device's hardware, software and firmware versions on a Totals Request. The test case generated random values, so they do not identify a certified device.

| Test case | Step | Rule | Where (test data file / field) | Value | Expected / fix |
|---|---|---|---|---|---|
| [TC-029491](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L91) (BR42_TS5_TC26) | 3 | `TOTALS_VERSION_PLACEHOLDER` | [TD-TC-029491.step3.totals.json](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029491.step3.totals.json) | `B0BP36FZ, V5C1IHFR, F8M3IEGV` | Use the versions of the certified device that runs the test. |
| [TC-029530](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L123) (BR42_TS6_TC24) | 3 | `TOTALS_VERSION_PLACEHOLDER` | [TD-TC-029530.step3.totals.json](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029530.step3.totals.json) | `TKV44LOL, HZMC2ONT, YCJD6DML` | Use the versions of the certified device that runs the test. |
| [TC-029404](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L17) (BR42_TS1_TC17) | 2 | `TOTALS_VERSION_PLACEHOLDER` | [TD-TC-029404.step2.totals.json](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029404.step2.totals.json) | `7BOZFT1D, 3RHA9RVA, ZGWJZDZW` | Use the versions of the certified device that runs the test. |
| [TC-029614](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L191) (BR42_TS9_TC8) | 2 | `TOTALS_VERSION_PLACEHOLDER` | [TD-TC-029614.step2.totals.json](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029614.step2.totals.json) | `5XLYH48X, 714AA60G, 295BXPEN` | Use the versions of the certified device that runs the test. |

Scenarios: BR42_TS5 (1), BR42_TS6 (1), BR42_TS1 (1), BR42_TS9 (1)

**How to check by hand:** Hardware/Software/Firmware Version hold random strings.

**Fix:** Client to supply the versions of the certified device.

### 6.3 I-12 - Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value)

**9 test cases, 36 findings, 14 test data files** - kind: Awaiting client input / run-time value

Rules: `KB_DECLARED_STAND_IN` (36).

What is wrong (one example per kind of problem):

- `KB_DECLARED_STAND_IN` (TC-029390) - Declared stand-in: test_data_meta/TD-TC-029390.step1.purchase.meta.json lists AccountNumber = '5567077457111807' as awaiting_client_value. The validator reported D-09 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5567077457111807'.
- `KB_DECLARED_STAND_IN` (TC-029390) - Declared stand-in: test_data_meta/TD-TC-029390.step1.purchase.meta.json lists CardDiscretionaryBlockData = '30071013300173268510' as awaiting_client_value (replaced by data read from the card (p.371) of the client's test card, together with its Account Number). The validator reported D-09 X_TD_DIFFERS_FROM_TC: Card Discretionary Block Data is sent although the test case omits it - The test case leaves Card Discretionary Block Data out (method awaiting_client_value), but the file sends '30071013300173268510'.
- `KB_DECLARED_STAND_IN` (TC-029390) - Declared stand-in: test_data_meta/TD-TC-029390.step1.purchase.meta.json lists EncryptedPINBlockData = 'D216DE92C8DB7E6425FB8C668B532AF51AC2' as awaiting_client_value (replaced by DUKPT PIN block from the client's debit test card and key; not included in follow-on transactions (p.105)). The validator reported D-09 X_TD_DIFFERS_FROM_TC: Encrypted PIN Block Data is sent although the test case omits it - The test case leaves Encrypted PIN Block Data out (method awaiting_client_value), but the file sends 'D216DE92C8DB7E6425FB8C668B532AF51AC2'.
- `KB_DECLARED_STAND_IN` (TC-029390) - Declared stand-in: test_data_meta/TD-TC-029390.step2.reversal.meta.json lists AccountNumber = '5567077457111807' as awaiting_client_value. The validator reported D-09 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5567077457111807'.
- `KB_DECLARED_STAND_IN` (TC-029390) - Declared stand-in: test_data_meta/TD-TC-029390.step2.reversal.meta.json lists CardDiscretionaryBlockData = '3007' as awaiting_client_value (replaced by expiration date YYMM (follow-on, p.105) of the client's test card, together with its Account Number). The validator reported D-09 X_TD_DIFFERS_FROM_TC: Card Discretionary Block Data is sent although the test case omits it - The test case leaves Card Discretionary Block Data out (method awaiting_client_value), but the file sends '3007'.
- `KB_DECLARED_STAND_IN` (TC-029695) - Declared stand-in: test_data_meta/TD-TC-029695.meta.json lists AccountNumber = '5561919731151727' as awaiting_client_value. The validator reported D-09 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5561919731151727'.
- `KB_DECLARED_STAND_IN` (TC-029695) - Declared stand-in: test_data_meta/TD-TC-029695.meta.json lists CardDiscretionaryBlockData = '32121018363582023610' as awaiting_client_value (replaced by data read from the card (p.371) of the client's test card, together with its Account Number). The validator reported D-09 X_TD_DIFFERS_FROM_TC: Card Discretionary Block Data is sent although the test case omits it - The test case leaves Card Discretionary Block Data out (method awaiting_client_value), but the file sends '32121018363582023610'.
- `KB_DECLARED_STAND_IN` (TC-029695) - Declared stand-in: test_data_meta/TD-TC-029695.meta.json lists EncryptedPINBlockData = '5A7A407EE93BFE46C15C9295D6302188061D' as awaiting_client_value (replaced by DUKPT PIN block from the client's debit test card and key; not included in follow-on transactions (p.105)). The validator reported D-09 X_TD_DIFFERS_FROM_TC: Encrypted PIN Block Data is sent although the test case omits it - The test case leaves Encrypted PIN Block Data out (method awaiting_client_value), but the file sends '5A7A407EE93BFE46C15C9295D6302188061D'.
- `KB_DECLARED_STAND_IN` (TC-029491) - Declared stand-in: test_data_meta/TD-TC-029491.step1.auth-only.meta.json lists AccountNumber = '5567528183785256' as awaiting_client_value. The validator reported D-06 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5567528183785256'.
- `KB_DECLARED_STAND_IN` (TC-029491) - Declared stand-in: test_data_meta/TD-TC-029491.step1.auth-only.meta.json lists CardDiscretionaryBlockData = '31021018593928618810' as awaiting_client_value (replaced by data read from the card (p.371) of the client's test card, together with its Account Number). The validator reported D-06 X_TD_DIFFERS_FROM_TC: Card Discretionary Block Data is sent although the test case omits it - The test case leaves Card Discretionary Block Data out (method awaiting_client_value), but the file sends '31021018593928618810'.
- `KB_DECLARED_STAND_IN` (TC-029491) - Declared stand-in: test_data_meta/TD-TC-029491.step1.auth-only.meta.json lists EncryptedPINBlockData = 'CED76114C50D6B615E534A9364C4221E42AD' as awaiting_client_value (replaced by DUKPT PIN block from the client's debit test card and key; not included in follow-on transactions (p.105)). The validator reported D-06 X_TD_DIFFERS_FROM_TC: Encrypted PIN Block Data is sent although the test case omits it - The test case leaves Encrypted PIN Block Data out (method awaiting_client_value), but the file sends 'CED76114C50D6B615E534A9364C4221E42AD'.
- `KB_DECLARED_STAND_IN` (TC-029491) - Declared stand-in: test_data_meta/TD-TC-029491.step2.completion.meta.json lists AccountNumber = '5567528183785256' as awaiting_client_value. The validator reported D-06 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5567528183785256'.

| Test case | Step | Rule | Where (test data file / field) | Value | Expected / fix |
|---|---|---|---|---|---|
| [TC-029390](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L3) (BR42_TS1_TC3) | 1 | `KB_DECLARED_STAND_IN` | [TD-TC-029390.step1.purchase.json](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029390.step1.purchase.json#L14) | `5567077457111807` | Client to supply the value; recalculate the segment length when it is filled in. |
| [TC-029390](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L3) (BR42_TS1_TC3) | 1 | `KB_DECLARED_STAND_IN` | [TD-TC-029390.step1.purchase.json](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029390.step1.purchase.json#L15) | `30071013300173268510` | Client to supply the value; recalculate the segment length when it is filled in. |
| [TC-029390](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L3) (BR42_TS1_TC3) | 1 | `KB_DECLARED_STAND_IN` | [TD-TC-029390.step1.purchase.json](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029390.step1.purchase.json#L16) | `D216DE92C8DB7E6425FB8C668B532AF51AC2` | Client to supply the value; recalculate the segment length when it is filled in. |
| [TC-029390](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L3) (BR42_TS1_TC3) | 2 | `KB_DECLARED_STAND_IN` | [TD-TC-029390.step2.reversal.json](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029390.step2.reversal.json#L14) | `5567077457111807` | Client to supply the value; recalculate the segment length when it is filled in. |
| [TC-029390](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L3) (BR42_TS1_TC3) | 2 | `KB_DECLARED_STAND_IN` | [TD-TC-029390.step2.reversal.json](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029390.step2.reversal.json#L15) | `3007` | Client to supply the value; recalculate the segment length when it is filled in. |
| [TC-029695](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L250) (BR42_TS13_TC1) | 1 | `KB_DECLARED_STAND_IN` | [TD-TC-029695.json](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029695.json#L14) | `5561919731151727` | Client to supply the value; recalculate the segment length when it is filled in. |
| [TC-029695](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L250) (BR42_TS13_TC1) | 1 | `KB_DECLARED_STAND_IN` | [TD-TC-029695.json](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029695.json#L15) | `32121018363582023610` | Client to supply the value; recalculate the segment length when it is filled in. |
| [TC-029695](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L250) (BR42_TS13_TC1) | 1 | `KB_DECLARED_STAND_IN` | [TD-TC-029695.json](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029695.json#L16) | `5A7A407EE93BFE46C15C9295D6302188061D` | Client to supply the value; recalculate the segment length when it is filled in. |
| [TC-029491](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L91) (BR42_TS5_TC26) | 1 | `KB_DECLARED_STAND_IN` | [TD-TC-029491.step1.auth-only.json](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029491.step1.auth-only.json#L14) | `5567528183785256` | Client to supply the value; recalculate the segment length when it is filled in. |
| [TC-029491](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L91) (BR42_TS5_TC26) | 1 | `KB_DECLARED_STAND_IN` | [TD-TC-029491.step1.auth-only.json](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029491.step1.auth-only.json#L15) | `31021018593928618810` | Client to supply the value; recalculate the segment length when it is filled in. |
| [TC-029491](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L91) (BR42_TS5_TC26) | 1 | `KB_DECLARED_STAND_IN` | [TD-TC-029491.step1.auth-only.json](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029491.step1.auth-only.json#L16) | `CED76114C50D6B615E534A9364C4221E42AD` | Client to supply the value; recalculate the segment length when it is filled in. |
| [TC-029491](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L91) (BR42_TS5_TC26) | 2 | `KB_DECLARED_STAND_IN` | [TD-TC-029491.step2.completion.json](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029491.step2.completion.json#L14) | `5567528183785256` | Client to supply the value; recalculate the segment length when it is filled in. |
| … | | 24 more in the sheet (Findings, filter on I-12) | | | |

Scenarios: BR42_TS1 (18), BR42_TS5 (7), BR42_TS6 (5), BR42_TS13 (3), BR42_TS9 (3)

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

- `X_NEG_RANDOM_TERMINAL` (TC-029391) - Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule.

| Test case | Step | Rule | Where (test data file / field) | Value | Expected / fix |
|---|---|---|---|---|---|
| [TC-029391](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L4) (BR42_TS1_TC4) | 2 | `X_NEG_RANDOM_TERMINAL` | [TD-TC-029391.step2.reversal.json](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029391.step2.reversal.json#L9) | `JX41894821002` | Use a second real terminal of the same merchant. |

Scenarios: BR42_TS1 (1)

**How to check by hand:** Read the follow-on step's Terminal Identifier: method deliberate_violation_missing_carry, a generated value.

**Fix:** Use a second real terminal of the same merchant so the decline proves the same-device rule.

### 7.2 S-02 - Totals: Authorization Only (AO) bucket after the flow

**2 test cases, 2 findings, 2 test data files** - kind: To confirm with BUYPASS / SME

Rules: `TOTALS_AO_BUCKET` (2).

ATL105:

- Section 9.2 Local Totals, PDF p.72 (printed 9-8): "The grand total includes all transactions except the non-financial transactions grouped in the following categories: • AO—Authorization only"
- Section 12.6 Totals Data Segment, PDF p.237 (printed 12-20): "Field Nos. 15–17 are sent up to a maximum of 18 times—once for each of the following card types—in the order shown and only when data occurs for a card type."

What is wrong (one example per kind of problem):

- `TOTALS_AO_BUCKET` (TC-029491) - Section 12.6 lists Preauthorization (AO) as bucket 4, and the grand total leaves the AO bucket out. This flow has an approved Authorization Only, but only the DB bucket is sent. ATL105 says cancellations subtract from the AO bucket; it does not say whether a completed authorization stays in it.

| Test case | Step | Rule | Where (test data file / field) | Value | Expected / fix |
|---|---|---|---|---|---|
| [TC-029491](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L91) (BR42_TS5_TC26) | 3 | `TOTALS_AO_BUCKET` | [TD-TC-029491.step3.totals.json](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029491.step3.totals.json) | `DB  ` | Confirm with BUYPASS whether the AO bucket is sent after the authorization is completed. |
| [TC-029530](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L123) (BR42_TS6_TC24) | 3 | `TOTALS_AO_BUCKET` | [TD-TC-029530.step3.totals.json](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029530.step3.totals.json) | `DB  ` | Confirm with BUYPASS whether the AO bucket is sent after the authorization is completed. |

Scenarios: BR42_TS5 (1), BR42_TS6 (1)

**How to check by hand:** See finding text.

**Fix:** Confirm with BUYPASS.

### 7.3 S-06 - Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts

**1 test case, 1 finding, 1 test data file** - kind: To confirm with BUYPASS / SME

Rules: `TOTALS_NEGATIVE_NET` (1).

ATL105:

- Section 9.2 Local Totals, PDF p.72 (printed 9-8): "A Merchandise Return increases the count and decreases the dollar amount for the corresponding category as well as the grand total."
- Element 15 Card Type Total Amount (Chapter 13), PDF p.374 (printed 13-34): "Fixed length of eight digits with two assumed decimal places"

What is wrong (one example per kind of problem):

- `TOTALS_NEGATIVE_NET` (TC-029614) - Section 9.2: a Merchandise Return increases the count and decreases the dollar amount, so the card bucket nets to count 00001 and amount -$15.00. Card Type Total Amount (Element 15) is a fixed-length unsigned 8-digit amount and ATL105 does not say how a negative net amount is sent; the file sends 00000000.

| Test case | Step | Rule | Where (test data file / field) | Value | Expected / fix |
|---|---|---|---|---|---|
| [TC-029614](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L191) (BR42_TS9_TC8) | 2 | `TOTALS_NEGATIVE_NET` | [TD-TC-029614.step2.totals.json](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029614.step2.totals.json) | `count 00001, amount 00000000, grand total 00000000` | Confirm with BUYPASS how a negative net amount is reported in the Totals Request. |

Scenarios: BR42_TS9 (1)

**How to check by hand:** Open the Totals Request file: count 00001 is right (a return increases the count), the amount nets to minus the return amount, and the file sends 00000000.

**Fix:** Confirm with BUYPASS how a negative net amount is reported in the Totals Request.

## 8. Negative tests - intended violations (correct)

3 negative test cases break their rule as designed (3 findings). They are not defects; check that each test breaks only that rule.

| Rule | Findings | Example |
|---|---:|---|
| `LINK_SEQUENCENUMBER` | 1 | TC-029390 step 2: Step 2: same sequence number as the original - check failed - Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined |
| `FIELD_EMPTY` | 1 | TC-029500 step 1: Approval Number is empty - There is no original transaction, so there is no Approval Number to copy. |
| `LINK_TERMINALIDENTIFIER` | 1 | TC-029391 step 2: Step 2: same terminal as the original - check failed - Single rule broken: Purchase/Capture -> Purchase Reversal with Terminal Identifier not matching the original -> declined |

## 9. AI validator rules that did not apply to this run (value checked - correct)

| Rule | Findings | Test cases | Why the value is correct |
|---|---:|---:|---|

Replaced by the extended checks for this run: `SAME_REQUEST_AS_OTHER_TC` (compared only Segment 100 and Tables 005/031, so test cases with extra segments looked identical) and `EXTRA_SEGMENTS` (the trained validator did not read segments 101-153; section 2 point 2 now checks them).

Run-wide checks (all 253 test cases of the run were validated so that these checks see every test case): 8 single-step test cases send the same request as an earlier test case (all segments compared); 252 new transactions checked for a unique Sequence Number per terminal, 0 duplicate(s).

## 10. Result per scenario

| Scenario | Name | Context | Test cases | FAIL | BLOCKED | REVIEW | PASS | DEVICE | Main defects |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| BR42_TS1 | Purchase/Capture – Magnetic Stripe | GENERAL | 4 | 4 | 0 | 0 | 0 | 0 | D-09 (4), D-11 (4) |
| BR42_TS5 | Authorization Only – Magnetic Stripe | GENERAL | 2 | 2 | 0 | 0 | 0 | 0 | D-11 (3), D-01 (1), D-09 (1) |
| BR42_TS6 | Authorization Only – Contactless Magnetic Stripe | GENERAL | 1 | 1 | 0 | 0 | 0 | 0 | D-11 (3), D-01 (1) |
| BR42_TS9 | Merchandise Return – Magnetic Stripe | GENERAL | 1 | 1 | 0 | 0 | 0 | 0 | D-11 (2) |
| BR42_TS13 | Balance Inquiry – Magnetic Stripe | GENERAL | 1 | 1 | 0 | 0 | 0 | 0 | D-09 (2) |

## 11. ATL105 references used

| Reference | Section | PDF p. | Printed | Text (verified on the page) |
|---|---|---:|---|---|
| APPD-41 | Appendix D. Valid State Codes | 515 | Appendix D-2 | Oregon OR 41 |
| APPE-020 | Appendix E. Valid Card Type Codes | 521 | Appendix E-4 | 020 Credit Credit |
| APPG-0 | Appendix G. Valid Transaction Type Codes | 545 | Appendix G-1 | 0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion |
| APPG-3 | Appendix G. Valid Transaction Type Codes | 545 | Appendix G-1 | 3 POS Authorization Only Point-of-sale authorization only (no draft capture) |
| APPG-7 | Appendix G. Valid Transaction Type Codes | 546 | Appendix G-2 | 7 Merchandise return Merchandise return/refund |
| APPG-8 | Appendix G. Valid Transaction Type Codes | 546 | Appendix G-2 | 8 Purchase reversal Purchase reversal/void |
| APPG-C | Appendix G. Valid Transaction Type Codes | 546 | Appendix G-2 | C Mail/Phone Reversal Mail/Telephone reversal/void |
| APPG-E | Appendix G. Valid Transaction Type Codes | 546 | Appendix G-2 | E Balance Inquiry Balance Inquiry—Credit, EBT cash benefits and stored value card |
| APPI-005 | Appendix I. Variable Information Data Layouts - Point-of-Service Entry Mode Information (Table 005) | 555 | Appendix I-6 | Point-of-Service Entry Mode Information |
| APPI-031 | Appendix I. Variable Information Data Layouts - Point-of-Service Terminal Capability Codes (Table 031) | 569 | Appendix I-20 | Terminal Capability values must be populated for all transactions |
| APPI-031-12 | Appendix I. Variable Information Data Layouts - Point-of-Service Terminal Capability Codes (Table 031) | 569 | Appendix I-20 | 12 = Hybrid Integrated Circuit Card Reader (Contact Chip & Contactless Chip) Capabilities |
| APPJ-02 | Appendix J. Valid Point-of-Service Entry Mode Codes | 638 | Appendix J-1 | 02 Magnetic stripe read with partial track data |
| APPJ-90 | Appendix J. Valid Point-of-Service Entry Mode Codes | 638 | Appendix J-1 | 90 Magnetic stripe read with full track data |
| APPJ-91 | Appendix J. Valid Point-of-Service Entry Mode Codes | 638 | Appendix J-1 | 91 Full contactless magnetic stripe read with track data |
| APPJ-PERSIST | Appendix J. Valid Point-of-Service Entry Mode Codes | 638 | Appendix J-1 | These transactions will use the same PAN Entry Mode code as their corresponding original Purchase or Authorization transaction |
| APPJ-PIN1 | Appendix J. Valid Point-of-Service Entry Mode Codes | 639 | Appendix J-2 | 1 PIN entry capability (including both EMV Contact and Contactless) |
| EL102 | Element 102 Terminal Identifier (Chapter 13) | 417 | 13-77 | The Terminal Identifier must be assigned by and set up at BUYPASS. |
| EL102-STATE | Element 102 Terminal Identifier (Chapter 13) | 417 | 13-77 | State Code (Pos. Nos. 3–4) Any valid 2-character State Code (ANSI® Code). |
| EL105 | Element 105 Totals Date (Chapter 13) | 419 | 13-79 | Fixed length of six digits |
| EL111 | Element 111 Variable Information Indicator (Chapter 13) | 422 | 13-82 | Fixed length of 3 alphanumeric characters |
| EL12-MAX | Element 12 Card Discretionary Block Data (Chapter 13) | 371 | 13-31 | Account Number and Card Discretionary Block Data combined do not exceed 76 characters for Track 1 or 37 characters for Track 2. |
| EL12-TRACK2 | Element 12 Card Discretionary Block Data (Chapter 13) | 371 | 13-31 | Account Number is considered the data before the = character, and Card Discretionary Block Data is considered the data after the = character. |
| EL121 | Element 121 Partial Approval Indicator (Chapter 13) | 440 | 13-100 | This value indicates that the Merchant supports credit/debit/fleet Partial Approval transactions. |
| EL13 | Element 13 Card Label (Chapter 13) | 372 | 13-32 | Fixed length of four alphanumeric characters; left-aligned and space-filled |
| EL15 | Element 15 Card Type Total Amount (Chapter 13) | 374 | 13-34 | Fixed length of eight digits with two assumed decimal places |
| EL16 | Element 16 Card Type Total Count (Chapter 13) | 375 | 13-35 | Fixed length of five digits |
| EL16-VAL | Element 16 Card Type Total Count (Chapter 13) | 375 | 13-35 | Valid Codes/Values: 00001–99999 |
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
| EL83-5 | Element 83 Response Code (Chapter 13) | 404 | 13-64 | 5 Approved—Totals |
| EL83-6 | Element 83 Response Code (Chapter 13) | 404 | 13-64 | 6 Approved—Totals with electronic mail retrieval pending |
| EL83-B | Element 83 Response Code (Chapter 13) | 404 | 13-64 | B Approved—Totals with electronic mail retrieval pending and proprietary data pending |
| EL83-D | Element 83 Response Code (Chapter 13) | 404 | 13-64 | D Approved—Totals with proprietary data pending |
| EL83-N | Element 83 Response Code (Chapter 13) | 404 | 13-64 | N Approved—Totals with Proprietary Host Discount data pending |
| EL83-W | Element 83 Response Code (Chapter 13) | 405 | 13-65 | W Approved—Totals with Proprietary Custom Receipt Text pending |
| EL84 | Element 84 Segment Length (Chapter 13) | 406 | 13-66 | This figure is calculated using the lengths of all data elements in the segment plus all Field Separators/Product Data Field Delimiters related to those elements. |
| EL86-FMT | Element 86 Sequence Number (Chapter 13) | 409 | 13-69 | Valid Codes/Values: 000001–999999 |
| EL86-PREAUTH | Element 86 Sequence Number (Chapter 13) | 409 | 13-69 | In the case of a preauthorized transaction, the Sequence Number in the Purchase/Capture is the same Sequence Number as in the transaction’s Authorization Only request. |
| EL86-REV | Element 86 Sequence Number (Chapter 13) | 409 | 13-69 | In the case of a purchase reversal/void or time-out reversal transaction, the Sequence Number must be the same as in the original transaction request. |
| EL96 | Element 96 Software Version (Chapter 13) | 414 | 13-74 | Fixed length of eight alphanumeric characters |
| S10.1.1.2-FOLLOW | Section 10.1.1.2 Track Support | 81 | 10-2 | All follow-up transactions should use truncated Track 2 or truncated Track 2 facsimile. |
| S10.1.2-LIST | Section 10.1.2 Supported Transaction Types | 83 | 10-4 | The following point-of-sale transactions are supported for credit card processing: Purchase/Capture Purchase Reversal Authorization Only Merchandise Return Time-out Reversal Mail/Phone Purchase Mail/Phone Authorization Only Mail/Phone Reversal |
| S10.1.2.1-SEQ | Section 10.1.2.1 Partial Approval Transaction | 84 | 10-5 | The Sequence Number must be the Sequence Number contained in the original transaction request. |
| S10.1.8.2 | Section 10.1.8.2 Track Support Requirements | 94 | 10-15 | The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date (Storage format – YYMM). |
| S10.14.3-ONLINE | Section 10.14.3 EMV PIN (Personal Identification Number) Processing | 162 | 10-83 | Online PIN: This is applicable for credit or debit transactions, in which the PIN is electronically sent to and validated by the card issuer. |
| S11.1-DS1 | Section 11.1 Financial Transactions (Data Section No. 1) | 167 | 11-4 | All Financial Transaction Requests contain Element Nos. 55 and 63. |
| S11.4-TOTALS | Section 11.4.1.1 Totals Request | 178 | 11-15 | Note: Totals Request messages do not contain Data Section No. 2 [Standard Message Data Segment (Data Segment No. 100)]. |
| S12.1-FS | Section 12.1 Standard Message Data Segment | 223 | 12-6 | When a field is not populated, still send the Field Separator. |
| S12.1-LEN | Section 12.1 Standard Message Data Segment | 223 | 12-6 | Identifies the data segment's length, including Segment Type's length and Field Separators. |
| S12.1-ROW3 | Section 12.1 Standard Message Data Segment | 223 | 12-6 | 3 44 Information Byte 1 R |
| S12.1-TYPE | Section 12.1 Standard Message Data Segment | 223 | 12-6 | Fixed value: 100 |
| S12.10-FS | Section 12.10 Variable Information Data Segment | 246 | 12-29 | A Field Separator follows the final Variable Information Section. |
| S12.10-LEN | Section 12.10 Variable Information Data Segment | 246 | 12-29 | Identifies the length of Variable Information (Element No. 113). |
| S12.10-TYPE | Section 12.10 Variable Information Data Segment | 246 | 12-29 | Fixed value: 111 |
| S12.3-ROW3 | Section 12.3 Product Code Data Segment | 230 | 12-13 | 3 87 Service Level 1 R Identifies the type of sale. |
| S12.6-CAT | Section 12.6 Totals Data Segment | 237 | 12-20 | Field Nos. 15–17 are sent up to a maximum of 18 times—once for each of the following card types—in the order shown and only when data occurs for a card type. |
| S12.6-FS | Section 12.6 Totals Data Segment | 235 | 12-18 | Field Nos. 1–14 are separated by Field Separators, with a Field Separator following Field No. 14. |
| S12.6-NOFS | Section 12.6 Totals Data Segment | 235 | 12-18 | Field Nos. 15–17 are not separated by Field Separators. |
| S12.6-PROMPT | Section 12.6 Totals Data Segment | 235 | 12-18 | Identifies the format type for the requested totals. Fixed value: 990 |
| S12.6-TYPE | Section 12.6 Totals Data Segment | 235 | 12-18 | Identifies the type of data segment being formatted. Fixed value: 105 |
| S12.7-ROW12 | Section 12.7 Loyalty Card Data Segment | 239 | 12-22 | 12 148 Payment Tender Type 2 R Used to determine whether the transaction is a multiple-card transaction involving a loyalty card. |
| S2.3.1-DEVICE | Section 2.3.1 Time-out by Customer's Host/Controller/POS System | 40 | 2-5 | A TOR must be sent from the same device as the original financial transaction request that resulted in the TOR. |
| S2.3.1-MATCH | Section 2.3.1 Time-out by Customer's Host/Controller/POS System | 40 | 2-5 | The Sequence Number, Account Number, and dollar amount—assigned by the customer's host/controller/POS system—are the elements used to match a request with its respective response. |
| S9.2-GT | Section 9.2 Local Totals | 72 | 9-8 | The grand total includes all transactions except the non-financial transactions grouped in the following categories: • AO—Authorization only |
| S9.2-PUR | Section 9.2 Local Totals | 72 | 9-8 | A Purchase/Capture increases the count and dollar amount of the corresponding category as well as the grand total. |
| S9.2-RET | Section 9.2 Local Totals | 72 | 9-8 | A Merchandise Return increases the count and decreases the dollar amount for the corresponding category as well as the grand total. |
| S9.2-REV | Section 9.2 Local Totals | 72 | 9-8 | A Reversal decreases the count and dollar amount of the corresponding category as well as the grand total. |

Regenerate: `python knowledge_base/atl105_kb.py validate-run --run C:\Users\F5QGZOJ\Downloads\65_BR_dump_27_11\bank_of_america_paypoint_debit --out "C:\Users\F5QGZOJ\OneDrive - Fiserv Corp\Desktop\TestAISol\core-auth-ai-validation-framework\regression-artifact-validator\65_BR_dump_27_11_output\bank_of_america_paypoint_debit" --label 65BR-27-11 --compare-to mastercard_Credit_27_11_24:main:20261127-171107-62a3bc`.

