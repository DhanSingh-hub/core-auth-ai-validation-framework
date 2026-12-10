# ATL105 validation of 17 test cases of the run and their 26 test data files

**Run:** [mastercard_fleet](../../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/) (MasterCard Credit run of 27 Nov 2026), build `atl105-full-generated-fa81c8f742`  
**Specification:** BUYPASS Platform ATL105 Message Format Specifications, release 2026-4 (October 09, 2026). The attached PDF (`BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-4 (1).pdf`) is byte-identical (SHA-256) to the 2026-4 PDF whose text the validator reads, so every page number below can be opened in that PDF.  
**PDF p.** = page number in the PDF viewer; **printed** = page number in the ATL105 page footer.

ATL105 result of each test case, every segment and field: [TC-013508](TC-013508.md), [TC-013542](TC-013542.md), [TC-013361](TC-013361.md), [TC-013881](TC-013881.md), [TC-013882](TC-013882.md), [TC-013902](TC-013902.md), [TC-013903](TC-013903.md), [TC-013643](TC-013643.md), [TC-013659](TC-013659.md), [TC-013460](TC-013460.md), [TC-013349](TC-013349.md), [TC-013377](TC-013377.md), [TC-013461](TC-013461.md), [TC-013595](TC-013595.md), [TC-013890](TC-013890.md), [TC-013378](TC-013378.md), [TC-013745](TC-013745.md). Detailed step-by-step guides for 5 test cases: [TC-013508](../Manual%20Validation/TC-013508-Manual-Validation.md), [TC-013542](../Manual%20Validation/TC-013542-Manual-Validation.md), [TC-013361](../Manual%20Validation/TC-013361-Manual-Validation.md), [TC-013881](../Manual%20Validation/TC-013881-Manual-Validation.md), [TC-013882](../Manual%20Validation/TC-013882-Manual-Validation.md).

## 1. Result at a glance

| Result | Test cases | Meaning |
|---|---:|---|
| **FAIL** | 17 | At least one test data or test case defect that must be fixed |
| **BLOCKED** | 0 | No defect, but a client value or a run-time value is still missing |
| **REVIEW** | 0 | No defect; a citation must be corrected or a point confirmed with BUYPASS |
| **PASS** | 0 | Nothing found |
| **DEVICE** | 0 | Device-only test: no message to BUYPASS; only its ATL105 citations could be checked |
| Total | 17 | 17 send a message to BUYPASS (26 test data files); 0 are device-only or have no test data |

Findings by kind (a test case can have several):

| Kind | Findings | Test cases | Effect on the result |
|---|---:|---:|---|
| Test data defect | 38 | 17 | FAIL |
| Test case defect | 2 | 2 | FAIL |
| Test case issue to correct | 2 | 2 | REVIEW |
| Citation issue | 18 | 7 | REVIEW |
| Awaiting client input / run-time value | 42 | 16 | BLOCKED |
| To confirm with BUYPASS / SME | 8 | 6 | REVIEW |
| Intended violation of a negative test (correct) | 9 | 7 | none |
| Information | 7 | 7 | none |

Data segments in the test data: 100 (22 files), 101 (22 files), 102 (22 files), 105 (4 files), 111 (22 files), 130 (10 files).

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

- `TOTALS_FLOW_MISMATCH` (TC-013643) - Section 9.2 counts each approved transaction into its card bucket: step 1 auth only $15.00: Authorization Only - AO bucket, not in the grand total; step 2 completion $15.00: count +1, amount +$15.00. Card Type Total Amount should be 00001500 ($15.00), the file has 00000000; Grand Total should be 00001500, the file has 00000000.

| Test case | Step | Rule | Where (test data file / field) | Value | Expected / fix |
|---|---|---|---|---|---|
| [TC-013643](../../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L269) (BR4_TS9_TC14) | 3 | `TOTALS_FLOW_MISMATCH` | [TD-TC-013643.step3.totals.json](../../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013643.step3.totals.json) | `count 00001, amount 00000000, grand total 00000000` | Count 00001, amount 00001500, grand total 00001500 |
| [TC-013659](../../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L285) (BR4_TS10_TC12) | 3 | `TOTALS_FLOW_MISMATCH` | [TD-TC-013659.step3.totals.json](../../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013659.step3.totals.json) | `count 00001, amount 00000000, grand total 00000000` | Count 00001, amount 00001500, grand total 00001500 |

Scenarios: BR4_TS9 (1), BR4_TS10 (1)

**How to check by hand:** Open the Totals Request file, read CardLabel / CardTypeTotalCount / CardTypeTotalAmount / GrandTotal and recompute them from the earlier steps of the same test case (Section 9.2).

**Fix:** Compute the totals from the approved steps of the flow; an Authorization Only goes to the AO bucket and is left out of the grand total; a bucket with net count 0 is not sent; count and amount must agree.

### 3.2 D-09 - A negative test breaks more than the one rule it is meant to break

**8 test cases, 14 findings, 11 test data files** - kind: Test data defect

Rules: `FIELD_78` (11), `TABLE_030_MISSING` (1), `COF_INDICATORS_MISSING` (1), `TABLE_005` (1).

ATL105:

- Element 78 Prompt Code (Chapter 13), PDF p.400 (printed 13-60): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)."
- Appendix G. Valid Transaction Type Codes, PDF p.545 (printed Appendix G-1): "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion"
- Appendix E. Valid Card Type Codes, PDF p.521 (printed Appendix E-4): "020 Credit Credit"
- Appendix I. Variable Information Data Layouts - POS Condition Code (Table 030), PDF p.568 (printed Appendix I-19): "Required for all EMV transactions, all internet based transactions (Ex: Mobile Commerce, ecommerce and In App), and all Credential on File transactions."
- Appendix I. Variable Information Data Layouts - POS Additional Information (Table 032), Sub Table 08, PDF p.575 (printed Appendix I-26): "It is merchant’s responsibility to send the indicator as Initial (“I”) or Subsequent Credential on File (“C”) from the terminal for all COF transactions (Authorization, Completion, Cancellation, Reversal etc.)."
- Appendix I. Variable Information Data Layouts - Merchant Supplementary Data (Table 049), Sub Table 02, PDF p.589 (printed Appendix I-40): "This field is required for all subsequent Credential on File transactions."
- Section 10.13.2.4.2 Stored Credential Use Cases, PDF p.144 (printed 10-65): "Table ID 56 (Stored Credentials Transaction Additional Data), Sub Table ID 09 (MIT/CIT category and subcategory data) used to indicate category and subcategory data for Cardholder initiated transaction (CIT) and Merchant initiated transactions (MIT) for MasterCard card type."
- Appendix J. Valid Point-of-Service Entry Mode Codes, PDF p.638 (printed Appendix J-1): "10 Credential on file"
- Appendix I. Variable Information Data Layouts - Point-of-Service Entry Mode Information (Table 005), PDF p.555 (printed Appendix I-6): "Point-of-Service Entry Mode Information"
- Appendix J. Valid Point-of-Service Entry Mode Codes, PDF p.638 (printed Appendix J-1): "02 Magnetic stripe read with partial track data"

What is wrong (one example per kind of problem):

- `FIELD_78` (TC-013508) - '0080' has Card Type '080', not 020 (Credit).
- `TABLE_030_MISSING` (TC-013881) - This step is a Credential on File transaction. Table 030 identifies the device class, presentation data, security condition and terminal type, and ATL105 requires it for all EMV and all Credential on File transactions.
- `COF_INDICATORS_MISSING` (TC-013881) - Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 032 sub-table 08 = 'C' (Credential on File); Table 049 sub-table 02 (Transaction Initiation Indicator 'C' or 'M'); Table 056 sub-table 09 (MasterCard MIT/CIT category).
- `TABLE_005` (TC-013882) - '021' has entry mode '02', which does not fit the MAGSTRIPE scenario (expected 90).

