# ATL105 validation of 16 test cases of the run and their 28 test data files

**Run:** [acormida_bp_paypoint_fleet](../../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/) (MasterCard Credit run of 27 Nov 2026), build `atl105-full-generated-16d5b2dd0f`  
**Specification:** BUYPASS Platform ATL105 Message Format Specifications, release 2026-4 (October 09, 2026). The attached PDF (`BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-4 (1).pdf`) is byte-identical (SHA-256) to the 2026-4 PDF whose text the validator reads, so every page number below can be opened in that PDF.  
**PDF p.** = page number in the PDF viewer; **printed** = page number in the ATL105 page footer.

ATL105 result of each test case, every segment and field: [TC-024267](TC-024267.md), [TC-024300](TC-024300.md), [TC-024195](TC-024195.md), [TC-024333](TC-024333.md), [TC-024567](TC-024567.md), [TC-024577](TC-024577.md), [TC-024396](TC-024396.md), [TC-024409](TC-024409.md), [TC-024218](TC-024218.md), [TC-024182](TC-024182.md), [TC-024212](TC-024212.md), [TC-024219](TC-024219.md), [TC-024321](TC-024321.md), [TC-024196](TC-024196.md), [TC-024201](TC-024201.md), [TC-024472](TC-024472.md). Detailed step-by-step guides for 5 test cases: [TC-024267](../Manual%20Validation/TC-024267-Manual-Validation.md), [TC-024300](../Manual%20Validation/TC-024300-Manual-Validation.md), [TC-024195](../Manual%20Validation/TC-024195-Manual-Validation.md), [TC-024333](../Manual%20Validation/TC-024333-Manual-Validation.md), [TC-024567](../Manual%20Validation/TC-024567-Manual-Validation.md).

## 1. Result at a glance

| Result | Test cases | Meaning |
|---|---:|---|
| **FAIL** | 16 | At least one test data or test case defect that must be fixed |
| **BLOCKED** | 0 | No defect, but a client value or a run-time value is still missing |
| **REVIEW** | 0 | No defect; a citation must be corrected or a point confirmed with BUYPASS |
| **PASS** | 0 | Nothing found |
| **DEVICE** | 0 | Device-only test: no message to BUYPASS; only its ATL105 citations could be checked |
| Total | 16 | 16 send a message to BUYPASS (28 test data files); 0 are device-only or have no test data |

Findings by kind (a test case can have several):

| Kind | Findings | Test cases | Effect on the result |
|---|---:|---:|---|
| Test data defect | 40 | 16 | FAIL |
| Test case defect | 2 | 2 | FAIL |
| Test case issue to correct | 3 | 3 | REVIEW |
| Citation issue | 3 | 3 | REVIEW |
| Awaiting client input / run-time value | 21 | 16 | BLOCKED |
| To confirm with BUYPASS / SME | 7 | 7 | REVIEW |
| Intended violation of a negative test (correct) | 7 | 7 | none |
| Information | 10 | 10 | none |

Data segments in the test data: 100 (24 files), 101 (24 files), 102 (24 files), 105 (4 files), 111 (24 files).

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

- `TOTALS_FLOW_MISMATCH` (TC-024396) - Section 9.2 counts each approved transaction into its card bucket: step 1 auth only $15.00: Authorization Only - AO bucket, not in the grand total; step 2 completion $15.00: count +1, amount +$15.00. Card Type Total Amount should be 00001500 ($15.00), the file has 00000000; Grand Total should be 00001500, the file has 00000000.

| Test case | Step | Rule | Where (test data file / field) | Value | Expected / fix |
|---|---|---|---|---|---|
| [TC-024396](../../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L191) (BR29_TS7_TC11) | 3 | `TOTALS_FLOW_MISMATCH` | [TD-TC-024396.step3.totals.json](../../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024396.step3.totals.json) | `count 00001, amount 00000000, grand total 00000000` | Count 00001, amount 00001500, grand total 00001500 |
| [TC-024409](../../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L203) (BR29_TS8_TC10) | 3 | `TOTALS_FLOW_MISMATCH` | [TD-TC-024409.step3.totals.json](../../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024409.step3.totals.json) | `count 00001, amount 00000000, grand total 00000000` | Count 00001, amount 00001500, grand total 00001500 |

Scenarios: BR29_TS7 (1), BR29_TS8 (1)

**How to check by hand:** Open the Totals Request file, read CardLabel / CardTypeTotalCount / CardTypeTotalAmount / GrandTotal and recompute them from the earlier steps of the same test case (Section 9.2).

**Fix:** Compute the totals from the approved steps of the flow; an Authorization Only goes to the AO bucket and is left out of the grand total; a bucket with net count 0 is not sent; count and amount must agree.

### 3.2 D-09 - A negative test breaks more than the one rule it is meant to break

**8 test cases, 18 findings, 13 test data files** - kind: Test data defect

Rules: `FIELD_78` (13), `COF_INDICATORS_MISSING` (3), `TABLE_005` (1), `TABLE_030_MISSING` (1).

ATL105:

- Element 78 Prompt Code (Chapter 13), PDF p.400 (printed 13-60): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)."
- Appendix G. Valid Transaction Type Codes, PDF p.545 (printed Appendix G-1): "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion"
- Appendix E. Valid Card Type Codes, PDF p.521 (printed Appendix E-4): "020 Credit Credit"
- Appendix I. Variable Information Data Layouts - POS Additional Information (Table 032), Sub Table 08, PDF p.575 (printed Appendix I-26): "It is merchant’s responsibility to send the indicator as Initial (“I”) or Subsequent Credential on File (“C”) from the terminal for all COF transactions (Authorization, Completion, Cancellation, Reversal etc.)."
- Appendix I. Variable Information Data Layouts - Merchant Supplementary Data (Table 049), Sub Table 02, PDF p.589 (printed Appendix I-40): "This field is required for all subsequent Credential on File transactions."
- Section 10.13.2.4.2 Stored Credential Use Cases, PDF p.144 (printed 10-65): "Table ID 56 (Stored Credentials Transaction Additional Data), Sub Table ID 09 (MIT/CIT category and subcategory data) used to indicate category and subcategory data for Cardholder initiated transaction (CIT) and Merchant initiated transactions (MIT) for MasterCard card type."
- Appendix J. Valid Point-of-Service Entry Mode Codes, PDF p.638 (printed Appendix J-1): "10 Credential on file"
- Appendix I. Variable Information Data Layouts - Point-of-Service Entry Mode Information (Table 005), PDF p.555 (printed Appendix I-6): "Point-of-Service Entry Mode Information"
- Appendix J. Valid Point-of-Service Entry Mode Codes, PDF p.638 (printed Appendix J-1): "02 Magnetic stripe read with partial track data"
- Appendix J. Valid Point-of-Service Entry Mode Codes, PDF p.639 (printed Appendix J-2): "1 PIN entry capability (including both EMV Contact and Contactless)"

