# ATL105 validation of 11 test cases of the run and their 23 test data files

**Run:** [moneris_canada_credit](../../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/) (MasterCard Credit run of 27 Nov 2026), build `atl105-full-generated-1d0704b14a`  
**Specification:** BUYPASS Platform ATL105 Message Format Specifications, release 2026-4 (October 09, 2026). The attached PDF (`BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-4 (1).pdf`) is byte-identical (SHA-256) to the 2026-4 PDF whose text the validator reads, so every page number below can be opened in that PDF.  
**PDF p.** = page number in the PDF viewer; **printed** = page number in the ATL105 page footer.

ATL105 result of each test case, every segment and field: [TC-016817](TC-016817.md), [TC-016873](TC-016873.md), [TC-017336](TC-017336.md), [TC-017050](TC-017050.md), [TC-017071](TC-017071.md), [TC-016844](TC-016844.md), [TC-016884](TC-016884.md), [TC-017051](TC-017051.md), [TC-016833](TC-016833.md), [TC-017142](TC-017142.md), [TC-017164](TC-017164.md). Detailed step-by-step guides for 5 test cases: [TC-016817](../Manual%20Validation/TC-016817-Manual-Validation.md), [TC-016873](../Manual%20Validation/TC-016873-Manual-Validation.md), [TC-017336](../Manual%20Validation/TC-017336-Manual-Validation.md), [TC-016844](../Manual%20Validation/TC-016844-Manual-Validation.md), [TC-016884](../Manual%20Validation/TC-016884-Manual-Validation.md).

## 1. Result at a glance

| Result | Test cases | Meaning |
|---|---:|---|
| **FAIL** | 10 | At least one test data or test case defect that must be fixed |
| **BLOCKED** | 1 | No defect, but a client value or a run-time value is still missing |
| **REVIEW** | 0 | No defect; a citation must be corrected or a point confirmed with BUYPASS |
| **PASS** | 0 | Nothing found |
| **DEVICE** | 0 | Device-only test: no message to BUYPASS; only its ATL105 citations could be checked |
| Total | 11 | 11 send a message to BUYPASS (23 test data files); 0 are device-only or have no test data |

Findings by kind (a test case can have several):

| Kind | Findings | Test cases | Effect on the result |
|---|---:|---:|---|
| Test data defect | 22 | 10 | FAIL |
| Test case issue to correct | 2 | 2 | REVIEW |
| Citation issue | 3 | 3 | REVIEW |
| Awaiting client input / run-time value | 36 | 11 | BLOCKED |
| To confirm with BUYPASS / SME | 7 | 7 | REVIEW |
| Intended violation of a negative test (correct) | 4 | 4 | none |
| AI validator rule not applicable - value checked and correct | 3 | 3 | none |
| Information | 6 | 6 | none |

Data segments in the test data: 100 (19 files), 105 (4 files), 111 (19 files), 135 (19 files).

## 2. How every test case and test data file was checked