| Test case | Step | Rule | Where (test data file / field) | Value | Expected / fix |
|---|---|---|---|---|---|
| [TC-013508](../../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L149) (BR4_TS5_TC10) | 1 | `FIELD_78` | [TD-TC-013508.step1.purchase.json](../../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013508.step1.purchase.json#L10) | `0080` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '080' = see Appendix E. |
| [TC-013881](../../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L505) (BR4_TS7_TC1) | 1 | `TABLE_030_MISSING` | [TD-TC-013881.json](../../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013881.json) | `tables sent: 005, 031` | Add Table 030 (10 digits, values from Appendix Q) for the certified terminal. |
| [TC-013881](../../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L505) (BR4_TS7_TC1) | 1 | `COF_INDICATORS_MISSING` | [TD-TC-013881.json](../../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013881.json) | `tables sent: 005, 031` | Add Table 032 sub-table 08 = 'C' (Credential on File); Table 049 sub-table 02 (Transaction Initiation Indicator 'C' or 'M'); Table 056 sub-table 09 (MasterCard MIT/CIT category). |
| [TC-013882](../../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L506) (BR4_TS11_TC1) | 1 | `TABLE_005` | TD-TC-013882.json -> Variable Information Data Segment -> VariableInformationSection[0] | `021` | 021 |
| [TC-013508](../../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L149) (BR4_TS5_TC10) | 2 | `FIELD_78` | [TD-TC-013508.step2.reversal.json](../../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013508.step2.reversal.json#L10) | `8080` | A value that meets: Transaction Type '8' = Purchase reversal; Card Type '080' = see Appendix E. |
| [TC-013542](../../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L178) (BR4_TS6_TC9) | 1 | `FIELD_78` | [TD-TC-013542.step1.purchase.json](../../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013542.step1.purchase.json#L10) | `0080` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '080' = see Appendix E. |
| [TC-013542](../../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L178) (BR4_TS6_TC9) | 2 | `FIELD_78` | [TD-TC-013542.step2.reversal.json](../../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013542.step2.reversal.json#L10) | `8080` | A value that meets: Transaction Type '8' = Purchase reversal; Card Type '080' = see Appendix E. |
| [TC-013361](../../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L13) (BR4_TS1_TC18) | 1 | `FIELD_78` | [TD-TC-013361.step1.purchase.json](../../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013361.step1.purchase.json#L10) | `0080` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '080' = see Appendix E. |
| [TC-013361](../../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L13) (BR4_TS1_TC18) | 2 | `FIELD_78` | [TD-TC-013361.step2.reversal.json](../../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013361.step2.reversal.json#L10) | `8080` | A value that meets: Transaction Type '8' = Purchase reversal; Card Type '080' = see Appendix E. |
| [TC-013881](../../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L505) (BR4_TS7_TC1) | 1 | `FIELD_78` | [TD-TC-013881.json](../../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013881.json#L10) | `0080` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '080' = see Appendix E. |
| [TC-013882](../../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L506) (BR4_TS11_TC1) | 1 | `FIELD_78` | [TD-TC-013882.json](../../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013882.json#L10) | `3080` | A value that meets: Transaction Type '3' = POS Authorization Only; Card Type '080' = see Appendix E. |
| [TC-013902](../../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L521) (BR4_TS1_TC2) | 1 | `FIELD_78` | [TD-TC-013902.json](../../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013902.json#L10) | `0080` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '080' = see Appendix E. |
| … | | 2 more in the sheet (Findings, filter on D-09) | | | |

Scenarios: BR4_TS1 (3), BR4_TS7 (3), BR4_TS5 (2), BR4_TS6 (2), BR4_TS11 (2), BR4_TS18 (1), BR4_TS3 (1)

**How to check by hand:** Compare the failing field with the field the test case deliberately changes (flags DELIBERATE_CONSTRAINT_VIOLATION / method deliberate_violation_*).

**Fix:** Keep every other field valid so the decline can only come from the rule under test.

### 3.3 D-11 - Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)

**9 test cases, 17 findings, 15 test data files** - kind: Test data defect

Rules: `FIELD_78` (11), `FIELD_105_13` (4), `FIELD_EMPTY` (1), `COF_INDICATORS_MISSING` (1).

ATL105:

- Element 78 Prompt Code (Chapter 13), PDF p.400 (printed 13-60): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)."
- Appendix G. Valid Transaction Type Codes, PDF p.545 (printed Appendix G-1): "3 POS Authorization Only Point-of-sale authorization only (no draft capture)"
- Appendix E. Valid Card Type Codes, PDF p.521 (printed Appendix E-4): "020 Credit Credit"
- Element 13 Card Label (Chapter 13), PDF p.372 (printed 13-32): "Fixed length of four alphanumeric characters; left-aligned and space-filled"
- Section 12.6 Totals Data Segment, PDF p.237 (printed 12-20): "Field Nos. 15–17 are sent up to a maximum of 18 times—once for each of the following card types—in the order shown and only when data occurs for a card type."
- Section 10.1.2.2 Authorization Only Reversal Transaction, PDF p.85 (printed 10-6): "Element No. 5 (Approval Number)—present in the original transaction—must be present and identical in the Authorization Only Reversal transaction."
- Element 5 Approval Number (Chapter 13), PDF p.368 (printed 13-28): "Fixed length of six alphanumeric characters; space-filled"
- Appendix I. Variable Information Data Layouts - POS Additional Information (Table 032), Sub Table 08, PDF p.575 (printed Appendix I-26): "It is merchant’s responsibility to send the indicator as Initial (“I”) or Subsequent Credential on File (“C”) from the terminal for all COF transactions (Authorization, Completion, Cancellation, Reversal etc.)."
- Appendix I. Variable Information Data Layouts - Merchant Supplementary Data (Table 049), Sub Table 02, PDF p.589 (printed Appendix I-40): "This field is required for all subsequent Credential on File transactions."
- Section 10.13.2.4.2 Stored Credential Use Cases, PDF p.144 (printed 10-65): "Table ID 56 (Stored Credentials Transaction Additional Data), Sub Table ID 09 (MIT/CIT category and subcategory data) used to indicate category and subcategory data for Cardholder initiated transaction (CIT) and Merchant initiated transactions (MIT) for MasterCard card type."

What is wrong (one example per kind of problem):

- `FIELD_78` (TC-013643) - '3080' has Card Type '080', not 020 (Credit).
- `FIELD_105_13` (TC-013643) - 'FL  ' is not the CC bucket of a MasterCard Credit card.
- `FIELD_EMPTY` (TC-013461) - The field is empty, but the Approval Number is required on a cancellation.
- `COF_INDICATORS_MISSING` (TC-013595) - Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 049 sub-table 02 (Transaction Initiation Indicator 'C' or 'M').

| Test case | Step | Rule | Where (test data file / field) | Value | Expected / fix |
|---|---|---|---|---|---|
| [TC-013643](../../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L269) (BR4_TS9_TC14) | 1 | `FIELD_78` | [TD-TC-013643.step1.auth-only.json](../../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013643.step1.auth-only.json#L10) | `3080` | A value that meets: Transaction Type '3' = POS Authorization Only; Card Type '080' = see Appendix E. |
| [TC-013643](../../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L269) (BR4_TS9_TC14) | 3 | `FIELD_105_13` | [TD-TC-013643.step3.totals.json](../../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013643.step3.totals.json#L20) | `FL  ` | A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket. |
| [TC-013461](../../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L109) (BR4_TS3_TC36) | 1 | `FIELD_EMPTY` | [TD-TC-013461.json](../../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013461.json#L23) | `(empty)` | Populate Approval Number. |
| [TC-013595](../../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L225) (BR4_TS7_TC28) | 1 | `COF_INDICATORS_MISSING` | [TD-TC-013595.json](../../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013595.json) | `tables sent: 005, 031, 030, 032, 049, 056` | Add Table 049 sub-table 02 (Transaction Initiation Indicator 'C' or 'M'). |
| [TC-013643](../../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L269) (BR4_TS9_TC14) | 2 | `FIELD_78` | [TD-TC-013643.step2.completion.json](../../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013643.step2.completion.json#L10) | `0080` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '080' = see Appendix E. |
| [TC-013659](../../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L285) (BR4_TS10_TC12) | 1 | `FIELD_78` | [TD-TC-013659.step1.auth-only.json](../../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013659.step1.auth-only.json#L10) | `3080` | A value that meets: Transaction Type '3' = POS Authorization Only; Card Type '080' = see Appendix E. |
| [TC-013659](../../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L285) (BR4_TS10_TC12) | 2 | `FIELD_78` | [TD-TC-013659.step2.completion.json](../../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013659.step2.completion.json#L10) | `0080` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '080' = see Appendix E. |
| [TC-013659](../../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L285) (BR4_TS10_TC12) | 3 | `FIELD_105_13` | [TD-TC-013659.step3.totals.json](../../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013659.step3.totals.json#L20) | `FL  ` | A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket. |
| [TC-013349](../../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L1) (BR4_TS1_TC6) | 1 | `FIELD_78` | [TD-TC-013349.json](../../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013349.json#L10) | `0080` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '080' = see Appendix E. |
| [TC-013377](../../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L29) (BR4_TS1_TC34) | 1 | `FIELD_78` | [TD-TC-013377.step1.purchase.json](../../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013377.step1.purchase.json#L10) | `0080` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '080' = see Appendix E. |
| [TC-013377](../../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L29) (BR4_TS1_TC34) | 2 | `FIELD_105_13` | [TD-TC-013377.step2.totals.json](../../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013377.step2.totals.json#L20) | `FL  ` | A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket. |
| [TC-013461](../../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L109) (BR4_TS3_TC36) | 1 | `FIELD_78` | [TD-TC-013461.json](../../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013461.json#L10) | `S080` | A value that meets: Transaction Type 'S' = Cancellation; Card Type '080' = see Appendix E. |
| … | | 5 more in the sheet (Findings, filter on D-11) | | | |

Scenarios: BR4_TS1 (4), BR4_TS9 (3), BR4_TS10 (3), BR4_TS3 (2), BR4_TS7 (2), BR4_TS17 (2), BR4_TS178 (1)

**How to check by hand:** Open the field named in the finding and apply the ATL105 rule quoted with it.

**Fix:** Correct the value as stated in the finding.

### 3.4 D-13 - Card read from the chip / stripe, but Card Discretionary Block Data holds only an MMYY expiry instead of the Track 2 data after the '='

**2 test cases, 2 findings, 2 test data files** - kind: Test data defect

Rules: `FIELD_12` (2).

ATL105:

- Element 12 Card Discretionary Block Data (Chapter 13), PDF p.371 (printed 13-31): "Account Number is considered the data before the = character, and Card Discretionary Block Data is considered the data after the = character."
- Element 12 Card Discretionary Block Data (Chapter 13), PDF p.371 (printed 13-31): "Account Number and Card Discretionary Block Data combined do not exceed 76 characters for Track 1 or 37 characters for Track 2."

What is wrong (one example per kind of problem):

- `FIELD_12` (TC-013902) - '0728' does not start with an expiry (YYMM) and a 3-digit service code, as Track 2 data does.

| Test case | Step | Rule | Where (test data file / field) | Value | Expected / fix |
|---|---|---|---|---|---|
| [TC-013902](../../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L521) (BR4_TS1_TC2) | 1 | `FIELD_12` | [TD-TC-013902.json](../../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013902.json#L15) | `0728` | A value that meets: AN, variable length 51. |
| [TC-013903](../../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L522) (BR4_TS18_TC1) | 1 | `FIELD_12` | [TD-TC-013903.json](../../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013903.json#L15) | `0832` | A value that meets: AN, variable length 51. |

Scenarios: BR4_TS1 (1), BR4_TS18 (1)

**How to check by hand:** Open the test data file: Table 005 starts with 05 / 07 / 90 / 91 (card read), but CardDiscretionaryBlockData is 4 digits (MMYY). For a read card it must be the Track 2 data after the '=': expiry YYMM, 3-digit service code, discretionary data.

**Fix:** Send the test card's Track 2 (equivalent) data after the '=' (YYMM + service code 2xx for a chip card + discretionary data), or use a keyed entry mode if only the expiry is known.

### 3.5 D-16 - Follow-on step sends the keyed card's MMYY expiry instead of YYMM

**2 test cases, 2 findings, 2 test data files** - kind: Test data defect

Rules: `FIELD_12` (2).

ATL105:

- Section 10.1.8.2 Track Support Requirements, PDF p.94 (printed 10-15): "The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date (Storage format – YYMM)."
- Section 10.1.1.2 Track Support, PDF p.81 (printed 10-2): "All follow-up transactions should use truncated Track 2 or truncated Track 2 facsimile."

What is wrong (one example per kind of problem):

- `FIELD_12` (TC-013508) - Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '0927' (September 2027). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '2709'; the file repeats '0927', which read as YYMM is month '27' - not a valid month.
- `FIELD_12` (TC-013542) - Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '0130' (January 2030). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '3001'; the file repeats '0130', which read as YYMM is month '30' - not a valid month.

| Test case | Step | Rule | Where (test data file / field) | Value | Expected / fix |
|---|---|---|---|---|---|
| [TC-013508](../../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L149) (BR4_TS5_TC10) | 2 | `FIELD_12` | [TD-TC-013508.step2.reversal.json](../../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013508.step2.reversal.json#L15) | `0927` | A value that meets: Follow-on transaction: expiry as YYMM only (original MMYY 0927 -> 2709). |
| [TC-013542](../../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L178) (BR4_TS6_TC9) | 2 | `FIELD_12` | [TD-TC-013542.step2.reversal.json](../../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013542.step2.reversal.json#L15) | `0130` | A value that meets: Follow-on transaction: expiry as YYMM only (original MMYY 0130 -> 3001). |

Scenarios: BR4_TS5 (1), BR4_TS6 (1)

**How to check by hand:** Open the follow-on step file (reversal, time-out reversal, cancellation, void, completion) and read CardDiscretionaryBlockData: it repeats the original's MMYY expiry (e.g. 0131 = January 2031). A follow-on transaction is formatted from stored card data as Account Number = YYMM (3101).

**Fix:** Send the expiry as YYMM in every follow-on step: swap month and year of the original's MMYY.

### 3.6 D-15 - Positive boundary test: the value is not at the documented limit or is not a valid value

**1 test case, 1 finding, 1 test data file** - kind: Test data defect

Rules: `X_BOUNDARY_NOT_AT_LIMIT` (1).

ATL105:

- Element 2 Account Number (Chapter 13), PDF p.364 (printed 13-24): "a variable length (up to 24 alphanumeric bytes) Account Number"
- Element 87 Service Level (Chapter 13), PDF p.410 (printed 13-70): "F Full serve S Self-serve N Mini-serve X Maxi-serve H High-Speed Dispense O Other/Fuel not present."
- Element 44 Information Byte (Chapter 13), PDF p.386 (printed 13-46): "0 Single-message transmission"

What is wrong (one example per kind of problem):

- `X_BOUNDARY_NOT_AT_LIMIT` (TC-013890) - The test is meant to send Vehicle Number at exactly 10 characters, but '0042' has 4, so the boundary is not tested.

| Test case | Step | Rule | Where (test data file / field) | Value | Expected / fix |
|---|---|---|---|---|---|
| [TC-013890](../../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L511) (BR4_TS178_TC1) | 1 | `X_BOUNDARY_NOT_AT_LIMIT` | [TD-TC-013890.json](../../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013890.json#L31) | `0042` | A valid Vehicle Number of exactly 10 characters, or drop the test if no such value can be approved. |

Scenarios: BR4_TS178 (1)

**How to check by hand:** Read the objective (field and limit), then the value in the test data: it must have exactly that many characters and be a valid value of the element.

**Fix:** Send a valid value of exactly the documented maximum length; if no such value can be approved (a MasterCard card number is 16 digits, not 24), drop the positive boundary test.

## 4. Defects and issues in the test cases (design, status, expected results)

### 4.1 C-02 - Negative test premise contradicts ATL105 (the rule it claims to break does not exist)

**2 test cases, 2 findings** - kind: Test case defect

Rules: `X_NEG_PREMISE` (2).

ATL105:

- Section 10.1.2 Supported Transaction Types, PDF p.83 (printed 10-4): "The following point-of-sale transactions are supported for credit card processing: Purchase/Capture Purchase Reversal Authorization Only Merchandise Return Time-out Reversal Mail/Phone Purchase Mail/Phone Authorization Only Mail/Phone Reversal"
- Section 10.14.3 EMV PIN (Personal Identification Number) Processing, PDF p.162 (printed 10-83): "Online PIN: This is applicable for credit or debit transactions, in which the PIN is electronically sent to and validated by the card issuer."
- Section 12.1 Standard Message Data Segment, PDF p.223 (printed 12-6): "3 44 Information Byte 1 R"
- Section 12.3 Product Code Data Segment, PDF p.230 (printed 12-13): "3 87 Service Level 1 R Identifies the type of sale."
- Section 12.7 Loyalty Card Data Segment, PDF p.239 (printed 12-22): "12 148 Payment Tender Type 2 R Used to determine whether the transaction is a multiple-card transaction involving a loyalty card."
- Section 11.1 Financial Transactions (Data Section No. 3), PDF p.168 (printed 11-5): "145 Enhanced Fleet Request Segment 999 C Contains data that applies to enhanced fleet offerings."

What is wrong (one example per kind of problem):

- `X_NEG_PREMISE` (TC-013881) - PDF p.590 (printed Appendix I-41) does not mention Enhanced Fleet Request at all. The test case's own citation for p.590 (spec_basis, ATL105) reads "Installment payment indicator must be submitted in Data Segment 111, Table ID 013 (Special Payments Indicator Information) with valid value "I" (Installment payment)." - it says nothing about Enhanced Fleet Request. Section 11.1 lists Segment 145 as conditional (C): it is sent only when the transaction needs its data, and nothing in this MasterCard Credit test needs it - so leaving it out is correct and BUYPASS has no reason to decline.
- `X_NEG_PREMISE` (TC-013460) - ATL105 Section 10.1.2 lists Mail/Phone Reversal among the point-of-sale transactions supported for credit card processing.

| Test case | Step | Rule | Where (test data file / field) | Value | Expected / fix |
|---|---|---|---|---|---|
| [TC-013881](../../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L505) (BR4_TS7_TC1) | - | `X_NEG_PREMISE` | test case test_objective | `Enhanced Fleet Request (segment 145) omi… requires it` | Remove the test or rewrite it around a rule ATL105 states. |
| [TC-013460](../../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L108) (BR4_TS3_TC35) | - | `X_NEG_PREMISE` | test case test_objective | `Single rule broken: Mail/Phone Reversal … -> declined` | Remove or rewrite the test around a rule ATL105 states. |

Scenarios: BR4_TS7 (1), BR4_TS3 (1)

**How to check by hand:** Read the test objective, then the cited ATL105 rule: the transaction/field is supported or required.

**Fix:** Remove the test or rewrite it around a rule ATL105 states.

### 4.2 C-04 - Expected Response Code not stated for a step, or several codes accepted

**2 test cases, 2 findings** - kind: Test case issue to correct

Rules: `EXPECTED_RESPONSE_OPEN` (2).

ATL105:

- Element 83 Response Code (Chapter 13), PDF p.404 (printed 13-64): "0 Approved—Purchase/Capture"
- Element 83 Response Code (Chapter 13), PDF p.404 (printed 13-64): "2 Approved—Authorization only"

What is wrong (one example per kind of problem):

- `EXPECTED_RESPONSE_OPEN` (TC-013461) - The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the cancellation step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns.
- `EXPECTED_RESPONSE_OPEN` (TC-013745) - The expected response is left open ('?'), so a run cannot pass or fail on the Response Code. Element 83 has a separate approval code for each kind of transaction.

| Test case | Step | Rule | Where (test data file / field) | Value | Expected / fix |
|---|---|---|---|---|---|
| [TC-013461](../../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L109) (BR4_TS3_TC36) | - | `EXPECTED_RESPONSE_OPEN` | test case expected_response.response_code (step 1) | `any of 0, 2` | State the one expected Response Code for this transaction type (from BUYPASS or a reference run). |
| [TC-013745](../../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L371) (BR4_TS17_TC5) | - | `EXPECTED_RESPONSE_OPEN` | test case step 1 expected_response | `? (FLAG)` | State the expected Response Code for this transaction type (from BUYPASS or a reference run). |

Scenarios: BR4_TS3 (1), BR4_TS17 (1)

**How to check by hand:** Open tx_legs[i].expect / steps[i].expected_response: no response_code value; or expected_response.response_code.acceptable_values lists several approval codes (e.g. 0 and 2) for a non-totals step. Approved-Totals codes 5/6/B/D/N/W for a Totals Request are accepted (Element 83, p.404-405).

**Fix:** State the expected Response Code (from BUYPASS or a reference run).

## 5. Citation issues (the ATL105 text quoted in the test cases)

### 5.1 Q-03 - Quote is not word-for-word

**7 test cases, 18 findings** - kind: Citation issue

Rules: `QUOTE_PARAPHRASED` (18).

ATL105:

- Element 102 Terminal Identifier (Chapter 13), PDF p.417 (printed 13-77): "The Terminal Identifier must be assigned by and set up at BUYPASS."

What is wrong (one example per kind of problem):

- `QUOTE_PARAPHRASED` (TC-013881) - The test case quotes "Transaction Transaction Attributes Sequence o For MasterCard card type, Merchant needs to send MIT/CIT category and subcategory data with valid value as applicable to CIT transactions." for p.148. Not word-for-word: all its words are on the cited page, but not in this form.
- `QUOTE_PARAPHRASED` (TC-013881) - The test case quotes "Transaction Transaction Attributes Sequence o SIC Information should be MCC/SIC code of third-party payment provider underlying retailer (Data Element 111, Table ID 007) o For MasterCard card type, Merchant needs to send MIT/CIT category and subcategory data with valid value as applicable to MIT transactions." for p.154. Not word-for-word: all its words are on the cited page, but not in this form.
- `QUOTE_PARAPHRASED` (TC-013881) - The test case quotes "Transaction Transaction Attributes Sequence Additional Data (Elelment 111, Table ID 56, Sub Table ID 01 to 08) if cards are issued in India and amount is above $52. o For MasterCard card type, Merchant needs to send MIT/CIT category and subcategory data with valid value as applicable to MIT transactions." for p.156. Not word-for-word: all its words are on the cited page, but not in this form.
- `QUOTE_PARAPHRASED` (TC-013882) - The test case quotes "Transaction The Terminal Transaction Number should be unique for each Number Original Auth (aka Estimated Auth). This field should be sent with the same value for all subsequent transactions tied to this original" for p.637. Not word-for-word: all its words are on the cited page, but not in this form.
- `QUOTE_PARAPHRASED` (TC-013882) - The test case quotes "Terminal Identifier: AN max 22" for p.417. Not word-for-word: all its words are on the cited page, but not in this form.
- `QUOTE_PARAPHRASED` (TC-013902) - The test case quotes "Transaction Transaction Attributes Sequence o For MasterCard card type, Merchant needs to send MIT/CIT category and subcategory data with valid value as applicable to MIT transactions." for p.152. Not word-for-word: all its words are on the cited page, but not in this form.
- `QUOTE_PARAPHRASED` (TC-013902) - The test case quotes "Variable Information Indicator: AN max 3" for p.422. Not word-for-word: all its words are on the cited page, but not in this form.
- `QUOTE_PARAPHRASED` (TC-013460) - The test case quotes "080 MasterCard fleet - Card Type Description: FLEET" for p.522. Not word-for-word: all its words are on the cited page, but not in this form.
- `QUOTE_PARAPHRASED` (TC-013349) - The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form.
- `QUOTE_PARAPHRASED` (TC-013890) - The test case quotes "Vehicle Number: N max 10" for p.421. Not word-for-word: all its words are on the cited page, but not in this form.

| Test case | Step | Rule | Where (test data file / field) | Value | Expected / fix |
|---|---|---|---|---|---|
| [TC-013881](../../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L505) (BR4_TS7_TC1) | - | `QUOTE_PARAPHRASED` | test case spec_basis | `Transaction Transaction Attributes Seque…ransactions.` | Quote the text exactly as it appears on the page. |
| [TC-013881](../../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L505) (BR4_TS7_TC1) | - | `QUOTE_PARAPHRASED` | test case spec_basis | `Transaction Transaction Attributes Seque…ransactions.` | Quote the text exactly as it appears on the page. |
| [TC-013881](../../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L505) (BR4_TS7_TC1) | - | `QUOTE_PARAPHRASED` | test case spec_basis | `Transaction Transaction Attributes Seque…ransactions.` | Quote the text exactly as it appears on the page. |
| [TC-013882](../../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L506) (BR4_TS11_TC1) | - | `QUOTE_PARAPHRASED` | test case spec_basis | `Transaction The Terminal Transaction Num…his original` | Quote the text exactly as it appears on the page. |
| [TC-013882](../../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L506) (BR4_TS11_TC1) | - | `QUOTE_PARAPHRASED` | test case spec_basis | `Terminal Identifier: AN max 22` | Quote the text exactly as it appears: "The Terminal Identifier must be assigned by and set up at BUYPASS.". |
| [TC-013902](../../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L521) (BR4_TS1_TC2) | - | `QUOTE_PARAPHRASED` | test case spec_basis | `Transaction Transaction Attributes Seque…ransactions.` | Quote the text exactly as it appears on the page. |
| [TC-013902](../../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L521) (BR4_TS1_TC2) | - | `QUOTE_PARAPHRASED` | test case spec_basis | `Variable Information Indicator: AN max 3` | Quote the text exactly as it appears on the page. |
| [TC-013460](../../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L108) (BR4_TS3_TC35) | - | `QUOTE_PARAPHRASED` | test case spec_basis | `080 MasterCard fleet - Card Type Description: FLEET` | Quote the text exactly as it appears on the page. |
| [TC-013349](../../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L1) (BR4_TS1_TC6) | - | `QUOTE_PARAPHRASED` | test case spec_basis | `stored credential POS Entry Mode value of '10'` | Quote the text exactly as it appears on the page. |
| [TC-013890](../../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L511) (BR4_TS178_TC1) | - | `QUOTE_PARAPHRASED` | test case spec_basis | `Vehicle Number: N max 10` | Quote the text exactly as it appears on the page. |
| [TC-013902](../../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L521) (BR4_TS1_TC2) | - | `QUOTE_PARAPHRASED` | test case spec_basis | `Transaction Transaction Attributes Seque…ransactions.` | Quote the text exactly as it appears on the page. |
| [TC-013902](../../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L521) (BR4_TS1_TC2) | - | `QUOTE_PARAPHRASED` | test case spec_basis | `Transaction Transaction Attributes Seque…ransactions.` | Quote the text exactly as it appears on the page. |
| … | | 6 more in the sheet (Findings, filter on Q-03) | | | |

Scenarios: BR4_TS1 (6), BR4_TS18 (5), BR4_TS7 (3), BR4_TS11 (2), BR4_TS3 (1), BR4_TS178 (1)

**How to check by hand:** Compare the quote with the page text.

**Fix:** Quote word for word.

## 6. Values awaiting client input or run-time values (BLOCKED, not defects)

### 6.1 I-01 - Terminal Identifier is a generated placeholder

**16 test cases, 16 findings** - kind: Awaiting client input / run-time value

Rules: `TERMINAL_PLACEHOLDER` (16).

ATL105:

- Element 102 Terminal Identifier (Chapter 13), PDF p.417 (printed 13-77): "The Terminal Identifier must be assigned by and set up at BUYPASS."
- Element 102 Terminal Identifier (Chapter 13), PDF p.417 (printed 13-77): "State Code (Pos. Nos. 3–4) Any valid 2-character State Code (ANSI® Code)."
- Appendix D. Valid State Codes, PDF p.515 (printed Appendix D-2): "Oregon OR 41"
- Appendix D. Valid State Codes, PDF p.514 (printed Appendix D-1): "Hawaii HI 15"

What is wrong (one example per kind of problem):

- `TERMINAL_PLACEHOLDER` (TC-013508) - The test case flags the merchant as a placeholder (MERCHANT_PLACEHOLDER), so 'JX41894821001' was generated, not assigned by BUYPASS. Its State Code (positions 3-4) '41' = Oregon (OR), United States.
- `TERMINAL_PLACEHOLDER` (TC-013890) - The test case flags the merchant as a placeholder (MERCHANT_PLACEHOLDER), so 'VZ15598162001' was generated, not assigned by BUYPASS. Its State Code (positions 3-4) '15' = Hawaii (HI), United States.

| Test case | Step | Rule | Where (test data file / field) | Value | Expected / fix |
|---|---|---|---|---|---|
| [TC-013508](../../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L149) (BR4_TS5_TC10) | - | `TERMINAL_PLACEHOLDER` | Standard Message Data Segment -> TerminalIdentifier (every step) | `JX41894821001` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. |
| [TC-013890](../../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L511) (BR4_TS178_TC1) | - | `TERMINAL_PLACEHOLDER` | Standard Message Data Segment -> TerminalIdentifier (every step) | `VZ15598162001` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. |
| [TC-013542](../../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L178) (BR4_TS6_TC9) | - | `TERMINAL_PLACEHOLDER` | Standard Message Data Segment -> TerminalIdentifier (every step) | `JX41894821001` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. |
| [TC-013361](../../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L13) (BR4_TS1_TC18) | - | `TERMINAL_PLACEHOLDER` | Standard Message Data Segment -> TerminalIdentifier (every step) | `JX41894821001` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. |
| [TC-013881](../../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L505) (BR4_TS7_TC1) | - | `TERMINAL_PLACEHOLDER` | Standard Message Data Segment -> TerminalIdentifier (every step) | `JX41894821001` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. |
| [TC-013902](../../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L521) (BR4_TS1_TC2) | - | `TERMINAL_PLACEHOLDER` | Standard Message Data Segment -> TerminalIdentifier (every step) | `JX41894821001` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. |
| [TC-013903](../../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L522) (BR4_TS18_TC1) | - | `TERMINAL_PLACEHOLDER` | Standard Message Data Segment -> TerminalIdentifier (every step) | `JX41894821001` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. |
| [TC-013643](../../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L269) (BR4_TS9_TC14) | - | `TERMINAL_PLACEHOLDER` | Standard Message Data Segment -> TerminalIdentifier (every step) | `JX41894821001` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. |
| [TC-013659](../../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L285) (BR4_TS10_TC12) | - | `TERMINAL_PLACEHOLDER` | Standard Message Data Segment -> TerminalIdentifier (every step) | `JX41894821001` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. |
| [TC-013460](../../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L108) (BR4_TS3_TC35) | - | `TERMINAL_PLACEHOLDER` | Standard Message Data Segment -> TerminalIdentifier (every step) | `JX41894821001` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. |
| [TC-013349](../../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L1) (BR4_TS1_TC6) | - | `TERMINAL_PLACEHOLDER` | Standard Message Data Segment -> TerminalIdentifier (every step) | `JX41894821001` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. |
| [TC-013377](../../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L29) (BR4_TS1_TC34) | - | `TERMINAL_PLACEHOLDER` | Standard Message Data Segment -> TerminalIdentifier (every step) | `JX41894821001` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. |
| … | | 4 more in the sheet (Findings, filter on I-01) | | | |

Scenarios: BR4_TS1 (5), BR4_TS7 (2), BR4_TS3 (2), BR4_TS5 (1), BR4_TS6 (1), BR4_TS18 (1), BR4_TS9 (1), BR4_TS10 (1), BR4_TS178 (1), BR4_TS17 (1)

**How to check by hand:** merchant_provenance = placeholder; flags MERCHANT_PLACEHOLDER.

**Fix:** Client / BUYPASS to supply the real Terminal Identifier.

### 6.2 I-04 - EMV chip data is generated, not from a card / simulator

**10 test cases, 21 findings** - kind: Awaiting client input / run-time value

Rules: `EMV_CA_CHECKSUM_SAMPLE` (10), `EMV_PLACEHOLDER_CRYPTO` (10), `EMV_CONTACTLESS_TEMPLATE` (1).

ATL105:

- Element 190 EMV Chip Data (Chapter 13), PDF p.478 (printed 13-138): "All data elements must contain the exact values that were present on the card to terminal interface."
- Element 187 CA Public Key File Checksum (Chapter 13), PDF p.477 (printed 13-137): "Once received, the checksum must be used for all subsequent EMV transaction requests from this device."
- Appendix R. EMV Chip Data Example, PDF p.697 (printed Appendix R-1): "The below table does not contain complete list of tags."

What is wrong (one example per kind of problem):

- `EMV_CA_CHECKSUM_SAMPLE` (TC-013361) - The format is right (25 digits), but the value must be the checksum received in the device's last CA Public Key File Load; the test case marks it as a configured test-data value.
- `EMV_PLACEHOLDER_CRYPTO` (TC-013361) - ATL105 requires the exact values from the card-to-terminal interface; generated values cannot be authenticated by the issuer.
- `EMV_CONTACTLESS_TEMPLATE` (TC-013659) - The contactless request carries the same tags as the contact requests and no contactless-specific tag (9F6E, 9F6D, 9F7C, 9F66). ATL105 Appendix R lists an example only, so this cannot be decided from the spec.

| Test case | Step | Rule | Where (test data file / field) | Value | Expected / fix |
|---|---|---|---|---|---|
| [TC-013361](../../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L13) (BR4_TS1_TC18) | - | `EMV_CA_CHECKSUM_SAMPLE` | EMV Request Data Segment -> CAPublicKeyFileChecksum (every EMV request) | `2012091700000100000102171` | Confirm the checksum of the host's current CA Public Key file before execution. |
| [TC-013361](../../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L13) (BR4_TS1_TC18) | - | `EMV_PLACEHOLDER_CRYPTO` | EMV Request Data Segment -> EMVChipData (every EMV request) | `9F26=DBB27DEB8D2EDA23, 9F36=BCC4, 9F37=C…5=8000008000` | Produce the chip data with a card simulator / HSM before execution. |
| [TC-013659](../../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L285) (BR4_TS10_TC12) | - | `EMV_CONTACTLESS_TEMPLATE` | EMV Request Data Segment -> EMVChipData (every EMV request) | `22 tags, CVM 9F34 = 5E0302` | Confirm the contactless chip data with a MasterCard contactless (M/Chip) kernel trace. |
| [TC-013902](../../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L521) (BR4_TS1_TC2) | - | `EMV_CA_CHECKSUM_SAMPLE` | EMV Request Data Segment -> CAPublicKeyFileChecksum (every EMV request) | `2012091700000100000102171` | Confirm the checksum of the host's current CA Public Key file before execution. |
| [TC-013902](../../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L521) (BR4_TS1_TC2) | - | `EMV_PLACEHOLDER_CRYPTO` | EMV Request Data Segment -> EMVChipData (every EMV request) | `9F26=4773A252E426D713, 9F36=E180, 9F37=C…5=8000008000` | Produce the chip data with a card simulator / HSM before execution. |
| [TC-013903](../../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L522) (BR4_TS18_TC1) | - | `EMV_CA_CHECKSUM_SAMPLE` | EMV Request Data Segment -> CAPublicKeyFileChecksum (every EMV request) | `2012091700000100000102171` | Confirm the checksum of the host's current CA Public Key file before execution. |
| [TC-013903](../../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L522) (BR4_TS18_TC1) | - | `EMV_PLACEHOLDER_CRYPTO` | EMV Request Data Segment -> EMVChipData (every EMV request) | `9F26=FD88F6B1309A1764, 9F36=F627, 9F37=E…5=8000008000` | Produce the chip data with a card simulator / HSM before execution. |
| [TC-013643](../../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L269) (BR4_TS9_TC14) | - | `EMV_CA_CHECKSUM_SAMPLE` | EMV Request Data Segment -> CAPublicKeyFileChecksum (every EMV request) | `2012091700000100000102171` | Confirm the checksum of the host's current CA Public Key file before execution. |
| [TC-013643](../../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L269) (BR4_TS9_TC14) | - | `EMV_PLACEHOLDER_CRYPTO` | EMV Request Data Segment -> EMVChipData (every EMV request) | `9F26=421325B2C23634FF, 9F36=D6B6, 9F37=8…5=8000008000` | Produce the chip data with a card simulator / HSM before execution. |
| [TC-013659](../../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L285) (BR4_TS10_TC12) | - | `EMV_CA_CHECKSUM_SAMPLE` | EMV Request Data Segment -> CAPublicKeyFileChecksum (every EMV request) | `2012091700000100000102171` | Confirm the checksum of the host's current CA Public Key file before execution. |
| [TC-013659](../../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L285) (BR4_TS10_TC12) | - | `EMV_PLACEHOLDER_CRYPTO` | EMV Request Data Segment -> EMVChipData (every EMV request) | `9F26=07B00AC3178BD529, 9F36=023B, 9F37=7…5=8000008000` | Produce the chip data with a card simulator / HSM before execution. |
| [TC-013349](../../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L1) (BR4_TS1_TC6) | - | `EMV_CA_CHECKSUM_SAMPLE` | EMV Request Data Segment -> CAPublicKeyFileChecksum (every EMV request) | `2012091700000100000102171` | Confirm the checksum of the host's current CA Public Key file before execution. |
| … | | 9 more in the sheet (Findings, filter on I-04) | | | |

Scenarios: BR4_TS1 (10), BR4_TS10 (3), BR4_TS18 (2), BR4_TS9 (2), BR4_TS178 (2), BR4_TS17 (2)

**How to check by hand:** See the EMV finding text in the guide / sheet.

**Fix:** Use chip data captured from the client's test card or card simulator.

### 6.3 I-05 - Totals Request device versions are generated placeholders

**4 test cases, 4 findings, 4 test data files** - kind: Awaiting client input / run-time value

Rules: `TOTALS_VERSION_PLACEHOLDER` (4).

ATL105:

- Element 43 Hardware Version (Chapter 13), PDF p.386 (printed 13-46): "Fixed length of four or eight alphanumeric characters"
- Element 96 Software Version (Chapter 13), PDF p.414 (printed 13-74): "Fixed length of eight alphanumeric characters"
- Element 39 Firmware Version (Chapter 13), PDF p.384 (printed 13-44): "Fixed length of eight alphanumeric characters"

What is wrong (one example per kind of problem):

- `TOTALS_VERSION_PLACEHOLDER` (TC-013643) - ATL105 requires the device's hardware, software and firmware versions on a Totals Request. The test case generated random values, so they do not identify a certified device.

| Test case | Step | Rule | Where (test data file / field) | Value | Expected / fix |
|---|---|---|---|---|---|
| [TC-013643](../../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L269) (BR4_TS9_TC14) | 3 | `TOTALS_VERSION_PLACEHOLDER` | [TD-TC-013643.step3.totals.json](../../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013643.step3.totals.json) | `PGMTWWV5, 00RJI6EV, V08I9NK7` | Use the versions of the certified device that runs the test. |
| [TC-013659](../../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L285) (BR4_TS10_TC12) | 3 | `TOTALS_VERSION_PLACEHOLDER` | [TD-TC-013659.step3.totals.json](../../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013659.step3.totals.json) | `GZQF8RY3, N6PYF6PF, Q5W68JL5` | Use the versions of the certified device that runs the test. |
| [TC-013377](../../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L29) (BR4_TS1_TC34) | 2 | `TOTALS_VERSION_PLACEHOLDER` | [TD-TC-013377.step2.totals.json](../../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013377.step2.totals.json) | `E5KR90P9, DXK6F49O, 9OGNY0QU` | Use the versions of the certified device that runs the test. |
| [TC-013745](../../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L371) (BR4_TS17_TC5) | 2 | `TOTALS_VERSION_PLACEHOLDER` | [TD-TC-013745.step2.totals.json](../../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013745.step2.totals.json) | `ME69M88T, 0YF13HWV, YMPIODXE` | Use the versions of the certified device that runs the test. |

Scenarios: BR4_TS9 (1), BR4_TS10 (1), BR4_TS1 (1), BR4_TS17 (1)

**How to check by hand:** Hardware/Software/Firmware Version hold random strings.

**Fix:** Client to supply the versions of the certified device.

### 6.4 I-12 - Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value)

**1 test case, 1 finding, 1 test data file** - kind: Awaiting client input / run-time value

Rules: `KB_DECLARED_STAND_IN` (1).

What is wrong (one example per kind of problem):

- `KB_DECLARED_STAND_IN` (TC-013378) - Declared stand-in: test_data_meta/TD-TC-013378.meta.json lists EncryptedPINBlockData = 'FC54B7E75313E247E4580DD55A5272545BDC' as awaiting_client_value (replaced by DUKPT KSN + PIN block from the client's online-PIN test card and key (p.382)). The validator reported D-06 X_TD_DIFFERS_FROM_TC: Encrypted PIN Block Data is sent although the test case omits it - The test case leaves Encrypted PIN Block Data out (method awaiting_client_value), but the file sends 'FC54B7E75313E247E4580DD55A5272545BDC'.

| Test case | Step | Rule | Where (test data file / field) | Value | Expected / fix |
|---|---|---|---|---|---|
| [TC-013378](../../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L30) (BR4_TS1_TC35) | 1 | `KB_DECLARED_STAND_IN` | [TD-TC-013378.json](../../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013378.json#L16) | `FC54B7E75313E247E4580DD55A5272545BDC` | Client to supply the value; recalculate the segment length when it is filled in. |

Scenarios: BR4_TS1 (1)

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

- `X_NEG_RANDOM_TERMINAL` (TC-013882) - Step 1 uses the generated Terminal Identifier 'None' (method deliberate_violation_missing_mandatory). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule.

| Test case | Step | Rule | Where (test data file / field) | Value | Expected / fix |
|---|---|---|---|---|---|
| [TC-013882](../../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L506) (BR4_TS11_TC1) | 1 | `X_NEG_RANDOM_TERMINAL` | [TD-TC-013882.json](../../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013882.json#L9) | `None` | Use a second real terminal of the same merchant. |

Scenarios: BR4_TS11 (1)

**How to check by hand:** Read the follow-on step's Terminal Identifier: method deliberate_violation_missing_carry, a generated value.

**Fix:** Use a second real terminal of the same merchant so the decline proves the same-device rule.

### 7.2 S-01 - Expiry format for stored credentials (entry mode 10) not stated

**2 test cases, 2 findings** - kind: To confirm with BUYPASS / SME

Rules: `COF_EXPIRY_FORMAT` (2).

ATL105:

- Element 12 Card Discretionary Block Data (Chapter 13), PDF p.372 (printed 13-32): "For a card whose number has been manually entered, the expiration date is in MMYY format"
- Section 10.1.8.2 Track Support Requirements, PDF p.94 (printed 10-15): "The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date (Storage format – YYMM)."

What is wrong (one example per kind of problem):

- `COF_EXPIRY_FORMAT` (TC-013881) - The stored-credential steps send the expiry as MMYY, the format for manually entered cards. ATL105 also says that card data the merchant stored is sent as Account Number = YYMM. Entry mode 10 uses stored credentials, and the spec does not say which of the two applies.

| Test case | Step | Rule | Where (test data file / field) | Value | Expected / fix |
|---|---|---|---|---|---|
| [TC-013881](../../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L505) (BR4_TS7_TC1) | - | `COF_EXPIRY_FORMAT` | Card Discretionary Block Data (entry mode 10 steps) | `0627` | Confirm the expiry format for entry mode 10 with BUYPASS. |
| [TC-013595](../../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L225) (BR4_TS7_TC28) | - | `COF_EXPIRY_FORMAT` | Card Discretionary Block Data (entry mode 10 steps) | `0327` | Confirm the expiry format for entry mode 10 with BUYPASS. |

Scenarios: BR4_TS7 (2)

**How to check by hand:** See finding text.

**Fix:** Confirm with BUYPASS.

### 7.3 S-02 - Totals: Authorization Only (AO) bucket after the flow

**2 test cases, 2 findings, 2 test data files** - kind: To confirm with BUYPASS / SME

Rules: `TOTALS_AO_BUCKET` (2).

ATL105:

- Section 9.2 Local Totals, PDF p.72 (printed 9-8): "The grand total includes all transactions except the non-financial transactions grouped in the following categories: • AO—Authorization only"
- Section 12.6 Totals Data Segment, PDF p.237 (printed 12-20): "Field Nos. 15–17 are sent up to a maximum of 18 times—once for each of the following card types—in the order shown and only when data occurs for a card type."

What is wrong (one example per kind of problem):

- `TOTALS_AO_BUCKET` (TC-013643) - Section 12.6 lists Preauthorization (AO) as bucket 4, and the grand total leaves the AO bucket out. This flow has an approved Authorization Only, but only the FL bucket is sent. ATL105 says cancellations subtract from the AO bucket; it does not say whether a completed authorization stays in it.

| Test case | Step | Rule | Where (test data file / field) | Value | Expected / fix |
|---|---|---|---|---|---|
| [TC-013643](../../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L269) (BR4_TS9_TC14) | 3 | `TOTALS_AO_BUCKET` | [TD-TC-013643.step3.totals.json](../../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013643.step3.totals.json) | `FL  ` | Confirm with BUYPASS whether the AO bucket is sent after the authorization is completed. |
| [TC-013659](../../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L285) (BR4_TS10_TC12) | 3 | `TOTALS_AO_BUCKET` | [TD-TC-013659.step3.totals.json](../../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013659.step3.totals.json) | `FL  ` | Confirm with BUYPASS whether the AO bucket is sent after the authorization is completed. |

Scenarios: BR4_TS9 (1), BR4_TS10 (1)

**How to check by hand:** See finding text.

**Fix:** Confirm with BUYPASS.

### 7.4 S-05 - Other points to confirm

**2 test cases, 2 findings, 2 test data files** - kind: To confirm with BUYPASS / SME

Rules: `EMV_COMPLETION_NO_CHIP_DATA` (2).

ATL105:

- Section 10.14.2.4 Supported Transaction Types (EMV), PDF p.161 (printed 10-82): "EMV data is not required on Reversal transactions."
- Element 5 Approval Number (Chapter 13), PDF p.368 (printed 13-28): "If it is included in a Purchase Request, then the Purchase Request is considered preauthorized, and BUYPASS does not go out for authorization."

What is wrong (one example per kind of problem):

- `EMV_COMPLETION_NO_CHIP_DATA` (TC-013643) - ATL105 says EMV data is not required on reversal transactions, but it says nothing about completions. The completion is a preauthorized Purchase/Capture (it carries the authorization's Approval Number).

| Test case | Step | Rule | Where (test data file / field) | Value | Expected / fix |
|---|---|---|---|---|---|
| [TC-013643](../../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L269) (BR4_TS9_TC14) | 2 | `EMV_COMPLETION_NO_CHIP_DATA` | TD-TC-013643.step2.completion.json | `(absent)` | Confirm with BUYPASS whether a completion of an EMV authorization is sent without Segment 130. |
| [TC-013659](../../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L285) (BR4_TS10_TC12) | 2 | `EMV_COMPLETION_NO_CHIP_DATA` | TD-TC-013659.step2.completion.json | `(absent)` | Confirm with BUYPASS whether a completion of an EMV authorization is sent without Segment 130. |

Scenarios: BR4_TS9 (1), BR4_TS10 (1)

**How to check by hand:** See finding text.

**Fix:** Confirm with BUYPASS / SME.

### 7.5 S-06 - Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts

**1 test case, 1 finding, 1 test data file** - kind: To confirm with BUYPASS / SME

Rules: `TOTALS_NEGATIVE_NET` (1).

ATL105:

- Section 9.2 Local Totals, PDF p.72 (printed 9-8): "A Merchandise Return increases the count and decreases the dollar amount for the corresponding category as well as the grand total."
- Element 15 Card Type Total Amount (Chapter 13), PDF p.374 (printed 13-34): "Fixed length of eight digits with two assumed decimal places"

What is wrong (one example per kind of problem):

- `TOTALS_NEGATIVE_NET` (TC-013745) - Section 9.2: a Merchandise Return increases the count and decreases the dollar amount, so the card bucket nets to count 00001 and amount -$15.00. Card Type Total Amount (Element 15) is a fixed-length unsigned 8-digit amount and ATL105 does not say how a negative net amount is sent; the file sends 00000000.

| Test case | Step | Rule | Where (test data file / field) | Value | Expected / fix |
|---|---|---|---|---|---|
| [TC-013745](../../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_cases/test_cases.jsonl#L371) (BR4_TS17_TC5) | 2 | `TOTALS_NEGATIVE_NET` | [TD-TC-013745.step2.totals.json](../../../../../../../../Downloads/65_BR_dump_27_11/mastercard_fleet/test_data/TD-TC-013745.step2.totals.json) | `count 00001, amount 00000000, grand total 00000000` | Confirm with BUYPASS how a negative net amount is reported in the Totals Request. |

Scenarios: BR4_TS17 (1)

**How to check by hand:** Open the Totals Request file: count 00001 is right (a return increases the count), the amount nets to minus the return amount, and the file sends 00000000.

**Fix:** Confirm with BUYPASS how a negative net amount is reported in the Totals Request.

## 8. Negative tests - intended violations (correct)

7 negative test cases break their rule as designed (9 findings). They are not defects; check that each test breaks only that rule.

| Rule | Findings | Example |
|---|---:|---|
| `LINK_SEQUENCENUMBER` | 3 | TC-013508 step 2: Step 2: same sequence number as the original - check failed - Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined |
| `FIELD_EMPTY` | 2 | TC-013882 step 1: Terminal Identifier is empty - Required field Terminal Identifier omitted |
| `TABLE_005` | 2 | TC-013902 step 1: Table 005 value is not valid - Required field Variable Information Indicator sent empty |
| `X_VI_TABLE_ID` | 2 | TC-013902 step 1: Variable Information Indicator '' is not an ATL105 table ID - Required field Variable Information Indicator sent empty |

## 9. AI validator rules that did not apply to this run (value checked - correct)

| Rule | Findings | Test cases | Why the value is correct |
|---|---:|---:|---|

Replaced by the extended checks for this run: `SAME_REQUEST_AS_OTHER_TC` (compared only Segment 100 and Tables 005/031, so test cases with extra segments looked identical) and `EXTRA_SEGMENTS` (the trained validator did not read segments 101-153; section 2 point 2 now checks them).

Run-wide checks (all 559 test cases of the run were validated so that these checks see every test case): 13 single-step test cases send the same request as an earlier test case (all segments compared); 552 new transactions checked for a unique Sequence Number per terminal, 0 duplicate(s).

## 10. Result per scenario

| Scenario | Name | Context | Test cases | FAIL | BLOCKED | REVIEW | PASS | DEVICE | Main defects |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| BR4_TS1 | Purchase/Capture – EMV Contact Chip | GENERAL | 5 | 5 | 0 | 0 | 0 | 0 | D-11 (4), D-09 (3), D-13 (1) |
| BR4_TS3 | Purchase/Capture – Magnetic Stripe | GENERAL | 2 | 2 | 0 | 0 | 0 | 0 | D-11 (2), D-09 (1), C-02 (1) |
| BR4_TS5 | Purchase/Capture – Manual / Keyed | GENERAL | 1 | 1 | 0 | 0 | 0 | 0 | D-09 (2), D-16 (1) |
| BR4_TS6 | Purchase/Capture – Chip Fallback | GENERAL | 1 | 1 | 0 | 0 | 0 | 0 | D-09 (2), D-16 (1) |
| BR4_TS7 | Purchase/Capture – Credential on File | CARD_NOT_PRESENT-0100 | 2 | 2 | 0 | 0 | 0 | 0 | D-09 (3), D-11 (2), C-02 (1) |
| BR4_TS9 | Authorization Only – EMV Contact Chip | GENERAL | 1 | 1 | 0 | 0 | 0 | 0 | D-11 (3), D-01 (1) |
| BR4_TS10 | Authorization Only – EMV Contactless Chip | GENERAL | 1 | 1 | 0 | 0 | 0 | 0 | D-11 (3), D-01 (1) |
| BR4_TS11 | Authorization Only – Magnetic Stripe | GENERAL | 1 | 1 | 0 | 0 | 0 | 0 | D-09 (2) |
| BR4_TS17 | Merchandise Return – EMV Contact Chip | GENERAL | 1 | 1 | 0 | 0 | 0 | 0 | D-11 (2) |
| BR4_TS18 | Merchandise Return – EMV Contactless Chip | GENERAL | 1 | 1 | 0 | 0 | 0 | 0 | D-09 (1), D-13 (1) |
| BR4_TS178 | Authorization Only – EMV Contact Chip | PETROLEUM-UNATTENDED | 1 | 1 | 0 | 0 | 0 | 0 | D-11 (1), D-15 (1) |

## 11. ATL105 references used

| Reference | Section | PDF p. | Printed | Text (verified on the page) |
|---|---|---:|---|---|
| APPD-15 | Appendix D. Valid State Codes | 514 | Appendix D-1 | Hawaii HI 15 |
| APPD-41 | Appendix D. Valid State Codes | 515 | Appendix D-2 | Oregon OR 41 |
| APPE-020 | Appendix E. Valid Card Type Codes | 521 | Appendix E-4 | 020 Credit Credit |
| APPG-0 | Appendix G. Valid Transaction Type Codes | 545 | Appendix G-1 | 0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion |
| APPG-3 | Appendix G. Valid Transaction Type Codes | 545 | Appendix G-1 | 3 POS Authorization Only Point-of-sale authorization only (no draft capture) |
| APPG-7 | Appendix G. Valid Transaction Type Codes | 546 | Appendix G-2 | 7 Merchandise return Merchandise return/refund |
| APPG-8 | Appendix G. Valid Transaction Type Codes | 546 | Appendix G-2 | 8 Purchase reversal Purchase reversal/void |
| APPG-C | Appendix G. Valid Transaction Type Codes | 546 | Appendix G-2 | C Mail/Phone Reversal Mail/Telephone reversal/void |
| APPG-S | Appendix G. Valid Transaction Type Codes | 546 | Appendix G-2 | S Cancellation Cancels a stored value card, credit Authorization Only transaction, and debit Authorization Only transaction. |
| APPI-005 | Appendix I. Variable Information Data Layouts - Point-of-Service Entry Mode Information (Table 005) | 555 | Appendix I-6 | Point-of-Service Entry Mode Information |
| APPI-006 | Appendix I. Variable Information Data Layouts - Currency Code Information (Table 006) | 555 | Appendix I-6 | Identifies the currency of the country in which the transaction originated. [Default value: 840 (United States)] |
| APPI-030 | Appendix I. Variable Information Data Layouts - POS Condition Code (Table 030) | 568 | Appendix I-19 | Required for all EMV transactions, all internet based transactions (Ex: Mobile Commerce, ecommerce and In App), and all Credential on File transactions. |
| APPI-031 | Appendix I. Variable Information Data Layouts - Point-of-Service Terminal Capability Codes (Table 031) | 569 | Appendix I-20 | Terminal Capability values must be populated for all transactions |
| APPI-031-12 | Appendix I. Variable Information Data Layouts - Point-of-Service Terminal Capability Codes (Table 031) | 569 | Appendix I-20 | 12 = Hybrid Integrated Circuit Card Reader (Contact Chip & Contactless Chip) Capabilities |
| APPI-032-08 | Appendix I. Variable Information Data Layouts - POS Additional Information (Table 032), Sub Table 08 | 575 | Appendix I-26 | It is merchant’s responsibility to send the indicator as Initial (“I”) or Subsequent Credential on File (“C”) from the terminal for all COF transactions (Authorization, Completion, Cancellation, Reversal etc.). |
| APPI-049-02 | Appendix I. Variable Information Data Layouts - Merchant Supplementary Data (Table 049), Sub Table 02 | 589 | Appendix I-40 | This field is required for all subsequent Credential on File transactions. |
| APPJ-01 | Appendix J. Valid Point-of-Service Entry Mode Codes | 638 | Appendix J-1 | 01 Manual/keyed |
| APPJ-02 | Appendix J. Valid Point-of-Service Entry Mode Codes | 638 | Appendix J-1 | 02 Magnetic stripe read with partial track data |
| APPJ-05 | Appendix J. Valid Point-of-Service Entry Mode Codes | 638 | Appendix J-1 | 05 Integrated circuit card (ICC) read – CVV data reliable (used for EMV chip read) |
| APPJ-07 | Appendix J. Valid Point-of-Service Entry Mode Codes | 638 | Appendix J-1 | 07 Contactless chip read (used for contactless chip) |
| APPJ-10 | Appendix J. Valid Point-of-Service Entry Mode Codes | 638 | Appendix J-1 | 10 Credential on file |
| APPJ-79 | Appendix J. Valid Point-of-Service Entry Mode Codes | 638 | Appendix J-1 | 79 Contact and Contactless chip fallback to manual |
| APPJ-PERSIST | Appendix J. Valid Point-of-Service Entry Mode Codes | 638 | Appendix J-1 | These transactions will use the same PAN Entry Mode code as their corresponding original Purchase or Authorization transaction |
| APPJ-PIN1 | Appendix J. Valid Point-of-Service Entry Mode Codes | 639 | Appendix J-2 | 1 PIN entry capability (including both EMV Contact and Contactless) |
| APPQ | Appendix Q. Valid National Point-of-Service Condition Codes | 690 | Appendix Q-1 | This appendix lists valid entries for Variable Information (Element No. 113), Table ID 030 The National Point-of-Service Condition Codes data element contains the following elements: • Terminal Class (Position Nos. 1–3) • Presentation Type (Position Nos. 4–7) • Security Condition (Position No. 8) • Terminal Type (Position Nos. 9–10) |
| APPQ-010-04 | Appendix Q. Valid National Point-of-Service Condition Codes | 693 | Appendix Q-4 | 010 04 Attended on premise Card acceptor-operated ECR |
| APPQ-100-07 | Appendix Q. Valid National Point-of-Service Condition Codes | 693 | Appendix Q-4 | 100 07 Unattended on premise customer-operated fuel machine |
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
| EL12 | Element 12 Card Discretionary Block Data (Chapter 13) | 372 | 13-32 | For a card whose number has been manually entered, the expiration date is in MMYY format |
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
| EL79 | Element 79 Pump/Lane Number (Chapter 13) | 401 | 13-61 | Representation: Variable length of up to two digits Purpose: Identifies the pump or lane number at the point-of-sale location. |
| EL79-USE | Element 79 Pump/Lane Number (Chapter 13) | 402 | 13-62 | Required on all fuel transactions. |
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
| EL87-VAL | Element 87 Service Level (Chapter 13) | 410 | 13-70 | F Full serve S Self-serve N Mini-serve X Maxi-serve H High-Speed Dispense O Other/Fuel not present. |
| EL96 | Element 96 Software Version (Chapter 13) | 414 | 13-74 | Fixed length of eight alphanumeric characters |
| S10.1.1.2-FOLLOW | Section 10.1.1.2 Track Support | 81 | 10-2 | All follow-up transactions should use truncated Track 2 or truncated Track 2 facsimile. |
| S10.1.1.3 | Section 10.1.1.3 Manual Entry | 81 | 10-2 | If unable to read the magnetic strip after three attempts, the device should prompt for manual entry of the Account Number and Expiration Date (Format: MMYY). |
| S10.1.2-LIST | Section 10.1.2 Supported Transaction Types | 83 | 10-4 | The following point-of-sale transactions are supported for credit card processing: Purchase/Capture Purchase Reversal Authorization Only Merchandise Return Time-out Reversal Mail/Phone Purchase Mail/Phone Authorization Only Mail/Phone Reversal |
| S10.1.2.1-SEQ | Section 10.1.2.1 Partial Approval Transaction | 84 | 10-5 | The Sequence Number must be the Sequence Number contained in the original transaction request. |
| S10.1.2.2 | Section 10.1.2.2 Authorization Only Reversal Transaction | 85 | 10-6 | Element No. 5 (Approval Number)—present in the original transaction—must be present and identical in the Authorization Only Reversal transaction. |
| S10.1.8.2 | Section 10.1.8.2 Track Support Requirements | 94 | 10-15 | The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date (Storage format – YYMM). |
| S10.13.2.4.2-MC | Section 10.13.2.4.2 Stored Credential Use Cases | 144 | 10-65 | Table ID 56 (Stored Credentials Transaction Additional Data), Sub Table ID 09 (MIT/CIT category and subcategory data) used to indicate category and subcategory data for Cardholder initiated transaction (CIT) and Merchant initiated transactions (MIT) for MasterCard card type. |
| S10.14.2.4-REV | Section 10.14.2.4 Supported Transaction Types (EMV) | 161 | 10-82 | EMV data is not required on Reversal transactions. |
| S10.14.3-ONLINE | Section 10.14.3 EMV PIN (Personal Identification Number) Processing | 162 | 10-83 | Online PIN: This is applicable for credit or debit transactions, in which the PIN is electronically sent to and validated by the card issuer. |
| S11.1-145 | Section 11.1 Financial Transactions (Data Section No. 3) | 168 | 11-5 | 145 Enhanced Fleet Request Segment 999 C Contains data that applies to enhanced fleet offerings. |
| S11.1-DS1 | Section 11.1 Financial Transactions (Data Section No. 1) | 167 | 11-4 | All Financial Transaction Requests contain Element Nos. 55 and 63. |
| S11.4-TOTALS | Section 11.4.1.1 Totals Request | 178 | 11-15 | Note: Totals Request messages do not contain Data Section No. 2 [Standard Message Data Segment (Data Segment No. 100)]. |
| S11.8-EMV | Section 11.8.1 EMV Financial Transaction Request | 205 | 11-42 | The following table illustrates the layout of an EMV Financial Transaction Request: |
| S12.1-FS | Section 12.1 Standard Message Data Segment | 223 | 12-6 | When a field is not populated, still send the Field Separator. |
| S12.1-LEN | Section 12.1 Standard Message Data Segment | 223 | 12-6 | Identifies the data segment's length, including Segment Type's length and Field Separators. |
| S12.1-ROW3 | Section 12.1 Standard Message Data Segment | 223 | 12-6 | 3 44 Information Byte 1 R |
| S12.1-TYPE | Section 12.1 Standard Message Data Segment | 223 | 12-6 | Fixed value: 100 |
| S12.10-FS | Section 12.10 Variable Information Data Segment | 246 | 12-29 | A Field Separator follows the final Variable Information Section. |
| S12.10-LEN | Section 12.10 Variable Information Data Segment | 246 | 12-29 | Identifies the length of Variable Information (Element No. 113). |
| S12.10-TYPE | Section 12.10 Variable Information Data Segment | 246 | 12-29 | Fixed value: 111 |
| S12.20-ALWAYS | Section 12.20 EMV Request Data Segment | 270 | 12-53 | It always appears in Data Section No. 3 of an EMV Financial Transaction Request. |
| S12.20-FS | Section 12.20 EMV Request Data Segment | 270 | 12-53 | A Field Separator follows the final EMV Additional Information Section. |
| S12.20-LEN | Section 12.20 EMV Request Data Segment | 270 | 12-53 | Identifies the data segment's length, including Segment Type's length and Field Separators. |
| S12.20-TYPE | Section 12.20 EMV Request Data Segment | 270 | 12-53 | Fixed value: 130 |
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

Regenerate: `python knowledge_base/atl105_kb.py validate-run --run C:\Users\F5QGZOJ\Downloads\65_BR_dump_27_11\mastercard_fleet --out "C:\Users\F5QGZOJ\OneDrive - Fiserv Corp\Desktop\TestAISol\core-auth-ai-validation-framework\regression-artifact-validator\65_BR_dump_27_11_output\mastercard_fleet" --label 65BR-27-11 --compare-to mastercard_Credit_27_11_24:main:20261127-171107-62a3bc`.