What is wrong (one example per kind of problem):

- `FIELD_78` (TC-024267) - '0001' has Card Type '001', not 020 (Credit).
- `COF_INDICATORS_MISSING` (TC-024333) - Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category).
- `TABLE_005` (TC-024567) - '021' has entry mode '02', which does not fit the MAGSTRIPE scenario (expected 90).
- `TABLE_030_MISSING` (TC-024577) - This step is a Credential on File transaction. Table 030 identifies the device class, presentation data, security condition and terminal type, and ATL105 requires it for all EMV and all Credential on File transactions.
- `COF_INDICATORS_MISSING` (TC-024577) - Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 032 sub-table 08 = 'C' (Credential on File); Table 049 sub-table 02 (Transaction Initiation Indicator 'C' or 'M'); Table 056 sub-table 09 (MasterCard MIT/CIT category).

| Test case | Step | Rule | Where (test data file / field) | Value | Expected / fix |
|---|---|---|---|---|---|
| [TC-024267](../../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L76) (BR29_TS3_TC12) | 1 | `FIELD_78` | [TD-TC-024267.step1.purchase.json](../../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024267.step1.purchase.json#L10) | `0001` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E. |
| [TC-024333](../../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L134) (BR29_TS5_TC12) | 1 | `COF_INDICATORS_MISSING` | [TD-TC-024333.step1.purchase.json](../../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024333.step1.purchase.json) | `tables sent: 005, 031, 030, 032, 049` | Add Table 056 sub-table 09 (MasterCard MIT/CIT category). |
| [TC-024567](../../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L350) (BR29_TS7_TC1) | 1 | `TABLE_005` | TD-TC-024567.json -> Variable Information Data Segment -> VariableInformationSection[0] | `021` | 021 |
| [TC-024577](../../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L360) (BR29_TS5_TC1) | 1 | `TABLE_030_MISSING` | [TD-TC-024577.json](../../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024577.json) | `tables sent: 005, 031` | Add Table 030 (10 digits, values from Appendix Q) for the certified terminal. |
| [TC-024577](../../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L360) (BR29_TS5_TC1) | 1 | `COF_INDICATORS_MISSING` | [TD-TC-024577.json](../../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024577.json) | `tables sent: 005, 031` | Add Table 032 sub-table 08 = 'C' (Credential on File); Table 049 sub-table 02 (Transaction Initiation Indicator 'C' or 'M'); Table 056 sub-table 09 (MasterCard MIT/CIT category). |
| [TC-024267](../../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L76) (BR29_TS3_TC12) | 2 | `FIELD_78` | [TD-TC-024267.step2.reversal.json](../../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024267.step2.reversal.json#L10) | `8001` | A value that meets: Transaction Type '8' = Purchase reversal; Card Type '001' = see Appendix E. |
| [TC-024300](../../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L105) (BR29_TS4_TC11) | 1 | `FIELD_78` | [TD-TC-024300.step1.purchase.json](../../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024300.step1.purchase.json#L10) | `0001` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E. |
| [TC-024300](../../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L105) (BR29_TS4_TC11) | 2 | `FIELD_78` | [TD-TC-024300.step2.reversal.json](../../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024300.step2.reversal.json#L10) | `8001` | A value that meets: Transaction Type '8' = Purchase reversal; Card Type '001' = see Appendix E. |
| [TC-024195](../../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L12) (BR29_TS1_TC13) | 1 | `FIELD_78` | [TD-TC-024195.step1.purchase.json](../../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024195.step1.purchase.json#L10) | `0001` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E. |
| [TC-024195](../../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L12) (BR29_TS1_TC13) | 2 | `FIELD_78` | [TD-TC-024195.step2.reversal.json](../../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024195.step2.reversal.json#L10) | `8001` | A value that meets: Transaction Type '8' = Purchase reversal; Card Type '001' = see Appendix E. |
| [TC-024333](../../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L134) (BR29_TS5_TC12) | 1 | `FIELD_78` | [TD-TC-024333.step1.purchase.json](../../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024333.step1.purchase.json#L10) | `0001` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E. |
| [TC-024333](../../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L134) (BR29_TS5_TC12) | 2 | `FIELD_78` | [TD-TC-024333.step2.reversal.json](../../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024333.step2.reversal.json#L10) | `8001` | A value that meets: Transaction Type '8' = Purchase reversal; Card Type '001' = see Appendix E. |
| … | | 6 more in the sheet (Findings, filter on D-09) | | | |

Scenarios: BR29_TS5 (7), BR29_TS1 (5), BR29_TS3 (2), BR29_TS4 (2), BR29_TS7 (2)

**How to check by hand:** Compare the failing field with the field the test case deliberately changes (flags DELIBERATE_CONSTRAINT_VIOLATION / method deliberate_violation_*).

**Fix:** Keep every other field valid so the decline can only come from the rule under test.

### 3.3 D-11 - Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)

**8 test cases, 17 findings, 15 test data files** - kind: Test data defect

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

- `FIELD_78` (TC-024396) - '3001' has Card Type '001', not 020 (Credit).
- `FIELD_105_13` (TC-024396) - 'FL  ' is not the CC bucket of a MasterCard Credit card.
- `FIELD_EMPTY` (TC-024219) - The field is empty, but the Approval Number is required on a cancellation.
- `COF_INDICATORS_MISSING` (TC-024321) - Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category).

| Test case | Step | Rule | Where (test data file / field) | Value | Expected / fix |
|---|---|---|---|---|---|
| [TC-024396](../../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L191) (BR29_TS7_TC11) | 1 | `FIELD_78` | [TD-TC-024396.step1.auth-only.json](../../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024396.step1.auth-only.json#L10) | `3001` | A value that meets: Transaction Type '3' = POS Authorization Only; Card Type '001' = see Appendix E. |
| [TC-024396](../../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L191) (BR29_TS7_TC11) | 3 | `FIELD_105_13` | [TD-TC-024396.step3.totals.json](../../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024396.step3.totals.json#L20) | `FL  ` | A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket. |
| [TC-024219](../../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L34) (BR29_TS1_TC35) | 1 | `FIELD_EMPTY` | [TD-TC-024219.json](../../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024219.json#L23) | `(empty)` | Populate Approval Number. |
| [TC-024321](../../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L124) (BR29_TS5_TC2) | 1 | `COF_INDICATORS_MISSING` | [TD-TC-024321.json](../../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024321.json) | `tables sent: 005, 031, 030, 032, 049` | Add Table 056 sub-table 09 (MasterCard MIT/CIT category). |
| [TC-024396](../../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L191) (BR29_TS7_TC11) | 2 | `FIELD_78` | [TD-TC-024396.step2.completion.json](../../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024396.step2.completion.json#L10) | `0001` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E. |
| [TC-024409](../../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L203) (BR29_TS8_TC10) | 1 | `FIELD_78` | [TD-TC-024409.step1.auth-only.json](../../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024409.step1.auth-only.json#L10) | `3001` | A value that meets: Transaction Type '3' = POS Authorization Only; Card Type '001' = see Appendix E. |
| [TC-024409](../../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L203) (BR29_TS8_TC10) | 2 | `FIELD_78` | [TD-TC-024409.step2.completion.json](../../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024409.step2.completion.json#L10) | `0001` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E. |
| [TC-024409](../../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L203) (BR29_TS8_TC10) | 3 | `FIELD_105_13` | [TD-TC-024409.step3.totals.json](../../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024409.step3.totals.json#L20) | `FL  ` | A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket. |
| [TC-024182](../../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L1) (BR29_TS1_TC2) | 1 | `FIELD_78` | [TD-TC-024182.step1.purchase.json](../../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024182.step1.purchase.json#L10) | `0001` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E. |
| [TC-024182](../../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L1) (BR29_TS1_TC2) | 2 | `FIELD_78` | [TD-TC-024182.step2.reversal.json](../../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024182.step2.reversal.json#L10) | `8001` | A value that meets: Transaction Type '8' = Purchase reversal; Card Type '001' = see Appendix E. |
| [TC-024212](../../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L28) (BR29_TS1_TC29) | 1 | `FIELD_78` | [TD-TC-024212.step1.purchase.json](../../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024212.step1.purchase.json#L10) | `0001` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E. |
| [TC-024212](../../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L28) (BR29_TS1_TC29) | 2 | `FIELD_105_13` | [TD-TC-024212.step2.totals.json](../../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024212.step2.totals.json#L20) | `FL  ` | A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket. |
| … | | 5 more in the sheet (Findings, filter on D-11) | | | |

Scenarios: BR29_TS1 (7), BR29_TS7 (3), BR29_TS8 (3), BR29_TS5 (2), BR29_TS13 (2)

**How to check by hand:** Open the field named in the finding and apply the ATL105 rule quoted with it.

**Fix:** Correct the value as stated in the finding.

### 3.4 D-16 - Follow-on step sends the keyed card's MMYY expiry instead of YYMM

**3 test cases, 3 findings, 3 test data files** - kind: Test data defect

Rules: `FIELD_12` (3).

ATL105:

- Section 10.1.8.2 Track Support Requirements, PDF p.94 (printed 10-15): "The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date (Storage format – YYMM)."
- Section 10.1.1.2 Track Support, PDF p.81 (printed 10-2): "All follow-up transactions should use truncated Track 2 or truncated Track 2 facsimile."

What is wrong (one example per kind of problem):

- `FIELD_12` (TC-024267) - Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '0229' (February 2029). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '2902'; the file repeats '0229', which read as YYMM is month '29' - not a valid month.
- `FIELD_12` (TC-024300) - Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '0130' (January 2030). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '3001'; the file repeats '0130', which read as YYMM is month '30' - not a valid month.
- `FIELD_12` (TC-024333) - Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '0829' (August 2029). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '2908'; the file repeats '0829', which read as YYMM is month '29' - not a valid month.

| Test case | Step | Rule | Where (test data file / field) | Value | Expected / fix |
|---|---|---|---|---|---|
| [TC-024267](../../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L76) (BR29_TS3_TC12) | 2 | `FIELD_12` | [TD-TC-024267.step2.reversal.json](../../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024267.step2.reversal.json#L15) | `0229` | A value that meets: Follow-on transaction: expiry as YYMM only (original MMYY 0229 -> 2902). |
| [TC-024300](../../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L105) (BR29_TS4_TC11) | 2 | `FIELD_12` | [TD-TC-024300.step2.reversal.json](../../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024300.step2.reversal.json#L15) | `0130` | A value that meets: Follow-on transaction: expiry as YYMM only (original MMYY 0130 -> 3001). |
| [TC-024333](../../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L134) (BR29_TS5_TC12) | 2 | `FIELD_12` | [TD-TC-024333.step2.reversal.json](../../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024333.step2.reversal.json#L15) | `0829` | A value that meets: Follow-on transaction: expiry as YYMM only (original MMYY 0829 -> 2908). |

Scenarios: BR29_TS3 (1), BR29_TS4 (1), BR29_TS5 (1)

**How to check by hand:** Open the follow-on step file (reversal, time-out reversal, cancellation, void, completion) and read CardDiscretionaryBlockData: it repeats the original's MMYY expiry (e.g. 0131 = January 2031). A follow-on transaction is formatted from stored card data as Account Number = YYMM (3101).

**Fix:** Send the expiry as YYMM in every follow-on step: swap month and year of the original's MMYY.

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

- `X_NEG_PREMISE` (TC-024577) - PDF p.561 (printed Appendix I-12) does not mention Enhanced Fleet Request at all. The test case's own citation for p.561 (spec_basis, ATL105) reads "Indicates suspected fraud in an eCommerce or card not present transaction. It is sent only in a purchase reversal transaction request." - it says nothing about Enhanced Fleet Request. Section 11.1 lists Segment 145 as conditional (C): it is sent only when the transaction needs its data, and nothing in this MasterCard Credit test needs it - so leaving it out is correct and BUYPASS has no reason to decline.
- `X_NEG_PREMISE` (TC-024218) - ATL105 Section 10.1.2 lists Mail/Phone Reversal among the point-of-sale transactions supported for credit card processing.

| Test case | Step | Rule | Where (test data file / field) | Value | Expected / fix |
|---|---|---|---|---|---|
| [TC-024577](../../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L360) (BR29_TS5_TC1) | - | `X_NEG_PREMISE` | test case test_objective | `Enhanced Fleet Request (segment 145) omi… requires it` | Remove the test or rewrite it around a rule ATL105 states. |
| [TC-024218](../../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L33) (BR29_TS1_TC34) | - | `X_NEG_PREMISE` | test case test_objective | `Single rule broken: Mail/Phone Reversal … -> declined` | Remove or rewrite the test around a rule ATL105 states. |

Scenarios: BR29_TS5 (1), BR29_TS1 (1)

**How to check by hand:** Read the test objective, then the cited ATL105 rule: the transaction/field is supported or required.

**Fix:** Remove the test or rewrite it around a rule ATL105 states.

### 4.2 C-04 - Expected Response Code not stated for a step, or several codes accepted

**3 test cases, 3 findings** - kind: Test case issue to correct

Rules: `EXPECTED_RESPONSE_OPEN` (3).

ATL105:

- Element 83 Response Code (Chapter 13), PDF p.404 (printed 13-64): "0 Approved—Purchase/Capture"
- Element 83 Response Code (Chapter 13), PDF p.404 (printed 13-64): "2 Approved—Authorization only"

What is wrong (one example per kind of problem):

- `EXPECTED_RESPONSE_OPEN` (TC-024182) - The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns.
- `EXPECTED_RESPONSE_OPEN` (TC-024219) - The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the cancellation step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns.
- `EXPECTED_RESPONSE_OPEN` (TC-024472) - The expected response is left open ('?'), so a run cannot pass or fail on the Response Code. Element 83 has a separate approval code for each kind of transaction.

| Test case | Step | Rule | Where (test data file / field) | Value | Expected / fix |
|---|---|---|---|---|---|
| [TC-024182](../../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L1) (BR29_TS1_TC2) | - | `EXPECTED_RESPONSE_OPEN` | test case expected_response.response_code (step 2) | `any of 0, 2` | State the one expected Response Code for this transaction type (from BUYPASS or a reference run). |
| [TC-024219](../../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L34) (BR29_TS1_TC35) | - | `EXPECTED_RESPONSE_OPEN` | test case expected_response.response_code (step 1) | `any of 0, 2` | State the one expected Response Code for this transaction type (from BUYPASS or a reference run). |
| [TC-024472](../../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L262) (BR29_TS13_TC8) | - | `EXPECTED_RESPONSE_OPEN` | test case step 1 expected_response | `? (FLAG)` | State the expected Response Code for this transaction type (from BUYPASS or a reference run). |

Scenarios: BR29_TS1 (2), BR29_TS13 (1)

**How to check by hand:** Open tx_legs[i].expect / steps[i].expected_response: no response_code value; or expected_response.response_code.acceptable_values lists several approval codes (e.g. 0 and 2) for a non-totals step. Approved-Totals codes 5/6/B/D/N/W for a Totals Request are accepted (Element 83, p.404-405).

**Fix:** State the expected Response Code (from BUYPASS or a reference run).

## 5. Citation issues (the ATL105 text quoted in the test cases)

### 5.1 Q-03 - Quote is not word-for-word

**3 test cases, 3 findings** - kind: Citation issue

Rules: `QUOTE_PARAPHRASED` (3).

ATL105:

- Element 121 Partial Approval Indicator (Chapter 13), PDF p.440 (printed 13-100): "This value indicates that the Merchant supports credit/debit/fleet Partial Approval transactions."

What is wrong (one example per kind of problem):

- `QUOTE_PARAPHRASED` (TC-024567) - The test case quotes "Partial Approval Indicator: N max 1" for p.440. Not word-for-word: all its words are on the cited page, but not in this form.
- `QUOTE_PARAPHRASED` (TC-024577) - The test case quotes "Cash Advance Var. Max 9 Maximum dollar amount the host should return for the Limit cash advance limit. Decimal point should be included." for p.297. Not word-for-word: all its words are on the cited page, but not in this form.
- `QUOTE_PARAPHRASED` (TC-024321) - The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form.

| Test case | Step | Rule | Where (test data file / field) | Value | Expected / fix |
|---|---|---|---|---|---|
| [TC-024567](../../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L350) (BR29_TS7_TC1) | - | `QUOTE_PARAPHRASED` | test case spec_basis | `Partial Approval Indicator: N max 1` | Quote the text exactly as it appears: "This value indicates that the Merchant supports credit/debit/fleet Partial Approval transactions.". |
| [TC-024577](../../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L360) (BR29_TS5_TC1) | - | `QUOTE_PARAPHRASED` | test case spec_basis | `Cash Advance Var. Max 9 Maximum dollar a…be included.` | Quote the text exactly as it appears on the page. |
| [TC-024321](../../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L124) (BR29_TS5_TC2) | - | `QUOTE_PARAPHRASED` | test case spec_basis | `stored credential POS Entry Mode value of '10'` | Quote the text exactly as it appears on the page. |

Scenarios: BR29_TS5 (2), BR29_TS7 (1)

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

What is wrong (one example per kind of problem):

- `TERMINAL_PLACEHOLDER` (TC-024267) - The test case flags the merchant as a placeholder (MERCHANT_PLACEHOLDER), so 'JX41894821001' was generated, not assigned by BUYPASS. Its State Code (positions 3-4) '41' = Oregon (OR), United States.

| Test case | Step | Rule | Where (test data file / field) | Value | Expected / fix |
|---|---|---|---|---|---|
| [TC-024267](../../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L76) (BR29_TS3_TC12) | - | `TERMINAL_PLACEHOLDER` | Standard Message Data Segment -> TerminalIdentifier (every step) | `JX41894821001` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. |
| [TC-024300](../../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L105) (BR29_TS4_TC11) | - | `TERMINAL_PLACEHOLDER` | Standard Message Data Segment -> TerminalIdentifier (every step) | `JX41894821001` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. |
| [TC-024195](../../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L12) (BR29_TS1_TC13) | - | `TERMINAL_PLACEHOLDER` | Standard Message Data Segment -> TerminalIdentifier (every step) | `JX41894821001` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. |
| [TC-024333](../../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L134) (BR29_TS5_TC12) | - | `TERMINAL_PLACEHOLDER` | Standard Message Data Segment -> TerminalIdentifier (every step) | `JX41894821001` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. |
| [TC-024567](../../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L350) (BR29_TS7_TC1) | - | `TERMINAL_PLACEHOLDER` | Standard Message Data Segment -> TerminalIdentifier (every step) | `JX41894821001` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. |
| [TC-024577](../../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L360) (BR29_TS5_TC1) | - | `TERMINAL_PLACEHOLDER` | Standard Message Data Segment -> TerminalIdentifier (every step) | `JX41894821001` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. |
| [TC-024396](../../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L191) (BR29_TS7_TC11) | - | `TERMINAL_PLACEHOLDER` | Standard Message Data Segment -> TerminalIdentifier (every step) | `JX41894821001` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. |
| [TC-024409](../../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L203) (BR29_TS8_TC10) | - | `TERMINAL_PLACEHOLDER` | Standard Message Data Segment -> TerminalIdentifier (every step) | `JX41894821001` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. |
| [TC-024218](../../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L33) (BR29_TS1_TC34) | - | `TERMINAL_PLACEHOLDER` | Standard Message Data Segment -> TerminalIdentifier (every step) | `JX41894821001` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. |
| [TC-024182](../../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L1) (BR29_TS1_TC2) | - | `TERMINAL_PLACEHOLDER` | Standard Message Data Segment -> TerminalIdentifier (every step) | `JX41894821001` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. |
| [TC-024212](../../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L28) (BR29_TS1_TC29) | - | `TERMINAL_PLACEHOLDER` | Standard Message Data Segment -> TerminalIdentifier (every step) | `JX41894821001` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. |
| [TC-024219](../../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L34) (BR29_TS1_TC35) | - | `TERMINAL_PLACEHOLDER` | Standard Message Data Segment -> TerminalIdentifier (every step) | `JX41894821001` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. |
| … | | 4 more in the sheet (Findings, filter on I-01) | | | |

Scenarios: BR29_TS1 (7), BR29_TS5 (3), BR29_TS7 (2), BR29_TS3 (1), BR29_TS4 (1), BR29_TS8 (1), BR29_TS13 (1)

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

- `TOTALS_VERSION_PLACEHOLDER` (TC-024396) - ATL105 requires the device's hardware, software and firmware versions on a Totals Request. The test case generated random values, so they do not identify a certified device.

| Test case | Step | Rule | Where (test data file / field) | Value | Expected / fix |
|---|---|---|---|---|---|
| [TC-024396](../../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L191) (BR29_TS7_TC11) | 3 | `TOTALS_VERSION_PLACEHOLDER` | [TD-TC-024396.step3.totals.json](../../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024396.step3.totals.json) | `HC5LYQDI, 3NC5IS2L, LIRIL8AJ` | Use the versions of the certified device that runs the test. |
| [TC-024409](../../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L203) (BR29_TS8_TC10) | 3 | `TOTALS_VERSION_PLACEHOLDER` | [TD-TC-024409.step3.totals.json](../../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024409.step3.totals.json) | `PHN4FCDB, 02IE7BV0, GIWR28RV` | Use the versions of the certified device that runs the test. |
| [TC-024212](../../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L28) (BR29_TS1_TC29) | 2 | `TOTALS_VERSION_PLACEHOLDER` | [TD-TC-024212.step2.totals.json](../../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024212.step2.totals.json) | `JPK2BEED, B6N7VFDX, IQ1O0EKG` | Use the versions of the certified device that runs the test. |
| [TC-024472](../../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L262) (BR29_TS13_TC8) | 2 | `TOTALS_VERSION_PLACEHOLDER` | [TD-TC-024472.step2.totals.json](../../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024472.step2.totals.json) | `DWEU5K1O, 1FTK8EOH, 2EI2XUIZ` | Use the versions of the certified device that runs the test. |

Scenarios: BR29_TS7 (1), BR29_TS8 (1), BR29_TS1 (1), BR29_TS13 (1)

**How to check by hand:** Hardware/Software/Firmware Version hold random strings.

**Fix:** Client to supply the versions of the certified device.

### 6.3 I-12 - Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value)

**1 test case, 1 finding, 1 test data file** - kind: Awaiting client input / run-time value

Rules: `KB_DECLARED_STAND_IN` (1).

What is wrong (one example per kind of problem):

- `KB_DECLARED_STAND_IN` (TC-024201) - Declared stand-in: test_data_meta/TD-TC-024201.meta.json lists EncryptedPINBlockData = '4D92AA51ABFA93EF0BC6AC53B862EDCC34D1' as awaiting_client_value (replaced by DUKPT KSN + PIN block from the client's online-PIN test card and key (p.382)). The validator reported D-06 X_TD_DIFFERS_FROM_TC: Encrypted PIN Block Data is sent although the test case omits it - The test case leaves Encrypted PIN Block Data out (method awaiting_client_value), but the file sends '4D92AA51ABFA93EF0BC6AC53B862EDCC34D1'.

| Test case | Step | Rule | Where (test data file / field) | Value | Expected / fix |
|---|---|---|---|---|---|
| [TC-024201](../../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L17) (BR29_TS1_TC18) | 1 | `KB_DECLARED_STAND_IN` | [TD-TC-024201.json](../../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024201.json#L16) | `4D92AA51ABFA93EF0BC6AC53B862EDCC34D1` | Client to supply the value; recalculate the segment length when it is filled in. |

Scenarios: BR29_TS1 (1)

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

- `X_NEG_RANDOM_TERMINAL` (TC-024196) - Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule.

| Test case | Step | Rule | Where (test data file / field) | Value | Expected / fix |
|---|---|---|---|---|---|
| [TC-024196](../../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L13) (BR29_TS1_TC14) | 2 | `X_NEG_RANDOM_TERMINAL` | [TD-TC-024196.step2.reversal.json](../../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024196.step2.reversal.json#L9) | `JX41894821002` | Use a second real terminal of the same merchant. |

Scenarios: BR29_TS1 (1)

**How to check by hand:** Read the follow-on step's Terminal Identifier: method deliberate_violation_missing_carry, a generated value.

**Fix:** Use a second real terminal of the same merchant so the decline proves the same-device rule.

### 7.2 S-01 - Expiry format for stored credentials (entry mode 10) not stated

**3 test cases, 3 findings** - kind: To confirm with BUYPASS / SME

Rules: `COF_EXPIRY_FORMAT` (3).

ATL105:

- Element 12 Card Discretionary Block Data (Chapter 13), PDF p.372 (printed 13-32): "For a card whose number has been manually entered, the expiration date is in MMYY format"
- Section 10.1.8.2 Track Support Requirements, PDF p.94 (printed 10-15): "The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date (Storage format – YYMM)."

What is wrong (one example per kind of problem):

- `COF_EXPIRY_FORMAT` (TC-024333) - The stored-credential steps send the expiry as MMYY, the format for manually entered cards. ATL105 also says that card data the merchant stored is sent as Account Number = YYMM. Entry mode 10 uses stored credentials, and the spec does not say which of the two applies.

| Test case | Step | Rule | Where (test data file / field) | Value | Expected / fix |
|---|---|---|---|---|---|
| [TC-024333](../../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L134) (BR29_TS5_TC12) | - | `COF_EXPIRY_FORMAT` | Card Discretionary Block Data (entry mode 10 steps) | `0829` | Confirm the expiry format for entry mode 10 with BUYPASS. |
| [TC-024577](../../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L360) (BR29_TS5_TC1) | - | `COF_EXPIRY_FORMAT` | Card Discretionary Block Data (entry mode 10 steps) | `0631` | Confirm the expiry format for entry mode 10 with BUYPASS. |
| [TC-024321](../../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L124) (BR29_TS5_TC2) | - | `COF_EXPIRY_FORMAT` | Card Discretionary Block Data (entry mode 10 steps) | `1030` | Confirm the expiry format for entry mode 10 with BUYPASS. |

Scenarios: BR29_TS5 (3)

**How to check by hand:** See finding text.

**Fix:** Confirm with BUYPASS.

### 7.3 S-02 - Totals: Authorization Only (AO) bucket after the flow

**2 test cases, 2 findings, 2 test data files** - kind: To confirm with BUYPASS / SME

Rules: `TOTALS_AO_BUCKET` (2).

ATL105:

- Section 9.2 Local Totals, PDF p.72 (printed 9-8): "The grand total includes all transactions except the non-financial transactions grouped in the following categories: • AO—Authorization only"
- Section 12.6 Totals Data Segment, PDF p.237 (printed 12-20): "Field Nos. 15–17 are sent up to a maximum of 18 times—once for each of the following card types—in the order shown and only when data occurs for a card type."

What is wrong (one example per kind of problem):

- `TOTALS_AO_BUCKET` (TC-024396) - Section 12.6 lists Preauthorization (AO) as bucket 4, and the grand total leaves the AO bucket out. This flow has an approved Authorization Only, but only the FL bucket is sent. ATL105 says cancellations subtract from the AO bucket; it does not say whether a completed authorization stays in it.

| Test case | Step | Rule | Where (test data file / field) | Value | Expected / fix |
|---|---|---|---|---|---|
| [TC-024396](../../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L191) (BR29_TS7_TC11) | 3 | `TOTALS_AO_BUCKET` | [TD-TC-024396.step3.totals.json](../../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024396.step3.totals.json) | `FL  ` | Confirm with BUYPASS whether the AO bucket is sent after the authorization is completed. |
| [TC-024409](../../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L203) (BR29_TS8_TC10) | 3 | `TOTALS_AO_BUCKET` | [TD-TC-024409.step3.totals.json](../../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024409.step3.totals.json) | `FL  ` | Confirm with BUYPASS whether the AO bucket is sent after the authorization is completed. |

Scenarios: BR29_TS7 (1), BR29_TS8 (1)

**How to check by hand:** See finding text.

**Fix:** Confirm with BUYPASS.

### 7.4 S-06 - Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts

**1 test case, 1 finding, 1 test data file** - kind: To confirm with BUYPASS / SME

Rules: `TOTALS_NEGATIVE_NET` (1).

ATL105:

- Section 9.2 Local Totals, PDF p.72 (printed 9-8): "A Merchandise Return increases the count and decreases the dollar amount for the corresponding category as well as the grand total."
- Element 15 Card Type Total Amount (Chapter 13), PDF p.374 (printed 13-34): "Fixed length of eight digits with two assumed decimal places"

What is wrong (one example per kind of problem):

- `TOTALS_NEGATIVE_NET` (TC-024472) - Section 9.2: a Merchandise Return increases the count and decreases the dollar amount, so the card bucket nets to count 00001 and amount -$15.00. Card Type Total Amount (Element 15) is a fixed-length unsigned 8-digit amount and ATL105 does not say how a negative net amount is sent; the file sends 00000000.

| Test case | Step | Rule | Where (test data file / field) | Value | Expected / fix |
|---|---|---|---|---|---|
| [TC-024472](../../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L262) (BR29_TS13_TC8) | 2 | `TOTALS_NEGATIVE_NET` | [TD-TC-024472.step2.totals.json](../../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024472.step2.totals.json) | `count 00001, amount 00000000, grand total 00000000` | Confirm with BUYPASS how a negative net amount is reported in the Totals Request. |

Scenarios: BR29_TS13 (1)

**How to check by hand:** Open the Totals Request file: count 00001 is right (a return increases the count), the amount nets to minus the return amount, and the file sends 00000000.

**Fix:** Confirm with BUYPASS how a negative net amount is reported in the Totals Request.

## 8. Negative tests - intended violations (correct)

7 negative test cases break their rule as designed (7 findings). They are not defects; check that each test breaks only that rule.

| Rule | Findings | Example |
|---|---:|---|
| `LINK_SEQUENCENUMBER` | 4 | TC-024267 step 2: Step 2: same sequence number as the original - check failed - Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined |
| `FIELD_121` | 1 | TC-024567 step 1: Partial Approval Indicator is not valid - Partial Approval Indicator one byte over its documented maximum length (1) |
| `FIELD_EMPTY` | 1 | TC-024218 step 1: Approval Number is empty - There is no original transaction, so there is no Approval Number to copy. |
| `LINK_TERMINALIDENTIFIER` | 1 | TC-024196 step 2: Step 2: same terminal as the original - check failed - Single rule broken: Purchase/Capture -> Purchase Reversal with Terminal Identifier not matching the original -> declined |

## 9. AI validator rules that did not apply to this run (value checked - correct)

| Rule | Findings | Test cases | Why the value is correct |
|---|---:|---:|---|

Replaced by the extended checks for this run: `SAME_REQUEST_AS_OTHER_TC` (compared only Segment 100 and Tables 005/031, so test cases with extra segments looked identical) and `EXTRA_SEGMENTS` (the trained validator did not read segments 101-153; section 2 point 2 now checks them).

Run-wide checks (all 378 test cases of the run were validated so that these checks see every test case): 12 single-step test cases send the same request as an earlier test case (all segments compared); 374 new transactions checked for a unique Sequence Number per terminal, 0 duplicate(s).

## 10. Result per scenario

| Scenario | Name | Context | Test cases | FAIL | BLOCKED | REVIEW | PASS | DEVICE | Main defects |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| BR29_TS1 | Purchase/Capture – Magnetic Stripe | GENERAL | 7 | 7 | 0 | 0 | 0 | 0 | D-11 (7), D-09 (5), C-02 (1) |
| BR29_TS3 | Purchase/Capture – Manual / Keyed | GENERAL | 1 | 1 | 0 | 0 | 0 | 0 | D-09 (2), D-16 (1) |
| BR29_TS4 | Purchase/Capture – Chip Fallback | GENERAL | 1 | 1 | 0 | 0 | 0 | 0 | D-09 (2), D-16 (1) |
| BR29_TS5 | Purchase/Capture – Credential on File | CARD_NOT_PRESENT-0100 | 3 | 3 | 0 | 0 | 0 | 0 | D-09 (7), D-11 (2), D-16 (1) |
| BR29_TS7 | Authorization Only – Magnetic Stripe | GENERAL | 2 | 2 | 0 | 0 | 0 | 0 | D-11 (3), D-09 (2), D-01 (1) |
| BR29_TS8 | Authorization Only – Contactless Magnetic Stripe | GENERAL | 1 | 1 | 0 | 0 | 0 | 0 | D-11 (3), D-01 (1) |
| BR29_TS13 | Merchandise Return – Magnetic Stripe | GENERAL | 1 | 1 | 0 | 0 | 0 | 0 | D-11 (2) |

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
| APPG-S | Appendix G. Valid Transaction Type Codes | 546 | Appendix G-2 | S Cancellation Cancels a stored value card, credit Authorization Only transaction, and debit Authorization Only transaction. |
| APPI-005 | Appendix I. Variable Information Data Layouts - Point-of-Service Entry Mode Information (Table 005) | 555 | Appendix I-6 | Point-of-Service Entry Mode Information |
| APPI-030 | Appendix I. Variable Information Data Layouts - POS Condition Code (Table 030) | 568 | Appendix I-19 | Required for all EMV transactions, all internet based transactions (Ex: Mobile Commerce, ecommerce and In App), and all Credential on File transactions. |
| APPI-031 | Appendix I. Variable Information Data Layouts - Point-of-Service Terminal Capability Codes (Table 031) | 569 | Appendix I-20 | Terminal Capability values must be populated for all transactions |
| APPI-031-12 | Appendix I. Variable Information Data Layouts - Point-of-Service Terminal Capability Codes (Table 031) | 569 | Appendix I-20 | 12 = Hybrid Integrated Circuit Card Reader (Contact Chip & Contactless Chip) Capabilities |
| APPI-032-08 | Appendix I. Variable Information Data Layouts - POS Additional Information (Table 032), Sub Table 08 | 575 | Appendix I-26 | It is merchant’s responsibility to send the indicator as Initial (“I”) or Subsequent Credential on File (“C”) from the terminal for all COF transactions (Authorization, Completion, Cancellation, Reversal etc.). |
| APPI-049-02 | Appendix I. Variable Information Data Layouts - Merchant Supplementary Data (Table 049), Sub Table 02 | 589 | Appendix I-40 | This field is required for all subsequent Credential on File transactions. |
| APPJ-01 | Appendix J. Valid Point-of-Service Entry Mode Codes | 638 | Appendix J-1 | 01 Manual/keyed |
| APPJ-02 | Appendix J. Valid Point-of-Service Entry Mode Codes | 638 | Appendix J-1 | 02 Magnetic stripe read with partial track data |
| APPJ-10 | Appendix J. Valid Point-of-Service Entry Mode Codes | 638 | Appendix J-1 | 10 Credential on file |
| APPJ-79 | Appendix J. Valid Point-of-Service Entry Mode Codes | 638 | Appendix J-1 | 79 Contact and Contactless chip fallback to manual |
| APPJ-90 | Appendix J. Valid Point-of-Service Entry Mode Codes | 638 | Appendix J-1 | 90 Magnetic stripe read with full track data |
| APPJ-91 | Appendix J. Valid Point-of-Service Entry Mode Codes | 638 | Appendix J-1 | 91 Full contactless magnetic stripe read with track data |
| APPJ-PERSIST | Appendix J. Valid Point-of-Service Entry Mode Codes | 638 | Appendix J-1 | These transactions will use the same PAN Entry Mode code as their corresponding original Purchase or Authorization transaction |
| APPJ-PIN1 | Appendix J. Valid Point-of-Service Entry Mode Codes | 639 | Appendix J-2 | 1 PIN entry capability (including both EMV Contact and Contactless) |
| APPQ | Appendix Q. Valid National Point-of-Service Condition Codes | 690 | Appendix Q-1 | This appendix lists valid entries for Variable Information (Element No. 113), Table ID 030 The National Point-of-Service Condition Codes data element contains the following elements: • Terminal Class (Position Nos. 1–3) • Presentation Type (Position Nos. 4–7) • Security Condition (Position No. 8) • Terminal Type (Position Nos. 9–10) |
| APPQ-010-04 | Appendix Q. Valid National Point-of-Service Condition Codes | 693 | Appendix Q-4 | 010 04 Attended on premise Card acceptor-operated ECR |
| APPQ-CLASS | Appendix Q. Valid National Point-of-Service Condition Codes | 691 | Appendix Q-2 | Position No. 1 Value Description 0 Attended 1 Unattended 2–7 Reserved for national use 8–9 Reserved for private use Position No. 2 Value Description 0 Customer-operated 1 Card acceptor-operated 2 Administrative 3–7 Reserved for national use 8–9 Reserved for private use Position No. 3 Value Description 0 On premise 1 Off premise |
| APPQ-PRES | Appendix Q. Valid National Point-of-Service Condition Codes | 696 | Appendix Q-7 | Position Nos. 4–7 Presentation Type Description 0000 Customer and card present 0100 Customer present; card not present 1000 Customer not present; card present 1100 Customer not present; card not present 2100 Mail and/or telephone order 8800 Preauthorized purchase |
| APPQ-SEC | Appendix Q. Valid National Point-of-Service Condition Codes | 696 | Appendix Q-7 | Security Condition Value Description 0 No security concern 1 Suspected fraud 2 Identification verified 3 Electronic commerce transaction with digital signature |
| APPQ-TYPE | Appendix Q. Valid National Point-of-Service Condition Codes | 692 | Appendix Q-3 | Value Description 00 Administrative terminal 01 Point-of-service terminal 02 ATM 03 Home terminal 04 ECR 05 Dial terminal 06 Traveler's check machine 07 Fuel machine |
| EL102 | Element 102 Terminal Identifier (Chapter 13) | 417 | 13-77 | The Terminal Identifier must be assigned by and set up at BUYPASS. |
| EL102-STATE | Element 102 Terminal Identifier (Chapter 13) | 417 | 13-77 | State Code (Pos. Nos. 3–4) Any valid 2-character State Code (ANSI® Code). |
| EL105 | Element 105 Totals Date (Chapter 13) | 419 | 13-79 | Fixed length of six digits |
| EL111 | Element 111 Variable Information Indicator (Chapter 13) | 422 | 13-82 | Fixed length of 3 alphanumeric characters |
| EL12 | Element 12 Card Discretionary Block Data (Chapter 13) | 372 | 13-32 | For a card whose number has been manually entered, the expiration date is in MMYY format |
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
| S10.1.1.3 | Section 10.1.1.3 Manual Entry | 81 | 10-2 | If unable to read the magnetic strip after three attempts, the device should prompt for manual entry of the Account Number and Expiration Date (Format: MMYY). |
| S10.1.2-LIST | Section 10.1.2 Supported Transaction Types | 83 | 10-4 | The following point-of-sale transactions are supported for credit card processing: Purchase/Capture Purchase Reversal Authorization Only Merchandise Return Time-out Reversal Mail/Phone Purchase Mail/Phone Authorization Only Mail/Phone Reversal |
| S10.1.2.1-SEQ | Section 10.1.2.1 Partial Approval Transaction | 84 | 10-5 | The Sequence Number must be the Sequence Number contained in the original transaction request. |
| S10.1.2.2 | Section 10.1.2.2 Authorization Only Reversal Transaction | 85 | 10-6 | Element No. 5 (Approval Number)—present in the original transaction—must be present and identical in the Authorization Only Reversal transaction. |
| S10.1.8.2 | Section 10.1.8.2 Track Support Requirements | 94 | 10-15 | The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date (Storage format – YYMM). |
| S10.13.2.4.2-MC | Section 10.13.2.4.2 Stored Credential Use Cases | 144 | 10-65 | Table ID 56 (Stored Credentials Transaction Additional Data), Sub Table ID 09 (MIT/CIT category and subcategory data) used to indicate category and subcategory data for Cardholder initiated transaction (CIT) and Merchant initiated transactions (MIT) for MasterCard card type. |
| S10.14.3-ONLINE | Section 10.14.3 EMV PIN (Personal Identification Number) Processing | 162 | 10-83 | Online PIN: This is applicable for credit or debit transactions, in which the PIN is electronically sent to and validated by the card issuer. |
| S11.1-145 | Section 11.1 Financial Transactions (Data Section No. 3) | 168 | 11-5 | 145 Enhanced Fleet Request Segment 999 C Contains data that applies to enhanced fleet offerings. |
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

Regenerate: `python knowledge_base/atl105_kb.py validate-run --run C:\Users\F5QGZOJ\Downloads\65_BR_dump_27_11\acormida_bp_paypoint_fleet --out "C:\Users\F5QGZOJ\OneDrive - Fiserv Corp\Desktop\TestAISol\core-auth-ai-validation-framework\regression-artifact-validator\65_BR_dump_27_11_output\acormida_bp_paypoint_fleet" --label 65BR-27-11 --compare-to mastercard_Credit_27_11_24:main:20261127-171107-62a3bc`.