1. **Trained AI validator** (`scripts/validate-td-against-atl105-spec.py`, the rules built in the earlier MasterCard, Interlink and Maestro reviews): Data Section 1, all 17 fields of Segment 100, Segment 111 with Tables 005/031/030 and the Credential on File tables, Segment 130 (EMV) with its TLV chip data, Segment 105 (Totals), links between steps (Sequence Number, card, terminal, entry mode), expected Response Codes, and every ATL105 quote in the test case (`spec_basis`) against the page it cites.
2. **Extended checks for this run** (`scripts/validate-run-and-build-manual-validation.py`): the other data segments (101, 102, 104, 108, 123, 145, 153 - Segment Type, Segment Length with each segment's Field Separator rule, Chapter 13 format of every field, TLV structure), every Variable Information table ID, values awaited from the client, each test case's own `rule_checks`, test data vs test case value fidelity for all segments, identical requests across all test cases, Sequence Number uniqueness per terminal, Time-out Reversal flows, negative-test premises and conditional fields.
3. **Classification**: every finding was sorted into the kinds in section 1. Findings of negative tests that are the rule the test deliberately breaks are listed as *intended* (correct). Where the trained rule did not fit a new flow of this run, the value was checked against ATL105 and the finding listed as *AI rule not applicable* (section 9) with the reason.
4. Every ATL105 text quoted in this report (listed in section 11) was found word for word on the stated page when this report was generated.

## 3. Defects in the test data (must be fixed)

### 3.1 D-01 - Totals Request: card bucket count/amount does not match the transactions of the flow

**3 test cases, 3 findings, 3 test data files** - kind: Test data defect

Rules: `TOTALS_FLOW_MISMATCH` (3).

ATL105:

- Section 9.2 Local Totals, PDF p.72 (printed 9-8): "The grand total includes all transactions except the non-financial transactions grouped in the following categories: • AO—Authorization only"
- Section 9.2 Local Totals, PDF p.72 (printed 9-8): "A Purchase/Capture increases the count and dollar amount of the corresponding category as well as the grand total."
- Section 9.2 Local Totals, PDF p.72 (printed 9-8): "A Reversal decreases the count and dollar amount of the corresponding category as well as the grand total."
- Section 12.6 Totals Data Segment, PDF p.237 (printed 12-20): "Field Nos. 15–17 are sent up to a maximum of 18 times—once for each of the following card types—in the order shown and only when data occurs for a card type."
- Element 16 Card Type Total Count (Chapter 13), PDF p.375 (printed 13-35): "Fixed length of five digits"
- Element 15 Card Type Total Amount (Chapter 13), PDF p.374 (printed 13-34): "Fixed length of eight digits with two assumed decimal places"
- Section 9.2 Local Totals, PDF p.72 (printed 9-8): "A Merchandise Return increases the count and decreases the dollar amount for the corresponding category as well as the grand total."

What is wrong (one example per kind of problem):

- `TOTALS_FLOW_MISMATCH` (TC-017050) - Section 9.2 counts each approved transaction into its card bucket: step 1 auth only $15.00: Authorization Only - AO bucket, not in the grand total; step 2 completion $15.00: count +1, amount +$15.00. Card Type Total Amount should be 00001500 ($15.00), the file has 00000000; Grand Total should be 00001500, the file has 00000000.
- `TOTALS_FLOW_MISMATCH` (TC-017051) - Section 9.2 counts each approved transaction into its card bucket: step 1 auth only $15.00: Authorization Only - AO bucket, not in the grand total. The AO bucket nets to count 0 and amount 0 (so it is not sent at all), but the file has count 00001 and amount 00001500.

| Test case | Step | Rule | Where (test data file / field) | Value | Expected / fix |
|---|---|---|---|---|---|
| [TC-017050](../../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L201) (BR14_TS7_TC21) | 3 | `TOTALS_FLOW_MISMATCH` | [TD-TC-017050.step3.totals.json](../../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017050.step3.totals.json) | `count 00001, amount 00000000, grand total 00000000` | Count 00001, amount 00001500, grand total 00001500 |
| [TC-017051](../../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L202) (BR14_TS7_TC22) | 2 | `TOTALS_FLOW_MISMATCH` | [TD-TC-017051.step2.totals.json](../../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017051.step2.totals.json) | `count 00001, amount 00001500, grand total 00000000` | Leave out the AO bucket and send Grand Total 00000000 |
| [TC-017071](../../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L221) (BR14_TS8_TC17) | 3 | `TOTALS_FLOW_MISMATCH` | [TD-TC-017071.step3.totals.json](../../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017071.step3.totals.json) | `count 00001, amount 00000000, grand total 00000000` | Count 00001, amount 00001500, grand total 00001500 |

Scenarios: BR14_TS7 (2), BR14_TS8 (1)

**How to check by hand:** Open the Totals Request file, read CardLabel / CardTypeTotalCount / CardTypeTotalAmount / GrandTotal and recompute them from the earlier steps of the same test case (Section 9.2).

**Fix:** Compute the totals from the approved steps of the flow; an Authorization Only goes to the AO bucket and is left out of the grand total; a bucket with net count 0 is not sent; count and amount must agree.

### 3.2 D-07 - Test data does not meet a rule check written in its own test case

**2 test cases, 2 findings, 2 test data files** - kind: Test data defect

Rules: `X_RULE_CHECK` (2).

What is wrong (one example per kind of problem):

- `X_RULE_CHECK` (TC-016844) - The test case asserts 'split tender: a different form of payment pays the remaining balance (p.84, p.87)' (value_differs_from_step, expect hold), but in the test data: Account Number step 2 '5533053771255365' vs step 1 '5533053771255365'.

| Test case | Step | Rule | Where (test data file / field) | Value | Expected / fix |
|---|---|---|---|---|---|
| [TC-016844](../../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L22) (BR14_TS1_TC22) | 2 | `X_RULE_CHECK` | test case rule_checks SPLIT-TENDER-CARD-B (step 2) | `Account Number step 2 '5533053771255365'…53771255365'` | Correct the test data (or the rule check) so that the assertion holds. |
| [TC-016884](../../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L56) (BR14_TS2_TC21) | 2 | `X_RULE_CHECK` | test case rule_checks SPLIT-TENDER-CARD-B (step 2) | `Account Number step 2 '5532939588194832'…39588194832'` | Correct the test data (or the rule check) so that the assertion holds. |

Scenarios: BR14_TS1 (1), BR14_TS2 (1)

**How to check by hand:** Read the rule_checks entry in test_cases.jsonl and apply it to the test data file.

**Fix:** Correct the test data (or the rule check) so that the test case's own assertion holds.

### 3.3 D-09 - A negative test breaks more than the one rule it is meant to break

**1 test case, 1 finding, 1 test data file** - kind: Test data defect

Rules: `TABLE_005` (1).

ATL105:

- Appendix I. Variable Information Data Layouts - Point-of-Service Entry Mode Information (Table 005), PDF p.555 (printed Appendix I-6): "Point-of-Service Entry Mode Information"
- Appendix J. Valid Point-of-Service Entry Mode Codes, PDF p.638 (printed Appendix J-1): "02 Magnetic stripe read with partial track data"
- Appendix J. Valid Point-of-Service Entry Mode Codes, PDF p.639 (printed Appendix J-2): "1 PIN entry capability (including both EMV Contact and Contactless)"

What is wrong (one example per kind of problem):

- `TABLE_005` (TC-017336) - '021' has entry mode '02', which does not fit the MAGSTRIPE scenario (expected 90).

| Test case | Step | Rule | Where (test data file / field) | Value | Expected / fix |
|---|---|---|---|---|---|
| [TC-017336](../../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L468) (BR14_TS18_TC1) | 1 | `TABLE_005` | TD-TC-017336.json -> Variable Information Data Segment -> VariableInformationSection[0] | `021` | 021 |

Scenarios: BR14_TS18 (1)

**How to check by hand:** Compare the failing field with the field the test case deliberately changes (flags DELIBERATE_CONSTRAINT_VIOLATION / method deliberate_violation_*).

**Fix:** Keep every other field valid so the decline can only come from the rule under test.

### 3.4 D-11 - Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)

**1 test case, 1 finding, 1 test data file** - kind: Test data defect

Rules: `FIELD_105_13` (1).

ATL105:

- Element 13 Card Label (Chapter 13), PDF p.372 (printed 13-32): "Fixed length of four alphanumeric characters; left-aligned and space-filled"
- Section 12.6 Totals Data Segment, PDF p.237 (printed 12-20): "Field Nos. 15–17 are sent up to a maximum of 18 times—once for each of the following card types—in the order shown and only when data occurs for a card type."

What is wrong (one example per kind of problem):

- `FIELD_105_13` (TC-017051) - 'AO  ' is not the CC bucket of a MasterCard Credit card.

| Test case | Step | Rule | Where (test data file / field) | Value | Expected / fix |
|---|---|---|---|---|---|
| [TC-017051](../../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L202) (BR14_TS7_TC22) | 2 | `FIELD_105_13` | [TD-TC-017051.step2.totals.json](../../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017051.step2.totals.json#L20) | `AO  ` | A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket. |

Scenarios: BR14_TS7 (1)

**How to check by hand:** Open the field named in the finding and apply the ATL105 rule quoted with it.

**Fix:** Correct the value as stated in the finding.

### 3.5 D-13 - Card read from the chip / stripe, but Card Discretionary Block Data holds only an MMYY expiry instead of the Track 2 data after the '='

**10 test cases, 12 findings, 12 test data files** - kind: Test data defect

Rules: `FIELD_12` (12).

ATL105:

- Element 12 Card Discretionary Block Data (Chapter 13), PDF p.371 (printed 13-31): "Account Number is considered the data before the = character, and Card Discretionary Block Data is considered the data after the = character."
- Element 12 Card Discretionary Block Data (Chapter 13), PDF p.371 (printed 13-31): "Account Number and Card Discretionary Block Data combined do not exceed 76 characters for Track 1 or 37 characters for Track 2."

What is wrong (one example per kind of problem):

- `FIELD_12` (TC-016817) - '0629' does not start with an expiry (YYMM) and a 3-digit service code, as Track 2 data does.

| Test case | Step | Rule | Where (test data file / field) | Value | Expected / fix |
|---|---|---|---|---|---|
| [TC-016817](../../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L1) (BR14_TS1_TC1) | 1 | `FIELD_12` | [TD-TC-016817.step1.purchase.json](../../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016817.step1.purchase.json#L15) | `0629` | A value that meets: AN, variable length 51. |
| [TC-016873](../../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L46) (BR14_TS2_TC11) | 1 | `FIELD_12` | [TD-TC-016873.step1.purchase.json](../../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016873.step1.purchase.json#L15) | `1031` | A value that meets: AN, variable length 51. |
| [TC-017336](../../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L468) (BR14_TS18_TC1) | 1 | `FIELD_12` | [TD-TC-017336.json](../../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017336.json#L15) | `0532` | A value that meets: AN, variable length 51. |
| [TC-017050](../../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L201) (BR14_TS7_TC21) | 1 | `FIELD_12` | [TD-TC-017050.step1.auth-only.json](../../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017050.step1.auth-only.json#L15) | `0327` | A value that meets: AN, variable length 51. |
| [TC-017071](../../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L221) (BR14_TS8_TC17) | 1 | `FIELD_12` | [TD-TC-017071.step1.auth-only.json](../../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017071.step1.auth-only.json#L15) | `0129` | A value that meets: AN, variable length 51. |
| [TC-016844](../../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L22) (BR14_TS1_TC22) | 1 | `FIELD_12` | [TD-TC-016844.step1.purchase.json](../../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016844.step1.purchase.json#L15) | `0928` | A value that meets: AN, variable length 51. |
| [TC-016844](../../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L22) (BR14_TS1_TC22) | 2 | `FIELD_12` | [TD-TC-016844.step2.split-tender.json](../../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016844.step2.split-tender.json#L15) | `0928` | A value that meets: AN, variable length 51. |
| [TC-016884](../../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L56) (BR14_TS2_TC21) | 1 | `FIELD_12` | [TD-TC-016884.step1.purchase.json](../../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016884.step1.purchase.json#L15) | `0931` | A value that meets: AN, variable length 51. |
| [TC-016884](../../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L56) (BR14_TS2_TC21) | 2 | `FIELD_12` | [TD-TC-016884.step2.split-tender.json](../../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016884.step2.split-tender.json#L15) | `0931` | A value that meets: AN, variable length 51. |
| [TC-017051](../../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L202) (BR14_TS7_TC22) | 1 | `FIELD_12` | [TD-TC-017051.step1.auth-only.json](../../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017051.step1.auth-only.json#L15) | `0429` | A value that meets: AN, variable length 51. |
| [TC-016833](../../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L13) (BR14_TS1_TC13) | 1 | `FIELD_12` | [TD-TC-016833.step1.purchase.json](../../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016833.step1.purchase.json#L15) | `0131` | A value that meets: AN, variable length 51. |
| [TC-017164](../../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L309) (BR14_TS13_TC7) | 1 | `FIELD_12` | [TD-TC-017164.step1.return.json](../../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017164.step1.return.json#L15) | `1027` | A value that meets: AN, variable length 51. |

Scenarios: BR14_TS1 (4), BR14_TS2 (3), BR14_TS7 (2), BR14_TS18 (1), BR14_TS8 (1), BR14_TS13 (1)

**How to check by hand:** Open the test data file: Table 005 starts with 05 / 07 / 90 / 91 (card read), but CardDiscretionaryBlockData is 4 digits (MMYY). For a read card it must be the Track 2 data after the '=': expiry YYMM, 3-digit service code, discretionary data.

**Fix:** Send the test card's Track 2 (equivalent) data after the '=' (YYMM + service code 2xx for a chip card + discretionary data), or use a keyed entry mode if only the expiry is known.

### 3.6 D-16 - Follow-on step sends the keyed card's MMYY expiry instead of YYMM

**3 test cases, 3 findings, 3 test data files** - kind: Test data defect

Rules: `FIELD_12` (3).

ATL105:

- Section 10.1.8.2 Track Support Requirements, PDF p.94 (printed 10-15): "The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date (Storage format – YYMM)."
- Section 10.1.1.2 Track Support, PDF p.81 (printed 10-2): "All follow-up transactions should use truncated Track 2 or truncated Track 2 facsimile."

What is wrong (one example per kind of problem):

- `FIELD_12` (TC-016817) - Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '0629' (June 2029). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '2906'; the file repeats '0629', which read as YYMM is month '29' - not a valid month.
- `FIELD_12` (TC-016873) - Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '1031' (October 2031). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '3110'; the file repeats '1031', which read as YYMM is month '31' - not a valid month.
- `FIELD_12` (TC-016833) - Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '0131' (January 2031). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '3101'; the file repeats '0131', which read as YYMM is month '31' - not a valid month.

| Test case | Step | Rule | Where (test data file / field) | Value | Expected / fix |
|---|---|---|---|---|---|
| [TC-016817](../../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L1) (BR14_TS1_TC1) | 2 | `FIELD_12` | [TD-TC-016817.step2.reversal.json](../../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016817.step2.reversal.json#L15) | `0629` | A value that meets: Follow-on transaction: expiry as YYMM only (original MMYY 0629 -> 2906). |
| [TC-016873](../../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L46) (BR14_TS2_TC11) | 2 | `FIELD_12` | [TD-TC-016873.step2.reversal.json](../../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016873.step2.reversal.json#L15) | `1031` | A value that meets: Follow-on transaction: expiry as YYMM only (original MMYY 1031 -> 3110). |
| [TC-016833](../../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L13) (BR14_TS1_TC13) | 2 | `FIELD_12` | [TD-TC-016833.step2.reversal.json](../../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016833.step2.reversal.json#L15) | `0131` | A value that meets: Follow-on transaction: expiry as YYMM only (original MMYY 0131 -> 3101). |

Scenarios: BR14_TS1 (2), BR14_TS2 (1)

**How to check by hand:** Open the follow-on step file (reversal, time-out reversal, cancellation, void, completion) and read CardDiscretionaryBlockData: it repeats the original's MMYY expiry (e.g. 0131 = January 2031). A follow-on transaction is formatted from stored card data as Account Number = YYMM (3101).

**Fix:** Send the expiry as YYMM in every follow-on step: swap month and year of the original's MMYY.

## 4. Defects and issues in the test cases (design, status, expected results)

### 4.1 C-04 - Expected Response Code not stated for a step, or several codes accepted

**2 test cases, 2 findings** - kind: Test case issue to correct

Rules: `EXPECTED_RESPONSE_OPEN` (2).

ATL105:

- Element 83 Response Code (Chapter 13), PDF p.404 (printed 13-64): "0 Approved—Purchase/Capture"
- Element 83 Response Code (Chapter 13), PDF p.404 (printed 13-64): "2 Approved—Authorization only"

What is wrong (one example per kind of problem):

- `EXPECTED_RESPONSE_OPEN` (TC-016817) - The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns.
- `EXPECTED_RESPONSE_OPEN` (TC-017164) - The expected response is left open ('?'), so a run cannot pass or fail on the Response Code. Element 83 has a separate approval code for each kind of transaction.

| Test case | Step | Rule | Where (test data file / field) | Value | Expected / fix |
|---|---|---|---|---|---|
| [TC-016817](../../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L1) (BR14_TS1_TC1) | - | `EXPECTED_RESPONSE_OPEN` | test case expected_response.response_code (step 2) | `any of 0, 2` | State the one expected Response Code for this transaction type (from BUYPASS or a reference run). |
| [TC-017164](../../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L309) (BR14_TS13_TC7) | - | `EXPECTED_RESPONSE_OPEN` | test case step 1 expected_response | `? (FLAG)` | State the expected Response Code for this transaction type (from BUYPASS or a reference run). |

Scenarios: BR14_TS1 (1), BR14_TS13 (1)

**How to check by hand:** Open tx_legs[i].expect / steps[i].expected_response: no response_code value; or expected_response.response_code.acceptable_values lists several approval codes (e.g. 0 and 2) for a non-totals step. Approved-Totals codes 5/6/B/D/N/W for a Totals Request are accepted (Element 83, p.404-405).

**Fix:** State the expected Response Code (from BUYPASS or a reference run).

## 5. Citation issues (the ATL105 text quoted in the test cases)

### 5.1 Q-03 - Quote is not word-for-word

**1 test case, 1 finding** - kind: Citation issue

Rules: `QUOTE_PARAPHRASED` (1).

ATL105:

- Element 121 Partial Approval Indicator (Chapter 13), PDF p.440 (printed 13-100): "This value indicates that the Merchant supports credit/debit/fleet Partial Approval transactions."

What is wrong (one example per kind of problem):

- `QUOTE_PARAPHRASED` (TC-017336) - The test case quotes "Partial Approval Indicator: N max 1" for p.440. Not word-for-word: all its words are on the cited page, but not in this form.

| Test case | Step | Rule | Where (test data file / field) | Value | Expected / fix |
|---|---|---|---|---|---|
| [TC-017336](../../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L468) (BR14_TS18_TC1) | - | `QUOTE_PARAPHRASED` | test case spec_basis | `Partial Approval Indicator: N max 1` | Quote the text exactly as it appears: "This value indicates that the Merchant supports credit/debit/fleet Partial Approval transactions.". |

Scenarios: BR14_TS18 (1)

**How to check by hand:** Compare the quote with the page text.

**Fix:** Quote word for word.

### 5.2 Q-04 - Citation or device checkpoint from an unrelated section or document

**2 test cases, 2 findings** - kind: Citation issue

Rules: `QUOTE_CONTEXT` (2).

ATL105:

- Section 10.1.6.1.3 Split Tender Processing (part of 10.1.6 Healthcare Auto-Substantiation Service), PDF p.87 (printed 10-8): "A Split Tender transaction results when a Partial Approval is returned to the POS in the transaction response."
- Section 10.1.2.1 Partial Approval Transaction, PDF p.84 (printed 10-5): "Approved Amount (Element No. 6) contains the approved partial amount, and the POS device must prompt for payment of the remaining balance due on the sale."

What is wrong (one example per kind of problem):

- `QUOTE_CONTEXT` (TC-016844) - The quote is word-for-word, but it comes from Section 10.1.6.1.3 Split Tender Processing (part of 10.1.6 Healthcare Auto-Substantiation Service), PDF p.87 (printed 10-8); that section is about FSA/HRA healthcare benefit cards.

| Test case | Step | Rule | Where (test data file / field) | Value | Expected / fix |
|---|---|---|---|---|---|
| [TC-016844](../../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L22) (BR14_TS1_TC22) | - | `QUOTE_CONTEXT` | test case spec_basis | `A Split Tender transaction results when …on response.` | Cite Section 10.1.2.1 Partial Approval Transaction, PDF p.84 (printed 10-5) as the main basis for a normal MasterCard credit card. |
| [TC-016884](../../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L56) (BR14_TS2_TC21) | - | `QUOTE_CONTEXT` | test case spec_basis | `A Split Tender transaction results when …on response.` | Cite Section 10.1.2.1 Partial Approval Transaction, PDF p.84 (printed 10-5) as the main basis for a normal MasterCard credit card. |

Scenarios: BR14_TS1 (1), BR14_TS2 (1)

**How to check by hand:** Read the cited text: it covers another transaction, card or industry.

**Fix:** Cite the rule that applies.

## 6. Values awaiting client input or run-time values (BLOCKED, not defects)

### 6.1 I-01 - Terminal Identifier is a generated placeholder

**11 test cases, 11 findings** - kind: Awaiting client input / run-time value

Rules: `TERMINAL_PLACEHOLDER` (11).

ATL105:

- Element 102 Terminal Identifier (Chapter 13), PDF p.417 (printed 13-77): "The Terminal Identifier must be assigned by and set up at BUYPASS."
- Element 102 Terminal Identifier (Chapter 13), PDF p.417 (printed 13-77): "State Code (Pos. Nos. 3–4) Any valid 2-character State Code (ANSI® Code)."
- Appendix D. Valid State Codes, PDF p.515 (printed Appendix D-2): "Oregon OR 41"

What is wrong (one example per kind of problem):

- `TERMINAL_PLACEHOLDER` (TC-016817) - The test case flags the merchant as a placeholder (MERCHANT_PLACEHOLDER), so 'JX41894821001' was generated, not assigned by BUYPASS. Its State Code (positions 3-4) '41' = Oregon (OR), United States.

| Test case | Step | Rule | Where (test data file / field) | Value | Expected / fix |
|---|---|---|---|---|---|
| [TC-016817](../../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L1) (BR14_TS1_TC1) | - | `TERMINAL_PLACEHOLDER` | Standard Message Data Segment -> TerminalIdentifier (every step) | `JX41894821001` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. |
| [TC-016873](../../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L46) (BR14_TS2_TC11) | - | `TERMINAL_PLACEHOLDER` | Standard Message Data Segment -> TerminalIdentifier (every step) | `JX41894821001` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. |
| [TC-017336](../../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L468) (BR14_TS18_TC1) | - | `TERMINAL_PLACEHOLDER` | Standard Message Data Segment -> TerminalIdentifier (every step) | `JX41894821001` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. |
| [TC-017050](../../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L201) (BR14_TS7_TC21) | - | `TERMINAL_PLACEHOLDER` | Standard Message Data Segment -> TerminalIdentifier (every step) | `JX41894821001` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. |
| [TC-017071](../../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L221) (BR14_TS8_TC17) | - | `TERMINAL_PLACEHOLDER` | Standard Message Data Segment -> TerminalIdentifier (every step) | `JX41894821001` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. |
| [TC-016844](../../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L22) (BR14_TS1_TC22) | - | `TERMINAL_PLACEHOLDER` | Standard Message Data Segment -> TerminalIdentifier (every step) | `JX41894821001` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. |
| [TC-016884](../../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L56) (BR14_TS2_TC21) | - | `TERMINAL_PLACEHOLDER` | Standard Message Data Segment -> TerminalIdentifier (every step) | `JX41894821001` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. |
| [TC-017051](../../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L202) (BR14_TS7_TC22) | - | `TERMINAL_PLACEHOLDER` | Standard Message Data Segment -> TerminalIdentifier (every step) | `JX41894821001` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. |
| [TC-016833](../../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L13) (BR14_TS1_TC13) | - | `TERMINAL_PLACEHOLDER` | Standard Message Data Segment -> TerminalIdentifier (every step) | `JX41894821001` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. |
| [TC-017142](../../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L288) (BR14_TS12_TC5) | - | `TERMINAL_PLACEHOLDER` | Standard Message Data Segment -> TerminalIdentifier (every step) | `JX41894821001` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. |
| [TC-017164](../../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L309) (BR14_TS13_TC7) | - | `TERMINAL_PLACEHOLDER` | Standard Message Data Segment -> TerminalIdentifier (every step) | `JX41894821001` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. |

Scenarios: BR14_TS1 (3), BR14_TS2 (2), BR14_TS7 (2), BR14_TS18 (1), BR14_TS8 (1), BR14_TS12 (1), BR14_TS13 (1)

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

- `TOTALS_VERSION_PLACEHOLDER` (TC-017050) - ATL105 requires the device's hardware, software and firmware versions on a Totals Request. The test case generated random values, so they do not identify a certified device.

| Test case | Step | Rule | Where (test data file / field) | Value | Expected / fix |
|---|---|---|---|---|---|
| [TC-017050](../../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L201) (BR14_TS7_TC21) | 3 | `TOTALS_VERSION_PLACEHOLDER` | [TD-TC-017050.step3.totals.json](../../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017050.step3.totals.json) | `DEOUTCY3, BV55161D, 20D7Y5IG` | Use the versions of the certified device that runs the test. |
| [TC-017071](../../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L221) (BR14_TS8_TC17) | 3 | `TOTALS_VERSION_PLACEHOLDER` | [TD-TC-017071.step3.totals.json](../../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017071.step3.totals.json) | `DUQZDYB3, UGJ973C8, TJ3YQDQ5` | Use the versions of the certified device that runs the test. |
| [TC-017051](../../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L202) (BR14_TS7_TC22) | 2 | `TOTALS_VERSION_PLACEHOLDER` | [TD-TC-017051.step2.totals.json](../../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017051.step2.totals.json) | `A0FFLO1Y, TCW7AE44, 5F7XD1BQ` | Use the versions of the certified device that runs the test. |
| [TC-017164](../../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L309) (BR14_TS13_TC7) | 2 | `TOTALS_VERSION_PLACEHOLDER` | [TD-TC-017164.step2.totals.json](../../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017164.step2.totals.json) | `BN47VC8Q, U65LG14P, ZOPIMIGI` | Use the versions of the certified device that runs the test. |

Scenarios: BR14_TS7 (2), BR14_TS8 (1), BR14_TS13 (1)

**How to check by hand:** Hardware/Software/Firmware Version hold random strings.

**Fix:** Client to supply the versions of the certified device.

### 6.3 I-12 - Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value)

**11 test cases, 21 findings, 19 test data files** - kind: Awaiting client input / run-time value

Rules: `KB_DECLARED_STAND_IN` (21).

ATL105:

- Section 10.1.2.1 Partial Approval Transaction, PDF p.84 (printed 10-5): "Approved Amount (Element No. 6) contains the approved partial amount, and the POS device must prompt for payment of the remaining balance due on the sale."

What is wrong (one example per kind of problem):

- `KB_DECLARED_STAND_IN` (TC-016817) - Declared stand-in: test_data_meta/TD-TC-016817.step1.purchase.meta.json lists AccountNumber = '5568560259207989' as awaiting_client_value. The validator reported D-06 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5568560259207989'.
- `KB_DECLARED_STAND_IN` (TC-016817) - Declared stand-in: test_data_meta/TD-TC-016817.step2.reversal.meta.json lists AccountNumber = '5568560259207989' as awaiting_client_value. The validator reported D-06 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5568560259207989'.
- `KB_DECLARED_STAND_IN` (TC-017336) - Declared stand-in: test_data_meta/TD-TC-017336.meta.json lists AccountNumber = '5569008859500634' as awaiting_client_value. The validator reported D-09 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5569008859500634'.
- `KB_DECLARED_STAND_IN` (TC-017050) - Declared stand-in: test_data_meta/TD-TC-017050.step1.auth-only.meta.json lists AccountNumber = '5568872320821429' as awaiting_client_value. The validator reported D-06 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5568872320821429'.
- `KB_DECLARED_STAND_IN` (TC-017050) - Declared stand-in: test_data_meta/TD-TC-017050.step2.completion.meta.json lists AccountNumber = '5568872320821429' as awaiting_client_value. The validator reported D-06 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5568872320821429'.
- `KB_DECLARED_STAND_IN` (TC-016844) - Declared stand-in: test_data_meta/TD-TC-016844.step2.split-tender.meta.json lists AccountNumber = '5533053771255365' as awaiting_client_value. The validator reported D-11 LINK_ACCOUNTNUMBER: Step 2: a different card pays the remaining balance - check failed - Step 2 has '5533053771255365' and step 1 has '5533053771255365'.
- `KB_DECLARED_STAND_IN` (TC-016844) - Declared stand-in: test_data_meta/TD-TC-016844.step2.split-tender.meta.json lists AccountNumber = '5533053771255365' as awaiting_client_value. The validator reported D-06 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5533053771255365'.
- `KB_DECLARED_STAND_IN` (TC-017142) - Declared stand-in: test_data_meta/TD-TC-017142.step1.moto-auth-only.meta.json lists AccountNumber = '5560921577048521' as awaiting_client_value. The validator reported D-09 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5560921577048521'.
- `KB_DECLARED_STAND_IN` (TC-017164) - Declared stand-in: test_data_meta/TD-TC-017164.step1.return.meta.json lists AccountNumber = '5560881136873969' as awaiting_client_value. The validator reported D-06 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5560881136873969'.

| Test case | Step | Rule | Where (test data file / field) | Value | Expected / fix |
|---|---|---|---|---|---|
| [TC-016817](../../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L1) (BR14_TS1_TC1) | 1 | `KB_DECLARED_STAND_IN` | [TD-TC-016817.step1.purchase.json](../../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016817.step1.purchase.json#L14) | `5568560259207989` | Client to supply the value; recalculate the segment length when it is filled in. |
| [TC-016817](../../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L1) (BR14_TS1_TC1) | 2 | `KB_DECLARED_STAND_IN` | [TD-TC-016817.step2.reversal.json](../../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016817.step2.reversal.json#L14) | `5568560259207989` | Client to supply the value; recalculate the segment length when it is filled in. |
| [TC-017336](../../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L468) (BR14_TS18_TC1) | 1 | `KB_DECLARED_STAND_IN` | [TD-TC-017336.json](../../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017336.json#L14) | `5569008859500634` | Client to supply the value; recalculate the segment length when it is filled in. |
| [TC-017050](../../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L201) (BR14_TS7_TC21) | 1 | `KB_DECLARED_STAND_IN` | [TD-TC-017050.step1.auth-only.json](../../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017050.step1.auth-only.json#L14) | `5568872320821429` | Client to supply the value; recalculate the segment length when it is filled in. |
| [TC-017050](../../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L201) (BR14_TS7_TC21) | 2 | `KB_DECLARED_STAND_IN` | [TD-TC-017050.step2.completion.json](../../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017050.step2.completion.json#L14) | `5568872320821429` | Client to supply the value; recalculate the segment length when it is filled in. |
| [TC-016844](../../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L22) (BR14_TS1_TC22) | 2 | `KB_DECLARED_STAND_IN` | [TD-TC-016844.step2.split-tender.json](../../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016844.step2.split-tender.json#L14) | `5533053771255365` | Client to supply the value; recalculate the segment length when it is filled in. |
| [TC-016844](../../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L22) (BR14_TS1_TC22) | 2 | `KB_DECLARED_STAND_IN` | [TD-TC-016844.step2.split-tender.json](../../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016844.step2.split-tender.json#L14) | `5533053771255365` | Client to supply the value; recalculate the segment length when it is filled in. |
| [TC-017142](../../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L288) (BR14_TS12_TC5) | 1 | `KB_DECLARED_STAND_IN` | [TD-TC-017142.step1.moto-auth-only.json](../../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017142.step1.moto-auth-only.json#L14) | `5560921577048521` | Client to supply the value; recalculate the segment length when it is filled in. |
| [TC-017164](../../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L309) (BR14_TS13_TC7) | 1 | `KB_DECLARED_STAND_IN` | [TD-TC-017164.step1.return.json](../../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017164.step1.return.json#L14) | `5560881136873969` | Client to supply the value; recalculate the segment length when it is filled in. |
| [TC-016873](../../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L46) (BR14_TS2_TC11) | 1 | `KB_DECLARED_STAND_IN` | [TD-TC-016873.step1.purchase.json](../../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016873.step1.purchase.json#L14) | `5562780352032896` | Client to supply the value; recalculate the segment length when it is filled in. |
| [TC-016873](../../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L46) (BR14_TS2_TC11) | 2 | `KB_DECLARED_STAND_IN` | [TD-TC-016873.step2.reversal.json](../../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016873.step2.reversal.json#L14) | `5562780352032896` | Client to supply the value; recalculate the segment length when it is filled in. |
| [TC-017071](../../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L221) (BR14_TS8_TC17) | 1 | `KB_DECLARED_STAND_IN` | [TD-TC-017071.step1.auth-only.json](../../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017071.step1.auth-only.json#L14) | `5568881471011276` | Client to supply the value; recalculate the segment length when it is filled in. |
| … | | 9 more in the sheet (Findings, filter on I-12) | | | |

Scenarios: BR14_TS1 (7), BR14_TS2 (5), BR14_TS7 (3), BR14_TS8 (2), BR14_TS12 (2), BR14_TS18 (1), BR14_TS13 (1)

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

- `X_NEG_RANDOM_TERMINAL` (TC-016833) - Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule.

| Test case | Step | Rule | Where (test data file / field) | Value | Expected / fix |
|---|---|---|---|---|---|
| [TC-016833](../../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L13) (BR14_TS1_TC13) | 2 | `X_NEG_RANDOM_TERMINAL` | [TD-TC-016833.step2.reversal.json](../../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016833.step2.reversal.json#L9) | `JX41894821002` | Use a second real terminal of the same merchant. |

Scenarios: BR14_TS1 (1)

**How to check by hand:** Read the follow-on step's Terminal Identifier: method deliberate_violation_missing_carry, a generated value.

**Fix:** Use a second real terminal of the same merchant so the decline proves the same-device rule.

### 7.2 S-02 - Totals: Authorization Only (AO) bucket after the flow

**2 test cases, 2 findings, 2 test data files** - kind: To confirm with BUYPASS / SME

Rules: `TOTALS_AO_BUCKET` (2).

ATL105:

- Section 9.2 Local Totals, PDF p.72 (printed 9-8): "The grand total includes all transactions except the non-financial transactions grouped in the following categories: • AO—Authorization only"
- Section 12.6 Totals Data Segment, PDF p.237 (printed 12-20): "Field Nos. 15–17 are sent up to a maximum of 18 times—once for each of the following card types—in the order shown and only when data occurs for a card type."

What is wrong (one example per kind of problem):

- `TOTALS_AO_BUCKET` (TC-017050) - Section 12.6 lists Preauthorization (AO) as bucket 4, and the grand total leaves the AO bucket out. This flow has an approved Authorization Only, but only the CC bucket is sent. ATL105 says cancellations subtract from the AO bucket; it does not say whether a completed authorization stays in it.

| Test case | Step | Rule | Where (test data file / field) | Value | Expected / fix |
|---|---|---|---|---|---|
| [TC-017050](../../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L201) (BR14_TS7_TC21) | 3 | `TOTALS_AO_BUCKET` | [TD-TC-017050.step3.totals.json](../../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017050.step3.totals.json) | `CC  ` | Confirm with BUYPASS whether the AO bucket is sent after the authorization is completed. |
| [TC-017071](../../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L221) (BR14_TS8_TC17) | 3 | `TOTALS_AO_BUCKET` | [TD-TC-017071.step3.totals.json](../../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017071.step3.totals.json) | `CC  ` | Confirm with BUYPASS whether the AO bucket is sent after the authorization is completed. |

Scenarios: BR14_TS7 (1), BR14_TS8 (1)

**How to check by hand:** See finding text.

**Fix:** Confirm with BUYPASS.

### 7.3 S-05 - Other points to confirm

**3 test cases, 3 findings, 3 test data files** - kind: To confirm with BUYPASS / SME

Rules: `PARTIAL_APPROVAL_PRECONDITION` (2), `X_MOTO_COMPLETION_CODE` (1).

ATL105:

- Section 10.1.2.1 Partial Approval Transaction, PDF p.84 (printed 10-5): "This information is returned when a Partial Approval Indicator value of 1 is sent in Partial Approval Indicator (Element No. 121)."
- Element 83 Response Code (Chapter 13), PDF p.404 (printed 13-64): "F Approved—Partial approval"
- Element 121 Partial Approval Indicator (Chapter 13), PDF p.440 (printed 13-100): "the network can approve an amount that is less than the amount in the Authorization request"
- Appendix G. Valid Transaction Type Codes, PDF p.545 (printed Appendix G-1): "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion"
- Element 5 Approval Number (Chapter 13), PDF p.368 (printed 13-28): "If it is included in a Purchase Request, then the Purchase Request is considered preauthorized, and BUYPASS does not go out for authorization."

What is wrong (one example per kind of problem):

- `PARTIAL_APPROVAL_PRECONDITION` (TC-016844) - Step 1 expects Response Code F (partial approval). BUYPASS returns F only when Partial Approval Indicator 1 is sent and the network approves less than the $15.00 requested, so the test needs a card whose available balance is below $15.00.
- `X_MOTO_COMPLETION_CODE` (TC-017142) - Step 2 completes the Mail/Phone Authorization Only (Transaction Type B) of step 1 with Prompt Code '6020' (Transaction Type 6 = Mail/Phone Purchase) and the Approval Number. Appendix G names a completion code only for POS (0 = point-of-sale purchase/preauthorized completion) and customer-activated (4) purchases; Element 5 says a Purchase Request carrying an Approval Number is preauthorized. ATL105 does not say which Transaction Type completes a Mail/Phone Authorization Only.

| Test case | Step | Rule | Where (test data file / field) | Value | Expected / fix |
|---|---|---|---|---|---|
| [TC-016844](../../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L22) (BR14_TS1_TC22) | 1 | `PARTIAL_APPROVAL_PRECONDITION` | test case step 1 expected Response Code | `F` | Client to supply a partial-approval test card or simulator trigger (the test case is already 'needs_client_input'). |
| [TC-017142](../../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L288) (BR14_TS12_TC5) | 2 | `X_MOTO_COMPLETION_CODE` | [TD-TC-017142.step2.completion.json](../../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017142.step2.completion.json#L10) | `6020` | Confirm with BUYPASS whether a Mail/Phone Authorization Only is completed with Transaction Type 6 or 0. |
| [TC-016884](../../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L56) (BR14_TS2_TC21) | 1 | `PARTIAL_APPROVAL_PRECONDITION` | test case step 1 expected Response Code | `F` | Client to supply a partial-approval test card or simulator trigger (the test case is already 'needs_client_input'). |

Scenarios: BR14_TS1 (1), BR14_TS2 (1), BR14_TS12 (1)

**How to check by hand:** See finding text.

**Fix:** Confirm with BUYPASS / SME.

### 7.4 S-06 - Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts

**1 test case, 1 finding, 1 test data file** - kind: To confirm with BUYPASS / SME

Rules: `TOTALS_NEGATIVE_NET` (1).

ATL105:

- Section 9.2 Local Totals, PDF p.72 (printed 9-8): "A Merchandise Return increases the count and decreases the dollar amount for the corresponding category as well as the grand total."
- Element 15 Card Type Total Amount (Chapter 13), PDF p.374 (printed 13-34): "Fixed length of eight digits with two assumed decimal places"

What is wrong (one example per kind of problem):

- `TOTALS_NEGATIVE_NET` (TC-017164) - Section 9.2: a Merchandise Return increases the count and decreases the dollar amount, so the card bucket nets to count 00001 and amount -$15.00. Card Type Total Amount (Element 15) is a fixed-length unsigned 8-digit amount and ATL105 does not say how a negative net amount is sent; the file sends 00000000.

| Test case | Step | Rule | Where (test data file / field) | Value | Expected / fix |
|---|---|---|---|---|---|
| [TC-017164](../../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L309) (BR14_TS13_TC7) | 2 | `TOTALS_NEGATIVE_NET` | [TD-TC-017164.step2.totals.json](../../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017164.step2.totals.json) | `count 00001, amount 00000000, grand total 00000000` | Confirm with BUYPASS how a negative net amount is reported in the Totals Request. |

Scenarios: BR14_TS13 (1)

**How to check by hand:** Open the Totals Request file: count 00001 is right (a return increases the count), the amount nets to minus the return amount, and the file sends 00000000.

**Fix:** Confirm with BUYPASS how a negative net amount is reported in the Totals Request.

## 8. Negative tests - intended violations (correct)

4 negative test cases break their rule as designed (4 findings). They are not defects; check that each test breaks only that rule.

| Rule | Findings | Example |
|---|---:|---|
| `LINK_SEQUENCENUMBER` | 2 | TC-016873 step 2: Step 2: same sequence number as the original - check failed - Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined |
| `FIELD_EMPTY` | 1 | TC-017336 step 1: Partial Approval Indicator is empty - Required field Partial Approval Indicator omitted |
| `LINK_TERMINALIDENTIFIER` | 1 | TC-016833 step 2: Step 2: same terminal as the original - check failed - Single rule broken: Purchase/Capture -> Purchase Reversal with Terminal Identifier not matching the original -> declined |

## 9. AI validator rules that did not apply to this run (value checked - correct)

| Rule | Findings | Test cases | Why the value is correct |
|---|---:|---:|---|
| `FIELD_12` | 3 | 3 | This step completes the Authorization Only of step 1 (preauthorized Purchase/Capture). Credit completions send Account Number = YYMM (Section 10.1.8.2), which is what the file has; the AI rule treated the step as a new purchase. |

Replaced by the extended checks for this run: `SAME_REQUEST_AS_OTHER_TC` (compared only Segment 100 and Tables 005/031, so test cases with extra segments looked identical) and `EXTRA_SEGMENTS` (the trained validator did not read segments 101-153; section 2 point 2 now checks them).

Run-wide checks (all 476 test cases of the run were validated so that these checks see every test case): 10 single-step test cases send the same request as an earlier test case (all segments compared); 489 new transactions checked for a unique Sequence Number per terminal, 0 duplicate(s).

## 10. Result per scenario

| Scenario | Name | Context | Test cases | FAIL | BLOCKED | REVIEW | PASS | DEVICE | Main defects |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| BR14_TS1 | Purchase/Capture – Magnetic Stripe | GENERAL | 3 | 3 | 0 | 0 | 0 | 0 | D-13 (4), D-16 (2), D-07 (1) |
| BR14_TS2 | Purchase/Capture – Contactless Magnetic Stripe | GENERAL | 2 | 2 | 0 | 0 | 0 | 0 | D-13 (3), D-16 (1), D-07 (1) |
| BR14_TS7 | Authorization Only – Magnetic Stripe | GENERAL | 2 | 2 | 0 | 0 | 0 | 0 | D-13 (2), D-01 (2), D-11 (1) |
| BR14_TS8 | Authorization Only – Contactless Magnetic Stripe | GENERAL | 1 | 1 | 0 | 0 | 0 | 0 | D-13 (1), D-01 (1) |
| BR14_TS12 | Mail/Phone Authorization Only – Manual / Keyed | CARD_NOT_PRESENT-2100 | 1 | 0 | 1 | 0 | 0 | 0 | - |
| BR14_TS13 | Merchandise Return – Magnetic Stripe | GENERAL | 1 | 1 | 0 | 0 | 0 | 0 | D-13 (1) |
| BR14_TS18 | Balance Inquiry – Magnetic Stripe | GENERAL | 1 | 1 | 0 | 0 | 0 | 0 | D-13 (1), D-09 (1) |

## 11. ATL105 references used

| Reference | Section | PDF p. | Printed | Text (verified on the page) |
|---|---|---:|---|---|
| APPD-41 | Appendix D. Valid State Codes | 515 | Appendix D-2 | Oregon OR 41 |
| APPE-020 | Appendix E. Valid Card Type Codes | 521 | Appendix E-4 | 020 Credit Credit |
| APPG-0 | Appendix G. Valid Transaction Type Codes | 545 | Appendix G-1 | 0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion |
| APPG-3 | Appendix G. Valid Transaction Type Codes | 545 | Appendix G-1 | 3 POS Authorization Only Point-of-sale authorization only (no draft capture) |
| APPG-6 | Appendix G. Valid Transaction Type Codes | 545 | Appendix G-1 | 6 Mail/Phone Purchase Mail/Telephone order |
| APPG-7 | Appendix G. Valid Transaction Type Codes | 546 | Appendix G-2 | 7 Merchandise return Merchandise return/refund |
| APPG-8 | Appendix G. Valid Transaction Type Codes | 546 | Appendix G-2 | 8 Purchase reversal Purchase reversal/void |
| APPG-B | Appendix G. Valid Transaction Type Codes | 546 | Appendix G-2 | B Mail/Phone Authorization Only Mail/Telephone authorization only |
| APPG-E | Appendix G. Valid Transaction Type Codes | 546 | Appendix G-2 | E Balance Inquiry Balance Inquiry—Credit, EBT cash benefits and stored value card |
| APPI-005 | Appendix I. Variable Information Data Layouts - Point-of-Service Entry Mode Information (Table 005) | 555 | Appendix I-6 | Point-of-Service Entry Mode Information |
| APPI-031 | Appendix I. Variable Information Data Layouts - Point-of-Service Terminal Capability Codes (Table 031) | 569 | Appendix I-20 | Terminal Capability values must be populated for all transactions |
| APPI-031-12 | Appendix I. Variable Information Data Layouts - Point-of-Service Terminal Capability Codes (Table 031) | 569 | Appendix I-20 | 12 = Hybrid Integrated Circuit Card Reader (Contact Chip & Contactless Chip) Capabilities |
| APPJ-01 | Appendix J. Valid Point-of-Service Entry Mode Codes | 638 | Appendix J-1 | 01 Manual/keyed |
| APPJ-02 | Appendix J. Valid Point-of-Service Entry Mode Codes | 638 | Appendix J-1 | 02 Magnetic stripe read with partial track data |
| APPJ-90 | Appendix J. Valid Point-of-Service Entry Mode Codes | 638 | Appendix J-1 | 90 Magnetic stripe read with full track data |
| APPJ-91 | Appendix J. Valid Point-of-Service Entry Mode Codes | 638 | Appendix J-1 | 91 Full contactless magnetic stripe read with track data |
| APPJ-PERSIST | Appendix J. Valid Point-of-Service Entry Mode Codes | 638 | Appendix J-1 | These transactions will use the same PAN Entry Mode code as their corresponding original Purchase or Authorization transaction |
| APPJ-PIN1 | Appendix J. Valid Point-of-Service Entry Mode Codes | 639 | Appendix J-2 | 1 PIN entry capability (including both EMV Contact and Contactless) |
| EL102 | Element 102 Terminal Identifier (Chapter 13) | 417 | 13-77 | The Terminal Identifier must be assigned by and set up at BUYPASS. |
| EL102-STATE | Element 102 Terminal Identifier (Chapter 13) | 417 | 13-77 | State Code (Pos. Nos. 3–4) Any valid 2-character State Code (ANSI® Code). |
| EL105 | Element 105 Totals Date (Chapter 13) | 419 | 13-79 | Fixed length of six digits |
| EL111 | Element 111 Variable Information Indicator (Chapter 13) | 422 | 13-82 | Fixed length of 3 alphanumeric characters |
| EL12 | Element 12 Card Discretionary Block Data (Chapter 13) | 372 | 13-32 | For a card whose number has been manually entered, the expiration date is in MMYY format |
| EL12-MAX | Element 12 Card Discretionary Block Data (Chapter 13) | 371 | 13-31 | Account Number and Card Discretionary Block Data combined do not exceed 76 characters for Track 1 or 37 characters for Track 2. |
| EL12-TRACK2 | Element 12 Card Discretionary Block Data (Chapter 13) | 371 | 13-31 | Account Number is considered the data before the = character, and Card Discretionary Block Data is considered the data after the = character. |
| EL121 | Element 121 Partial Approval Indicator (Chapter 13) | 440 | 13-100 | This value indicates that the Merchant supports credit/debit/fleet Partial Approval transactions. |
| EL121-LESS | Element 121 Partial Approval Indicator (Chapter 13) | 440 | 13-100 | the network can approve an amount that is less than the amount in the Authorization request |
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
| EL83-F | Element 83 Response Code (Chapter 13) | 404 | 13-64 | F Approved—Partial approval |
| EL83-N | Element 83 Response Code (Chapter 13) | 404 | 13-64 | N Approved—Totals with Proprietary Host Discount data pending |
| EL83-W | Element 83 Response Code (Chapter 13) | 405 | 13-65 | W Approved—Totals with Proprietary Custom Receipt Text pending |
| EL84 | Element 84 Segment Length (Chapter 13) | 406 | 13-66 | This figure is calculated using the lengths of all data elements in the segment plus all Field Separators/Product Data Field Delimiters related to those elements. |
| EL86-FMT | Element 86 Sequence Number (Chapter 13) | 409 | 13-69 | Valid Codes/Values: 000001–999999 |
| EL86-PREAUTH | Element 86 Sequence Number (Chapter 13) | 409 | 13-69 | In the case of a preauthorized transaction, the Sequence Number in the Purchase/Capture is the same Sequence Number as in the transaction’s Authorization Only request. |
| EL86-REV | Element 86 Sequence Number (Chapter 13) | 409 | 13-69 | In the case of a purchase reversal/void or time-out reversal transaction, the Sequence Number must be the same as in the original transaction request. |
| EL96 | Element 96 Software Version (Chapter 13) | 414 | 13-74 | Fixed length of eight alphanumeric characters |
| S10.1.1.2-FOLLOW | Section 10.1.1.2 Track Support | 81 | 10-2 | All follow-up transactions should use truncated Track 2 or truncated Track 2 facsimile. |
| S10.1.1.3 | Section 10.1.1.3 Manual Entry | 81 | 10-2 | If unable to read the magnetic strip after three attempts, the device should prompt for manual entry of the Account Number and Expiration Date (Format: MMYY). |
| S10.1.2.1-F | Section 10.1.2.1 Partial Approval Transaction | 84 | 10-5 | This information is returned when a Partial Approval Indicator value of 1 is sent in Partial Approval Indicator (Element No. 121). |
| S10.1.2.1-REMAIN | Section 10.1.2.1 Partial Approval Transaction | 84 | 10-5 | Approved Amount (Element No. 6) contains the approved partial amount, and the POS device must prompt for payment of the remaining balance due on the sale. |
| S10.1.2.1-SEQ | Section 10.1.2.1 Partial Approval Transaction | 84 | 10-5 | The Sequence Number must be the Sequence Number contained in the original transaction request. |
| S10.1.6.1.3 | Section 10.1.6.1.3 Split Tender Processing (part of 10.1.6 Healthcare Auto-Substantiation Service) | 87 | 10-8 | A Split Tender transaction results when a Partial Approval is returned to the POS in the transaction response. |
| S10.1.8.2 | Section 10.1.8.2 Track Support Requirements | 94 | 10-15 | The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date (Storage format – YYMM). |
| S11.1-DS1 | Section 11.1 Financial Transactions (Data Section No. 1) | 167 | 11-4 | All Financial Transaction Requests contain Element Nos. 55 and 63. |
| S11.4-TOTALS | Section 11.4.1.1 Totals Request | 178 | 11-15 | Note: Totals Request messages do not contain Data Section No. 2 [Standard Message Data Segment (Data Segment No. 100)]. |
| S12.1-FS | Section 12.1 Standard Message Data Segment | 223 | 12-6 | When a field is not populated, still send the Field Separator. |
| S12.1-LEN | Section 12.1 Standard Message Data Segment | 223 | 12-6 | Identifies the data segment's length, including Segment Type's length and Field Separators. |
| S12.1-TYPE | Section 12.1 Standard Message Data Segment | 223 | 12-6 | Fixed value: 100 |
| S12.10-FS | Section 12.10 Variable Information Data Segment | 246 | 12-29 | A Field Separator follows the final Variable Information Section. |
| S12.10-LEN | Section 12.10 Variable Information Data Segment | 246 | 12-29 | Identifies the length of Variable Information (Element No. 113). |
| S12.10-TYPE | Section 12.10 Variable Information Data Segment | 246 | 12-29 | Fixed value: 111 |
| S12.6-CAT | Section 12.6 Totals Data Segment | 237 | 12-20 | Field Nos. 15–17 are sent up to a maximum of 18 times—once for each of the following card types—in the order shown and only when data occurs for a card type. |
| S12.6-FS | Section 12.6 Totals Data Segment | 235 | 12-18 | Field Nos. 1–14 are separated by Field Separators, with a Field Separator following Field No. 14. |
| S12.6-NOFS | Section 12.6 Totals Data Segment | 235 | 12-18 | Field Nos. 15–17 are not separated by Field Separators. |
| S12.6-PROMPT | Section 12.6 Totals Data Segment | 235 | 12-18 | Identifies the format type for the requested totals. Fixed value: 990 |
| S12.6-TYPE | Section 12.6 Totals Data Segment | 235 | 12-18 | Identifies the type of data segment being formatted. Fixed value: 105 |
| S2.3.1-DEVICE | Section 2.3.1 Time-out by Customer's Host/Controller/POS System | 40 | 2-5 | A TOR must be sent from the same device as the original financial transaction request that resulted in the TOR. |
| S2.3.1-MATCH | Section 2.3.1 Time-out by Customer's Host/Controller/POS System | 40 | 2-5 | The Sequence Number, Account Number, and dollar amount—assigned by the customer's host/controller/POS system—are the elements used to match a request with its respective response. |
| S2.3.1-SEQ | Section 2.3.1 Time-out by Customer's Host/Controller/POS System | 40 | 2-5 | Each time any financial transaction request is forwarded to BUYPASS, the financial transaction should be assigned a new Sequence Number |
| S9.2-GT | Section 9.2 Local Totals | 72 | 9-8 | The grand total includes all transactions except the non-financial transactions grouped in the following categories: • AO—Authorization only |
| S9.2-PUR | Section 9.2 Local Totals | 72 | 9-8 | A Purchase/Capture increases the count and dollar amount of the corresponding category as well as the grand total. |
| S9.2-RET | Section 9.2 Local Totals | 72 | 9-8 | A Merchandise Return increases the count and decreases the dollar amount for the corresponding category as well as the grand total. |
| S9.2-REV | Section 9.2 Local Totals | 72 | 9-8 | A Reversal decreases the count and dollar amount of the corresponding category as well as the grand total. |

Regenerate: `python knowledge_base/atl105_kb.py validate-run --run C:\Users\F5QGZOJ\Downloads\65_BR_dump_27_11\moneris_canada_credit --out "C:\Users\F5QGZOJ\OneDrive - Fiserv Corp\Desktop\TestAISol\core-auth-ai-validation-framework\regression-artifact-validator\65_BR_dump_27_11_output\moneris_canada_credit" --label 65BR-27-11 --compare-to mastercard_Credit_27_11_24:main:20261127-171107-62a3bc`.

