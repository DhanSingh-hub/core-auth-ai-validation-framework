# ATL105 validation of 15 test cases of the run and their 28 test data files

**Run:** [eca_telecheck_debit_proprietary](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/) (MasterCard Credit run of 27 Nov 2026), build `atl105-full-generated-10babe84cd`  
**Specification:** BUYPASS Platform ATL105 Message Format Specifications, release 2026-4 (October 09, 2026). The attached PDF (`BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-4 (1).pdf`) is byte-identical (SHA-256) to the 2026-4 PDF whose text the validator reads, so every page number below can be opened in that PDF.  
**PDF p.** = page number in the PDF viewer; **printed** = page number in the ATL105 page footer.

ATL105 result of each test case, every segment and field: [TC-026290](TC-026290.md), [TC-026320](TC-026320.md), [TC-026228](TC-026228.md), [TC-026350](TC-026350.md), [TC-026641](TC-026641.md), [TC-026643](TC-026643.md), [TC-026439](TC-026439.md), [TC-026452](TC-026452.md), [TC-026217](TC-026217.md), [TC-026244](TC-026244.md), [TC-026248](TC-026248.md), [TC-026340](TC-026340.md), [TC-026229](TC-026229.md), [TC-026509](TC-026509.md), [TC-026536](TC-026536.md). Detailed step-by-step guides for 5 test cases: [TC-026290](../Manual%20Validation/TC-026290-Manual-Validation.md), [TC-026320](../Manual%20Validation/TC-026320-Manual-Validation.md), [TC-026228](../Manual%20Validation/TC-026228-Manual-Validation.md), [TC-026350](../Manual%20Validation/TC-026350-Manual-Validation.md), [TC-026641](../Manual%20Validation/TC-026641-Manual-Validation.md).

## 1. Result at a glance

| Result | Test cases | Meaning |
|---|---:|---|
| **FAIL** | 15 | At least one test data or test case defect that must be fixed |
| **BLOCKED** | 0 | No defect, but a client value or a run-time value is still missing |
| **REVIEW** | 0 | No defect; a citation must be corrected or a point confirmed with BUYPASS |
| **PASS** | 0 | Nothing found |
| **DEVICE** | 0 | Device-only test: no message to BUYPASS; only its ATL105 citations could be checked |
| Total | 15 | 15 send a message to BUYPASS (28 test data files); 0 are device-only or have no test data |

Findings by kind (a test case can have several):

| Kind | Findings | Test cases | Effect on the result |
|---|---:|---:|---|
| Test data defect | 38 | 15 | FAIL |
| Test case issue to correct | 3 | 3 | REVIEW |
| Citation issue | 3 | 3 | REVIEW |
| Awaiting client input / run-time value | 67 | 15 | BLOCKED |
| To confirm with BUYPASS / SME | 8 | 8 | REVIEW |
| Intended violation of a negative test (correct) | 8 | 8 | none |
| AI validator rule not applicable - value checked and correct | 1 | 1 | none |
| Information | 10 | 10 | none |

Data segments in the test data: 100 (24 files), 105 (4 files), 111 (24 files).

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

- `TOTALS_FLOW_MISMATCH` (TC-026439) - Section 9.2 counts each approved transaction into its card bucket: step 1 auth only $15.00: Authorization Only - AO bucket, not in the grand total; step 2 completion $15.00: count +1, amount +$15.00. Card Type Total Amount should be 00001500 ($15.00), the file has 00000000; Grand Total should be 00001500, the file has 00000000.

| Test case | Step | Rule | Where (test data file / field) | Value | Expected / fix |
|---|---|---|---|---|---|
| [TC-026439](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L202) (BR34_TS9_TC10) | 3 | `TOTALS_FLOW_MISMATCH` | [TD-TC-026439.step3.totals.json](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026439.step3.totals.json) | `count 00001, amount 00000000, grand total 00000000` | Count 00001, amount 00001500, grand total 00001500 |
| [TC-026452](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L213) (BR34_TS10_TC9) | 3 | `TOTALS_FLOW_MISMATCH` | [TD-TC-026452.step3.totals.json](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026452.step3.totals.json) | `count 00001, amount 00000000, grand total 00000000` | Count 00001, amount 00001500, grand total 00001500 |

Scenarios: BR34_TS9 (1), BR34_TS10 (1)

**How to check by hand:** Open the Totals Request file, read CardLabel / CardTypeTotalCount / CardTypeTotalAmount / GrandTotal and recompute them from the earlier steps of the same test case (Section 9.2).

**Fix:** Compute the totals from the approved steps of the flow; an Authorization Only goes to the AO bucket and is left out of the grand total; a bucket with net count 0 is not sent; count and amount must agree.

### 3.2 D-09 - A negative test breaks more than the one rule it is meant to break

**8 test cases, 17 findings, 13 test data files** - kind: Test data defect

Rules: `FIELD_78` (12), `COF_INDICATORS_MISSING` (3), `TABLE_030_MISSING` (1), `TABLE_005` (1).

ATL105:

- Element 78 Prompt Code (Chapter 13), PDF p.400 (printed 13-60): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)."
- Appendix G. Valid Transaction Type Codes, PDF p.545 (printed Appendix G-1): "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion"
- Appendix E. Valid Card Type Codes, PDF p.521 (printed Appendix E-4): "020 Credit Credit"
- Appendix I. Variable Information Data Layouts - POS Additional Information (Table 032), Sub Table 08, PDF p.575 (printed Appendix I-26): "It is merchant’s responsibility to send the indicator as Initial (“I”) or Subsequent Credential on File (“C”) from the terminal for all COF transactions (Authorization, Completion, Cancellation, Reversal etc.)."
- Appendix I. Variable Information Data Layouts - Merchant Supplementary Data (Table 049), Sub Table 02, PDF p.589 (printed Appendix I-40): "This field is required for all subsequent Credential on File transactions."
- Section 10.13.2.4.2 Stored Credential Use Cases, PDF p.144 (printed 10-65): "Table ID 56 (Stored Credentials Transaction Additional Data), Sub Table ID 09 (MIT/CIT category and subcategory data) used to indicate category and subcategory data for Cardholder initiated transaction (CIT) and Merchant initiated transactions (MIT) for MasterCard card type."
- Appendix J. Valid Point-of-Service Entry Mode Codes, PDF p.638 (printed Appendix J-1): "10 Credential on file"
- Appendix I. Variable Information Data Layouts - POS Condition Code (Table 030), PDF p.568 (printed Appendix I-19): "Required for all EMV transactions, all internet based transactions (Ex: Mobile Commerce, ecommerce and In App), and all Credential on File transactions."
- Appendix I. Variable Information Data Layouts - Point-of-Service Entry Mode Information (Table 005), PDF p.555 (printed Appendix I-6): "Point-of-Service Entry Mode Information"
- Appendix J. Valid Point-of-Service Entry Mode Codes, PDF p.638 (printed Appendix J-1): "02 Magnetic stripe read with partial track data"

What is wrong (one example per kind of problem):

- `FIELD_78` (TC-026290) - '0050' has Card Type '050', not 020 (Credit).
- `COF_INDICATORS_MISSING` (TC-026350) - Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category).
- `TABLE_030_MISSING` (TC-026641) - This step is a Credential on File transaction. Table 030 identifies the device class, presentation data, security condition and terminal type, and ATL105 requires it for all EMV and all Credential on File transactions.
- `COF_INDICATORS_MISSING` (TC-026641) - Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 032 sub-table 08 = 'C' (Credential on File); Table 049 sub-table 02 (Transaction Initiation Indicator 'C' or 'M'); Table 056 sub-table 09 (MasterCard MIT/CIT category).
- `TABLE_005` (TC-026643) - '021' has entry mode '02', which does not fit the MAGSTRIPE scenario (expected 90).

| Test case | Step | Rule | Where (test data file / field) | Value | Expected / fix |
|---|---|---|---|---|---|
| [TC-026290](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L67) (BR34_TS3_TC10) | 1 | `FIELD_78` | [TD-TC-026290.step1.purchase.json](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026290.step1.purchase.json#L10) | `0050` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '050' = see Appendix E. |
| [TC-026350](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L121) (BR34_TS5_TC10) | 1 | `COF_INDICATORS_MISSING` | [TD-TC-026350.step1.purchase.json](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026350.step1.purchase.json) | `tables sent: 005, 031, 030, 032, 049` | Add Table 056 sub-table 09 (MasterCard MIT/CIT category). |
| [TC-026641](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L358) (BR34_TS21_TC1) | 1 | `TABLE_030_MISSING` | [TD-TC-026641.json](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026641.json) | `tables sent: 005, 031` | Add Table 030 (10 digits, values from Appendix Q) for the certified terminal. |
| [TC-026641](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L358) (BR34_TS21_TC1) | 1 | `COF_INDICATORS_MISSING` | [TD-TC-026641.json](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026641.json) | `tables sent: 005, 031` | Add Table 032 sub-table 08 = 'C' (Credential on File); Table 049 sub-table 02 (Transaction Initiation Indicator 'C' or 'M'); Table 056 sub-table 09 (MasterCard MIT/CIT category). |
| [TC-026643](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L360) (BR34_TS89_TC1) | 1 | `TABLE_005` | TD-TC-026643.json -> Variable Information Data Segment -> VariableInformationSection[0] | `021` | 021 |
| [TC-026290](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L67) (BR34_TS3_TC10) | 2 | `FIELD_78` | [TD-TC-026290.step2.reversal.json](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026290.step2.reversal.json#L10) | `8050` | A value that meets: Transaction Type '8' = Purchase reversal; Card Type '050' = see Appendix E. |
| [TC-026320](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L94) (BR34_TS4_TC10) | 1 | `FIELD_78` | [TD-TC-026320.step1.purchase.json](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026320.step1.purchase.json#L10) | `0050` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '050' = see Appendix E. |
| [TC-026320](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L94) (BR34_TS4_TC10) | 2 | `FIELD_78` | [TD-TC-026320.step2.reversal.json](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026320.step2.reversal.json#L10) | `8050` | A value that meets: Transaction Type '8' = Purchase reversal; Card Type '050' = see Appendix E. |
| [TC-026228](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L11) (BR34_TS1_TC11) | 1 | `FIELD_78` | [TD-TC-026228.step1.purchase.json](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026228.step1.purchase.json#L10) | `0050` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '050' = see Appendix E. |
| [TC-026228](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L11) (BR34_TS1_TC11) | 2 | `FIELD_78` | [TD-TC-026228.step2.reversal.json](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026228.step2.reversal.json#L10) | `8050` | A value that meets: Transaction Type '8' = Purchase reversal; Card Type '050' = see Appendix E. |
| [TC-026350](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L121) (BR34_TS5_TC10) | 1 | `FIELD_78` | [TD-TC-026350.step1.purchase.json](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026350.step1.purchase.json#L10) | `0050` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '050' = see Appendix E. |
| [TC-026350](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L121) (BR34_TS5_TC10) | 2 | `FIELD_78` | [TD-TC-026350.step2.reversal.json](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026350.step2.reversal.json#L10) | `8050` | A value that meets: Transaction Type '8' = Purchase reversal; Card Type '050' = see Appendix E. |
| … | | 5 more in the sheet (Findings, filter on D-09) | | | |

Scenarios: BR34_TS1 (4), BR34_TS5 (4), BR34_TS21 (3), BR34_TS3 (2), BR34_TS4 (2), BR34_TS89 (1), BR34_TS15 (1)

**How to check by hand:** Compare the failing field with the field the test case deliberately changes (flags DELIBERATE_CONSTRAINT_VIOLATION / method deliberate_violation_*).

**Fix:** Keep every other field valid so the decline can only come from the rule under test.

### 3.3 D-11 - Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)

**7 test cases, 16 findings, 14 test data files** - kind: Test data defect

Rules: `FIELD_78` (10), `FIELD_105_13` (4), `FIELD_EMPTY` (1), `COF_INDICATORS_MISSING` (1).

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

- `FIELD_78` (TC-026439) - '3050' has Card Type '050', not 020 (Credit).
- `FIELD_105_13` (TC-026439) - 'PR  ' is not the CC bucket of a MasterCard Credit card.
- `FIELD_EMPTY` (TC-026248) - The field is empty, but the Approval Number is required on a cancellation.
- `COF_INDICATORS_MISSING` (TC-026340) - Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category).

| Test case | Step | Rule | Where (test data file / field) | Value | Expected / fix |
|---|---|---|---|---|---|
| [TC-026439](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L202) (BR34_TS9_TC10) | 1 | `FIELD_78` | [TD-TC-026439.step1.auth-only.json](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026439.step1.auth-only.json#L10) | `3050` | A value that meets: Transaction Type '3' = POS Authorization Only; Card Type '050' = see Appendix E. |
| [TC-026439](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L202) (BR34_TS9_TC10) | 3 | `FIELD_105_13` | [TD-TC-026439.step3.totals.json](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026439.step3.totals.json#L20) | `PR  ` | A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket. |
| [TC-026248](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L29) (BR34_TS1_TC29) | 1 | `FIELD_EMPTY` | [TD-TC-026248.json](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026248.json#L23) | `(empty)` | Populate Approval Number. |
| [TC-026340](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L112) (BR34_TS5_TC1) | 1 | `COF_INDICATORS_MISSING` | [TD-TC-026340.json](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026340.json) | `tables sent: 005, 031, 030, 032, 049` | Add Table 056 sub-table 09 (MasterCard MIT/CIT category). |
| [TC-026439](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L202) (BR34_TS9_TC10) | 2 | `FIELD_78` | [TD-TC-026439.step2.completion.json](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026439.step2.completion.json#L10) | `0050` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '050' = see Appendix E. |
| [TC-026452](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L213) (BR34_TS10_TC9) | 1 | `FIELD_78` | [TD-TC-026452.step1.auth-only.json](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026452.step1.auth-only.json#L10) | `3050` | A value that meets: Transaction Type '3' = POS Authorization Only; Card Type '050' = see Appendix E. |
| [TC-026452](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L213) (BR34_TS10_TC9) | 2 | `FIELD_78` | [TD-TC-026452.step2.completion.json](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026452.step2.completion.json#L10) | `0050` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '050' = see Appendix E. |
| [TC-026452](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L213) (BR34_TS10_TC9) | 3 | `FIELD_105_13` | [TD-TC-026452.step3.totals.json](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026452.step3.totals.json#L20) | `PR  ` | A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket. |
| [TC-026217](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L1) (BR34_TS1_TC1) | 1 | `FIELD_78` | [TD-TC-026217.step1.purchase.json](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026217.step1.purchase.json#L10) | `0050` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '050' = see Appendix E. |
| [TC-026217](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L1) (BR34_TS1_TC1) | 2 | `FIELD_78` | [TD-TC-026217.step2.reversal.json](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026217.step2.reversal.json#L10) | `8050` | A value that meets: Transaction Type '8' = Purchase reversal; Card Type '050' = see Appendix E. |
| [TC-026244](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L26) (BR34_TS1_TC26) | 1 | `FIELD_78` | [TD-TC-026244.step1.purchase.json](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026244.step1.purchase.json#L10) | `0050` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '050' = see Appendix E. |
| [TC-026244](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L26) (BR34_TS1_TC26) | 2 | `FIELD_105_13` | [TD-TC-026244.step2.totals.json](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026244.step2.totals.json#L20) | `PR  ` | A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket. |
| … | | 4 more in the sheet (Findings, filter on D-11) | | | |

Scenarios: BR34_TS1 (6), BR34_TS9 (3), BR34_TS10 (3), BR34_TS5 (2), BR34_TS17 (2)

**How to check by hand:** Open the field named in the finding and apply the ATL105 rule quoted with it.

**Fix:** Correct the value as stated in the finding.

### 3.4 D-16 - Follow-on step sends the keyed card's MMYY expiry instead of YYMM

**3 test cases, 3 findings, 3 test data files** - kind: Test data defect

Rules: `FIELD_12` (3).

ATL105:

- Section 10.1.8.2 Track Support Requirements, PDF p.94 (printed 10-15): "The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date (Storage format – YYMM)."
- Section 10.1.1.2 Track Support, PDF p.81 (printed 10-2): "All follow-up transactions should use truncated Track 2 or truncated Track 2 facsimile."

What is wrong (one example per kind of problem):

- `FIELD_12` (TC-026290) - Note: test_data_meta/TD-TC-026290.step2.reversal.meta.json declares CardDiscretionaryBlockData as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '1027' (October 2027). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '2710'; the file repeats '1027', which read as YYMM is month '27' - not a valid month.
- `FIELD_12` (TC-026320) - Note: test_data_meta/TD-TC-026320.step2.reversal.meta.json declares CardDiscretionaryBlockData as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '0831' (August 2031). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '3108'; the file repeats '0831', which read as YYMM is month '31' - not a valid month.
- `FIELD_12` (TC-026350) - Note: test_data_meta/TD-TC-026350.step2.reversal.meta.json declares CardDiscretionaryBlockData as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '0129' (January 2029). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '2901'; the file repeats '0129', which read as YYMM is month '29' - not a valid month.

| Test case | Step | Rule | Where (test data file / field) | Value | Expected / fix |
|---|---|---|---|---|---|
| [TC-026290](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L67) (BR34_TS3_TC10) | 2 | `FIELD_12` | [TD-TC-026290.step2.reversal.json](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026290.step2.reversal.json#L15) | `1027` | A value that meets: Follow-on transaction: expiry as YYMM only (original MMYY 1027 -> 2710). |
| [TC-026320](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L94) (BR34_TS4_TC10) | 2 | `FIELD_12` | [TD-TC-026320.step2.reversal.json](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026320.step2.reversal.json#L15) | `0831` | A value that meets: Follow-on transaction: expiry as YYMM only (original MMYY 0831 -> 3108). |
| [TC-026350](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L121) (BR34_TS5_TC10) | 2 | `FIELD_12` | [TD-TC-026350.step2.reversal.json](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026350.step2.reversal.json#L15) | `0129` | A value that meets: Follow-on transaction: expiry as YYMM only (original MMYY 0129 -> 2901). |

Scenarios: BR34_TS3 (1), BR34_TS4 (1), BR34_TS5 (1)

**How to check by hand:** Open the follow-on step file (reversal, time-out reversal, cancellation, void, completion) and read CardDiscretionaryBlockData: it repeats the original's MMYY expiry (e.g. 0131 = January 2031). A follow-on transaction is formatted from stored card data as Account Number = YYMM (3101).

**Fix:** Send the expiry as YYMM in every follow-on step: swap month and year of the original's MMYY.

## 4. Defects and issues in the test cases (design, status, expected results)

### 4.1 C-04 - Expected Response Code not stated for a step, or several codes accepted

**3 test cases, 3 findings** - kind: Test case issue to correct

Rules: `EXPECTED_RESPONSE_OPEN` (3).

ATL105:

- Element 83 Response Code (Chapter 13), PDF p.404 (printed 13-64): "0 Approved—Purchase/Capture"
- Element 83 Response Code (Chapter 13), PDF p.404 (printed 13-64): "2 Approved—Authorization only"

What is wrong (one example per kind of problem):

- `EXPECTED_RESPONSE_OPEN` (TC-026217) - The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns.
- `EXPECTED_RESPONSE_OPEN` (TC-026248) - The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the cancellation step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns.
- `EXPECTED_RESPONSE_OPEN` (TC-026536) - The expected response is left open ('?'), so a run cannot pass or fail on the Response Code. Element 83 has a separate approval code for each kind of transaction.

| Test case | Step | Rule | Where (test data file / field) | Value | Expected / fix |
|---|---|---|---|---|---|
| [TC-026217](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L1) (BR34_TS1_TC1) | - | `EXPECTED_RESPONSE_OPEN` | test case expected_response.response_code (step 2) | `any of 0, 2` | State the one expected Response Code for this transaction type (from BUYPASS or a reference run). |
| [TC-026248](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L29) (BR34_TS1_TC29) | - | `EXPECTED_RESPONSE_OPEN` | test case expected_response.response_code (step 1) | `any of 0, 2` | State the one expected Response Code for this transaction type (from BUYPASS or a reference run). |
| [TC-026536](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L285) (BR34_TS17_TC8) | - | `EXPECTED_RESPONSE_OPEN` | test case step 1 expected_response | `? (FLAG)` | State the expected Response Code for this transaction type (from BUYPASS or a reference run). |

Scenarios: BR34_TS1 (2), BR34_TS17 (1)

**How to check by hand:** Open tx_legs[i].expect / steps[i].expected_response: no response_code value; or expected_response.response_code.acceptable_values lists several approval codes (e.g. 0 and 2) for a non-totals step. Approved-Totals codes 5/6/B/D/N/W for a Totals Request are accepted (Element 83, p.404-405).

**Fix:** State the expected Response Code (from BUYPASS or a reference run).

## 5. Citation issues (the ATL105 text quoted in the test cases)

### 5.1 Q-03 - Quote is not word-for-word

**3 test cases, 3 findings** - kind: Citation issue

Rules: `QUOTE_PARAPHRASED` (3).

ATL105:

- Element 86 Sequence Number (Chapter 13), PDF p.409 (printed 13-69): "Each transaction has a unique Sequence Number."
- Element 78 Prompt Code (Chapter 13), PDF p.400 (printed 13-60): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)."

What is wrong (one example per kind of problem):

- `QUOTE_PARAPHRASED` (TC-026641) - The test case quotes "Sequence Number: N max 6" for p.409. Not word-for-word: all its words are on the cited page, but not in this form.
- `QUOTE_PARAPHRASED` (TC-026643) - The test case quotes "Prompt Code: AN max 4" for p.400. Not word-for-word: all its words are on the cited page, but not in this form.
- `QUOTE_PARAPHRASED` (TC-026340) - The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form.

| Test case | Step | Rule | Where (test data file / field) | Value | Expected / fix |
|---|---|---|---|---|---|
| [TC-026641](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L358) (BR34_TS21_TC1) | - | `QUOTE_PARAPHRASED` | test case spec_basis | `Sequence Number: N max 6` | Quote the text exactly as it appears: "Each transaction has a unique Sequence Number.". |
| [TC-026643](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L360) (BR34_TS89_TC1) | - | `QUOTE_PARAPHRASED` | test case spec_basis | `Prompt Code: AN max 4` | Quote the text exactly as it appears: "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters).". |
| [TC-026340](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L112) (BR34_TS5_TC1) | - | `QUOTE_PARAPHRASED` | test case spec_basis | `stored credential POS Entry Mode value of '10'` | Quote the text exactly as it appears on the page. |

Scenarios: BR34_TS21 (1), BR34_TS89 (1), BR34_TS5 (1)

**How to check by hand:** Compare the quote with the page text.

**Fix:** Quote word for word.

## 6. Values awaiting client input or run-time values (BLOCKED, not defects)

### 6.1 I-01 - Terminal Identifier is a generated placeholder

**15 test cases, 15 findings** - kind: Awaiting client input / run-time value

Rules: `TERMINAL_PLACEHOLDER` (15).

ATL105:

- Element 102 Terminal Identifier (Chapter 13), PDF p.417 (printed 13-77): "The Terminal Identifier must be assigned by and set up at BUYPASS."
- Element 102 Terminal Identifier (Chapter 13), PDF p.417 (printed 13-77): "State Code (Pos. Nos. 3–4) Any valid 2-character State Code (ANSI® Code)."
- Appendix D. Valid State Codes, PDF p.515 (printed Appendix D-2): "Oregon OR 41"
- Appendix D. Valid State Codes, PDF p.516 (printed Appendix D-3): "Tennessee TN 47"

What is wrong (one example per kind of problem):

- `TERMINAL_PLACEHOLDER` (TC-026290) - The test case flags the merchant as a placeholder (MERCHANT_PLACEHOLDER), so 'JX41894821001' was generated, not assigned by BUYPASS. Its State Code (positions 3-4) '41' = Oregon (OR), United States.
- `TERMINAL_PLACEHOLDER` (TC-026643) - The test case flags the merchant as a placeholder (MERCHANT_PLACEHOLDER), so 'KC47645707001' was generated, not assigned by BUYPASS. Its State Code (positions 3-4) '47' = Tennessee (TN), United States.

| Test case | Step | Rule | Where (test data file / field) | Value | Expected / fix |
|---|---|---|---|---|---|
| [TC-026290](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L67) (BR34_TS3_TC10) | - | `TERMINAL_PLACEHOLDER` | Standard Message Data Segment -> TerminalIdentifier (every step) | `JX41894821001` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. |
| [TC-026643](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L360) (BR34_TS89_TC1) | - | `TERMINAL_PLACEHOLDER` | Standard Message Data Segment -> TerminalIdentifier (every step) | `KC47645707001` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. |
| [TC-026320](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L94) (BR34_TS4_TC10) | - | `TERMINAL_PLACEHOLDER` | Standard Message Data Segment -> TerminalIdentifier (every step) | `JX41894821001` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. |
| [TC-026228](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L11) (BR34_TS1_TC11) | - | `TERMINAL_PLACEHOLDER` | Standard Message Data Segment -> TerminalIdentifier (every step) | `JX41894821001` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. |
| [TC-026350](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L121) (BR34_TS5_TC10) | - | `TERMINAL_PLACEHOLDER` | Standard Message Data Segment -> TerminalIdentifier (every step) | `JX41894821001` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. |
| [TC-026641](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L358) (BR34_TS21_TC1) | - | `TERMINAL_PLACEHOLDER` | Standard Message Data Segment -> TerminalIdentifier (every step) | `JX41894821001` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. |
| [TC-026439](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L202) (BR34_TS9_TC10) | - | `TERMINAL_PLACEHOLDER` | Standard Message Data Segment -> TerminalIdentifier (every step) | `JX41894821001` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. |
| [TC-026452](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L213) (BR34_TS10_TC9) | - | `TERMINAL_PLACEHOLDER` | Standard Message Data Segment -> TerminalIdentifier (every step) | `JX41894821001` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. |
| [TC-026217](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L1) (BR34_TS1_TC1) | - | `TERMINAL_PLACEHOLDER` | Standard Message Data Segment -> TerminalIdentifier (every step) | `JX41894821001` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. |
| [TC-026244](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L26) (BR34_TS1_TC26) | - | `TERMINAL_PLACEHOLDER` | Standard Message Data Segment -> TerminalIdentifier (every step) | `JX41894821001` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. |
| [TC-026248](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L29) (BR34_TS1_TC29) | - | `TERMINAL_PLACEHOLDER` | Standard Message Data Segment -> TerminalIdentifier (every step) | `JX41894821001` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. |
| [TC-026340](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L112) (BR34_TS5_TC1) | - | `TERMINAL_PLACEHOLDER` | Standard Message Data Segment -> TerminalIdentifier (every step) | `JX41894821001` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. |
| … | | 3 more in the sheet (Findings, filter on I-01) | | | |

Scenarios: BR34_TS1 (5), BR34_TS5 (2), BR34_TS3 (1), BR34_TS4 (1), BR34_TS21 (1), BR34_TS89 (1), BR34_TS9 (1), BR34_TS10 (1), BR34_TS15 (1), BR34_TS17 (1)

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

- `TOTALS_VERSION_PLACEHOLDER` (TC-026439) - ATL105 requires the device's hardware, software and firmware versions on a Totals Request. The test case generated random values, so they do not identify a certified device.

| Test case | Step | Rule | Where (test data file / field) | Value | Expected / fix |
|---|---|---|---|---|---|
| [TC-026439](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L202) (BR34_TS9_TC10) | 3 | `TOTALS_VERSION_PLACEHOLDER` | [TD-TC-026439.step3.totals.json](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026439.step3.totals.json) | `F7UHCUCU, LT3D6CA7, 2FVBPBSS` | Use the versions of the certified device that runs the test. |
| [TC-026452](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L213) (BR34_TS10_TC9) | 3 | `TOTALS_VERSION_PLACEHOLDER` | [TD-TC-026452.step3.totals.json](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026452.step3.totals.json) | `SWBC7YCZ, S8RMEE8I, LQJFH751` | Use the versions of the certified device that runs the test. |
| [TC-026244](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L26) (BR34_TS1_TC26) | 2 | `TOTALS_VERSION_PLACEHOLDER` | [TD-TC-026244.step2.totals.json](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026244.step2.totals.json) | `ACLLEVOG, Z5N6B7JZ, 15R9AQ4V` | Use the versions of the certified device that runs the test. |
| [TC-026536](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L285) (BR34_TS17_TC8) | 2 | `TOTALS_VERSION_PLACEHOLDER` | [TD-TC-026536.step2.totals.json](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026536.step2.totals.json) | `AEX316ZQ, VFQ1FBEY, 4Y8TNHS7` | Use the versions of the certified device that runs the test. |

Scenarios: BR34_TS9 (1), BR34_TS10 (1), BR34_TS1 (1), BR34_TS17 (1)

**How to check by hand:** Hardware/Software/Firmware Version hold random strings.

**Fix:** Client to supply the versions of the certified device.

### 6.3 I-12 - Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value)

**15 test cases, 48 findings, 24 test data files** - kind: Awaiting client input / run-time value

Rules: `KB_DECLARED_STAND_IN` (48).

What is wrong (one example per kind of problem):

- `KB_DECLARED_STAND_IN` (TC-026290) - Declared stand-in: test_data_meta/TD-TC-026290.step1.purchase.meta.json lists AccountNumber = '5560839525250686' as awaiting_client_value. The validator reported D-09 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5560839525250686'.
- `KB_DECLARED_STAND_IN` (TC-026290) - Declared stand-in: test_data_meta/TD-TC-026290.step1.purchase.meta.json lists CardDiscretionaryBlockData = '1027' as awaiting_client_value (replaced by data read from the card (p.371) of the client's test card, together with its Account Number). The validator reported D-09 X_TD_DIFFERS_FROM_TC: Card Discretionary Block Data is sent although the test case omits it - The test case leaves Card Discretionary Block Data out (method awaiting_client_value), but the file sends '1027'.
- `KB_DECLARED_STAND_IN` (TC-026290) - Declared stand-in: test_data_meta/TD-TC-026290.step2.reversal.meta.json lists AccountNumber = '5560839525250686' as awaiting_client_value. The validator reported D-09 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5560839525250686'.
- `KB_DECLARED_STAND_IN` (TC-026290) - Declared stand-in: test_data_meta/TD-TC-026290.step2.reversal.meta.json lists CardDiscretionaryBlockData = '1027' as awaiting_client_value (replaced by expiration date YYMM (follow-on, p.105) of the client's test card, together with its Account Number). The validator reported D-09 X_TD_DIFFERS_FROM_TC: Card Discretionary Block Data is sent although the test case omits it - The test case leaves Card Discretionary Block Data out (method awaiting_client_value), but the file sends '1027'.
- `KB_DECLARED_STAND_IN` (TC-026641) - Declared stand-in: test_data_meta/TD-TC-026641.meta.json lists AccountNumber = '5532524287055243' as awaiting_client_value. The validator reported D-09 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5532524287055243'.
- `KB_DECLARED_STAND_IN` (TC-026641) - Declared stand-in: test_data_meta/TD-TC-026641.meta.json lists CardDiscretionaryBlockData = '0727' as awaiting_client_value (replaced by data read from the card (p.371) of the client's test card, together with its Account Number). The validator reported D-09 X_TD_DIFFERS_FROM_TC: Card Discretionary Block Data is sent although the test case omits it - The test case leaves Card Discretionary Block Data out (method awaiting_client_value), but the file sends '0727'.
- `KB_DECLARED_STAND_IN` (TC-026439) - Declared stand-in: test_data_meta/TD-TC-026439.step1.auth-only.meta.json lists AccountNumber = '5532859739456361' as awaiting_client_value. The validator reported D-06 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5532859739456361'.
- `KB_DECLARED_STAND_IN` (TC-026439) - Declared stand-in: test_data_meta/TD-TC-026439.step1.auth-only.meta.json lists CardDiscretionaryBlockData = '29081012883129940510' as awaiting_client_value (replaced by data read from the card (p.371) of the client's test card, together with its Account Number). The validator reported D-06 X_TD_DIFFERS_FROM_TC: Card Discretionary Block Data is sent although the test case omits it - The test case leaves Card Discretionary Block Data out (method awaiting_client_value), but the file sends '29081012883129940510'.
- `KB_DECLARED_STAND_IN` (TC-026439) - Declared stand-in: test_data_meta/TD-TC-026439.step2.completion.meta.json lists AccountNumber = '5532859739456361' as awaiting_client_value. The validator reported D-06 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5532859739456361'.
- `KB_DECLARED_STAND_IN` (TC-026439) - Declared stand-in: test_data_meta/TD-TC-026439.step2.completion.meta.json lists CardDiscretionaryBlockData = '2908' as awaiting_client_value (replaced by expiration date YYMM (follow-on, p.105) of the client's test card, together with its Account Number). The validator reported D-06 X_TD_DIFFERS_FROM_TC: Card Discretionary Block Data is sent although the test case omits it - The test case leaves Card Discretionary Block Data out (method awaiting_client_value), but the file sends '2908'.
- `KB_DECLARED_STAND_IN` (TC-026248) - Declared stand-in: test_data_meta/TD-TC-026248.meta.json lists CardDiscretionaryBlockData = '2911' as awaiting_client_value (replaced by expiration date YYMM (follow-on, p.105) of the client's test card, together with its Account Number). The validator reported D-06 X_TD_DIFFERS_FROM_TC: Card Discretionary Block Data is sent although the test case omits it - The test case leaves Card Discretionary Block Data out (method awaiting_client_value), but the file sends '2911'.
- `KB_DECLARED_STAND_IN` (TC-026509) - Declared stand-in: test_data_meta/TD-TC-026509.step1.moto-auth-only.meta.json lists AccountNumber = '5569599591064343' as awaiting_client_value. The validator reported D-09 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5569599591064343'.

| Test case | Step | Rule | Where (test data file / field) | Value | Expected / fix |
|---|---|---|---|---|---|
| [TC-026290](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L67) (BR34_TS3_TC10) | 1 | `KB_DECLARED_STAND_IN` | [TD-TC-026290.step1.purchase.json](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026290.step1.purchase.json#L14) | `5560839525250686` | Client to supply the value; recalculate the segment length when it is filled in. |
| [TC-026290](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L67) (BR34_TS3_TC10) | 1 | `KB_DECLARED_STAND_IN` | [TD-TC-026290.step1.purchase.json](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026290.step1.purchase.json#L15) | `1027` | Client to supply the value; recalculate the segment length when it is filled in. |
| [TC-026290](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L67) (BR34_TS3_TC10) | 2 | `KB_DECLARED_STAND_IN` | [TD-TC-026290.step2.reversal.json](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026290.step2.reversal.json#L14) | `5560839525250686` | Client to supply the value; recalculate the segment length when it is filled in. |
| [TC-026290](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L67) (BR34_TS3_TC10) | 2 | `KB_DECLARED_STAND_IN` | [TD-TC-026290.step2.reversal.json](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026290.step2.reversal.json#L15) | `1027` | Client to supply the value; recalculate the segment length when it is filled in. |
| [TC-026641](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L358) (BR34_TS21_TC1) | 1 | `KB_DECLARED_STAND_IN` | [TD-TC-026641.json](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026641.json#L14) | `5532524287055243` | Client to supply the value; recalculate the segment length when it is filled in. |
| [TC-026641](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L358) (BR34_TS21_TC1) | 1 | `KB_DECLARED_STAND_IN` | [TD-TC-026641.json](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026641.json#L15) | `0727` | Client to supply the value; recalculate the segment length when it is filled in. |
| [TC-026439](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L202) (BR34_TS9_TC10) | 1 | `KB_DECLARED_STAND_IN` | [TD-TC-026439.step1.auth-only.json](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026439.step1.auth-only.json#L14) | `5532859739456361` | Client to supply the value; recalculate the segment length when it is filled in. |
| [TC-026439](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L202) (BR34_TS9_TC10) | 1 | `KB_DECLARED_STAND_IN` | [TD-TC-026439.step1.auth-only.json](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026439.step1.auth-only.json#L15) | `29081012883129940510` | Client to supply the value; recalculate the segment length when it is filled in. |
| [TC-026439](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L202) (BR34_TS9_TC10) | 2 | `KB_DECLARED_STAND_IN` | [TD-TC-026439.step2.completion.json](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026439.step2.completion.json#L14) | `5532859739456361` | Client to supply the value; recalculate the segment length when it is filled in. |
| [TC-026439](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L202) (BR34_TS9_TC10) | 2 | `KB_DECLARED_STAND_IN` | [TD-TC-026439.step2.completion.json](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026439.step2.completion.json#L15) | `2908` | Client to supply the value; recalculate the segment length when it is filled in. |
| [TC-026248](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L29) (BR34_TS1_TC29) | 1 | `KB_DECLARED_STAND_IN` | [TD-TC-026248.json](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026248.json#L15) | `2911` | Client to supply the value; recalculate the segment length when it is filled in. |
| [TC-026509](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L261) (BR34_TS15_TC2) | 1 | `KB_DECLARED_STAND_IN` | [TD-TC-026509.step1.moto-auth-only.json](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026509.step1.moto-auth-only.json#L14) | `5569599591064343` | Client to supply the value; recalculate the segment length when it is filled in. |
| … | | 36 more in the sheet (Findings, filter on I-12) | | | |

Scenarios: BR34_TS1 (16), BR34_TS5 (6), BR34_TS3 (4), BR34_TS4 (4), BR34_TS9 (4), BR34_TS10 (4), BR34_TS15 (4), BR34_TS21 (2), BR34_TS89 (2), BR34_TS17 (2)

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

- `X_NEG_RANDOM_TERMINAL` (TC-026229) - Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule.

| Test case | Step | Rule | Where (test data file / field) | Value | Expected / fix |
|---|---|---|---|---|---|
| [TC-026229](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L12) (BR34_TS1_TC12) | 2 | `X_NEG_RANDOM_TERMINAL` | [TD-TC-026229.step2.reversal.json](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026229.step2.reversal.json#L9) | `JX41894821002` | Use a second real terminal of the same merchant. |

Scenarios: BR34_TS1 (1)

**How to check by hand:** Read the follow-on step's Terminal Identifier: method deliberate_violation_missing_carry, a generated value.

**Fix:** Use a second real terminal of the same merchant so the decline proves the same-device rule.

### 7.2 S-01 - Expiry format for stored credentials (entry mode 10) not stated

**3 test cases, 3 findings** - kind: To confirm with BUYPASS / SME

Rules: `COF_EXPIRY_FORMAT` (3).

ATL105:

- Element 12 Card Discretionary Block Data (Chapter 13), PDF p.372 (printed 13-32): "For a card whose number has been manually entered, the expiration date is in MMYY format"
- Section 10.1.8.2 Track Support Requirements, PDF p.94 (printed 10-15): "The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date (Storage format – YYMM)."

What is wrong (one example per kind of problem):

- `COF_EXPIRY_FORMAT` (TC-026350) - The stored-credential steps send the expiry as MMYY, the format for manually entered cards. ATL105 also says that card data the merchant stored is sent as Account Number = YYMM. Entry mode 10 uses stored credentials, and the spec does not say which of the two applies.

| Test case | Step | Rule | Where (test data file / field) | Value | Expected / fix |
|---|---|---|---|---|---|
| [TC-026350](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L121) (BR34_TS5_TC10) | - | `COF_EXPIRY_FORMAT` | Card Discretionary Block Data (entry mode 10 steps) | `0129` | Confirm the expiry format for entry mode 10 with BUYPASS. |
| [TC-026641](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L358) (BR34_TS21_TC1) | - | `COF_EXPIRY_FORMAT` | Card Discretionary Block Data (entry mode 10 steps) | `0727` | Confirm the expiry format for entry mode 10 with BUYPASS. |
| [TC-026340](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L112) (BR34_TS5_TC1) | - | `COF_EXPIRY_FORMAT` | Card Discretionary Block Data (entry mode 10 steps) | `0132` | Confirm the expiry format for entry mode 10 with BUYPASS. |

Scenarios: BR34_TS5 (2), BR34_TS21 (1)

**How to check by hand:** See finding text.

**Fix:** Confirm with BUYPASS.

### 7.3 S-02 - Totals: Authorization Only (AO) bucket after the flow

**2 test cases, 2 findings, 2 test data files** - kind: To confirm with BUYPASS / SME

Rules: `TOTALS_AO_BUCKET` (2).

ATL105:

- Section 9.2 Local Totals, PDF p.72 (printed 9-8): "The grand total includes all transactions except the non-financial transactions grouped in the following categories: • AO—Authorization only"
- Section 12.6 Totals Data Segment, PDF p.237 (printed 12-20): "Field Nos. 15–17 are sent up to a maximum of 18 times—once for each of the following card types—in the order shown and only when data occurs for a card type."

What is wrong (one example per kind of problem):

- `TOTALS_AO_BUCKET` (TC-026439) - Section 12.6 lists Preauthorization (AO) as bucket 4, and the grand total leaves the AO bucket out. This flow has an approved Authorization Only, but only the PR bucket is sent. ATL105 says cancellations subtract from the AO bucket; it does not say whether a completed authorization stays in it.

| Test case | Step | Rule | Where (test data file / field) | Value | Expected / fix |
|---|---|---|---|---|---|
| [TC-026439](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L202) (BR34_TS9_TC10) | 3 | `TOTALS_AO_BUCKET` | [TD-TC-026439.step3.totals.json](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026439.step3.totals.json) | `PR  ` | Confirm with BUYPASS whether the AO bucket is sent after the authorization is completed. |
| [TC-026452](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L213) (BR34_TS10_TC9) | 3 | `TOTALS_AO_BUCKET` | [TD-TC-026452.step3.totals.json](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026452.step3.totals.json) | `PR  ` | Confirm with BUYPASS whether the AO bucket is sent after the authorization is completed. |

Scenarios: BR34_TS9 (1), BR34_TS10 (1)

**How to check by hand:** See finding text.

**Fix:** Confirm with BUYPASS.

### 7.4 S-05 - Other points to confirm

**1 test case, 1 finding, 1 test data file** - kind: To confirm with BUYPASS / SME

Rules: `X_MOTO_COMPLETION_CODE` (1).

ATL105:

- Appendix G. Valid Transaction Type Codes, PDF p.545 (printed Appendix G-1): "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion"
- Element 5 Approval Number (Chapter 13), PDF p.368 (printed 13-28): "If it is included in a Purchase Request, then the Purchase Request is considered preauthorized, and BUYPASS does not go out for authorization."

What is wrong (one example per kind of problem):

- `X_MOTO_COMPLETION_CODE` (TC-026509) - Step 2 completes the Mail/Phone Authorization Only (Transaction Type B) of step 1 with Prompt Code '6050' (Transaction Type 6 = Mail/Phone Purchase) and the Approval Number. Appendix G names a completion code only for POS (0 = point-of-sale purchase/preauthorized completion) and customer-activated (4) purchases; Element 5 says a Purchase Request carrying an Approval Number is preauthorized. ATL105 does not say which Transaction Type completes a Mail/Phone Authorization Only.

| Test case | Step | Rule | Where (test data file / field) | Value | Expected / fix |
|---|---|---|---|---|---|
| [TC-026509](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L261) (BR34_TS15_TC2) | 2 | `X_MOTO_COMPLETION_CODE` | [TD-TC-026509.step2.completion.json](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026509.step2.completion.json#L10) | `6050` | Confirm with BUYPASS whether a Mail/Phone Authorization Only is completed with Transaction Type 6 or 0. |

Scenarios: BR34_TS15 (1)

**How to check by hand:** See finding text.

**Fix:** Confirm with BUYPASS / SME.

### 7.5 S-06 - Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts

**1 test case, 1 finding, 1 test data file** - kind: To confirm with BUYPASS / SME

Rules: `TOTALS_NEGATIVE_NET` (1).

ATL105:

- Section 9.2 Local Totals, PDF p.72 (printed 9-8): "A Merchandise Return increases the count and decreases the dollar amount for the corresponding category as well as the grand total."
- Element 15 Card Type Total Amount (Chapter 13), PDF p.374 (printed 13-34): "Fixed length of eight digits with two assumed decimal places"

What is wrong (one example per kind of problem):

- `TOTALS_NEGATIVE_NET` (TC-026536) - Section 9.2: a Merchandise Return increases the count and decreases the dollar amount, so the card bucket nets to count 00001 and amount -$15.00. Card Type Total Amount (Element 15) is a fixed-length unsigned 8-digit amount and ATL105 does not say how a negative net amount is sent; the file sends 00000000.

| Test case | Step | Rule | Where (test data file / field) | Value | Expected / fix |
|---|---|---|---|---|---|
| [TC-026536](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L285) (BR34_TS17_TC8) | 2 | `TOTALS_NEGATIVE_NET` | [TD-TC-026536.step2.totals.json](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_debit_proprietary/test_data/TD-TC-026536.step2.totals.json) | `count 00001, amount 00000000, grand total 00000000` | Confirm with BUYPASS how a negative net amount is reported in the Totals Request. |

Scenarios: BR34_TS17 (1)

**How to check by hand:** Open the Totals Request file: count 00001 is right (a return increases the count), the amount nets to minus the return amount, and the file sends 00000000.

**Fix:** Confirm with BUYPASS how a negative net amount is reported in the Totals Request.

## 8. Negative tests - intended violations (correct)

8 negative test cases break their rule as designed (8 findings). They are not defects; check that each test breaks only that rule.

| Rule | Findings | Example |
|---|---:|---|
| `LINK_SEQUENCENUMBER` | 5 | TC-026290 step 2: Step 2: same sequence number as the original - check failed - Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined |
| `FIELD_EMPTY` | 2 | TC-026641 step 1: Sequence Number is empty - Required field Sequence Number sent empty |
| `LINK_TERMINALIDENTIFIER` | 1 | TC-026229 step 2: Step 2: same terminal as the original - check failed - Single rule broken: Purchase/Capture -> Purchase Reversal with Terminal Identifier not matching the original -> declined |

## 9. AI validator rules that did not apply to this run (value checked - correct)

| Rule | Findings | Test cases | Why the value is correct |
|---|---:|---:|---|
| `FIELD_12` | 1 | 1 | This step completes the Authorization Only of step 1 (preauthorized Purchase/Capture). Credit completions send Account Number = YYMM (Section 10.1.8.2), which is what the file has; the AI rule treated the step as a new purchase. |

Replaced by the extended checks for this run: `SAME_REQUEST_AS_OTHER_TC` (compared only Segment 100 and Tables 005/031, so test cases with extra segments looked identical) and `EXTRA_SEGMENTS` (the trained validator did not read segments 101-153; section 2 point 2 now checks them).

Run-wide checks (all 373 test cases of the run were validated so that these checks see every test case): 12 single-step test cases send the same request as an earlier test case (all segments compared); 370 new transactions checked for a unique Sequence Number per terminal, 0 duplicate(s).

## 10. Result per scenario

| Scenario | Name | Context | Test cases | FAIL | BLOCKED | REVIEW | PASS | DEVICE | Main defects |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| BR34_TS1 | Purchase/Capture – Magnetic Stripe | GENERAL | 5 | 5 | 0 | 0 | 0 | 0 | D-11 (6), D-09 (4) |
| BR34_TS3 | Purchase/Capture – Manual / Keyed | GENERAL | 1 | 1 | 0 | 0 | 0 | 0 | D-09 (2), D-16 (1) |
| BR34_TS4 | Purchase/Capture – Chip Fallback | GENERAL | 1 | 1 | 0 | 0 | 0 | 0 | D-09 (2), D-16 (1) |
| BR34_TS5 | Purchase/Capture – Credential on File | CARD_NOT_PRESENT-0100 | 2 | 2 | 0 | 0 | 0 | 0 | D-09 (4), D-11 (2), D-16 (1) |
| BR34_TS9 | Authorization Only – Magnetic Stripe | GENERAL | 1 | 1 | 0 | 0 | 0 | 0 | D-11 (3), D-01 (1) |
| BR34_TS10 | Authorization Only – Contactless Magnetic Stripe | GENERAL | 1 | 1 | 0 | 0 | 0 | 0 | D-11 (3), D-01 (1) |
| BR34_TS15 | Mail/Phone Authorization Only – Manual / Keyed | CARD_NOT_PRESENT-2100 | 1 | 1 | 0 | 0 | 0 | 0 | D-09 (1) |
| BR34_TS17 | Merchandise Return – Magnetic Stripe | GENERAL | 1 | 1 | 0 | 0 | 0 | 0 | D-11 (2) |
| BR34_TS21 | Merchandise Return – Credential on File | CARD_NOT_PRESENT-0100 | 1 | 1 | 0 | 0 | 0 | 0 | D-09 (3) |
| BR34_TS89 | Merchandise Return – Magnetic Stripe | PETROLEUM-ATTENDED | 1 | 1 | 0 | 0 | 0 | 0 | D-09 (1) |

## 11. ATL105 references used

| Reference | Section | PDF p. | Printed | Text (verified on the page) |
|---|---|---:|---|---|
| APPD-41 | Appendix D. Valid State Codes | 515 | Appendix D-2 | Oregon OR 41 |
| APPD-47 | Appendix D. Valid State Codes | 516 | Appendix D-3 | Tennessee TN 47 |
| APPE-020 | Appendix E. Valid Card Type Codes | 521 | Appendix E-4 | 020 Credit Credit |
| APPG-0 | Appendix G. Valid Transaction Type Codes | 545 | Appendix G-1 | 0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion |
| APPG-3 | Appendix G. Valid Transaction Type Codes | 545 | Appendix G-1 | 3 POS Authorization Only Point-of-sale authorization only (no draft capture) |
| APPG-6 | Appendix G. Valid Transaction Type Codes | 545 | Appendix G-1 | 6 Mail/Phone Purchase Mail/Telephone order |
| APPG-7 | Appendix G. Valid Transaction Type Codes | 546 | Appendix G-2 | 7 Merchandise return Merchandise return/refund |
| APPG-8 | Appendix G. Valid Transaction Type Codes | 546 | Appendix G-2 | 8 Purchase reversal Purchase reversal/void |
| APPG-B | Appendix G. Valid Transaction Type Codes | 546 | Appendix G-2 | B Mail/Phone Authorization Only Mail/Telephone authorization only |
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
| EL86-UNIQUE | Element 86 Sequence Number (Chapter 13) | 409 | 13-69 | Each transaction has a unique Sequence Number. |
| EL96 | Element 96 Software Version (Chapter 13) | 414 | 13-74 | Fixed length of eight alphanumeric characters |
| S10.1.1.2-FOLLOW | Section 10.1.1.2 Track Support | 81 | 10-2 | All follow-up transactions should use truncated Track 2 or truncated Track 2 facsimile. |
| S10.1.1.3 | Section 10.1.1.3 Manual Entry | 81 | 10-2 | If unable to read the magnetic strip after three attempts, the device should prompt for manual entry of the Account Number and Expiration Date (Format: MMYY). |
| S10.1.2.1-SEQ | Section 10.1.2.1 Partial Approval Transaction | 84 | 10-5 | The Sequence Number must be the Sequence Number contained in the original transaction request. |
| S10.1.2.2 | Section 10.1.2.2 Authorization Only Reversal Transaction | 85 | 10-6 | Element No. 5 (Approval Number)—present in the original transaction—must be present and identical in the Authorization Only Reversal transaction. |
| S10.1.8.2 | Section 10.1.8.2 Track Support Requirements | 94 | 10-15 | The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date (Storage format – YYMM). |
| S10.13.2.4.2-MC | Section 10.13.2.4.2 Stored Credential Use Cases | 144 | 10-65 | Table ID 56 (Stored Credentials Transaction Additional Data), Sub Table ID 09 (MIT/CIT category and subcategory data) used to indicate category and subcategory data for Cardholder initiated transaction (CIT) and Merchant initiated transactions (MIT) for MasterCard card type. |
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
| S9.2-GT | Section 9.2 Local Totals | 72 | 9-8 | The grand total includes all transactions except the non-financial transactions grouped in the following categories: • AO—Authorization only |
| S9.2-PUR | Section 9.2 Local Totals | 72 | 9-8 | A Purchase/Capture increases the count and dollar amount of the corresponding category as well as the grand total. |
| S9.2-RET | Section 9.2 Local Totals | 72 | 9-8 | A Merchandise Return increases the count and decreases the dollar amount for the corresponding category as well as the grand total. |
| S9.2-REV | Section 9.2 Local Totals | 72 | 9-8 | A Reversal decreases the count and dollar amount of the corresponding category as well as the grand total. |

Regenerate: `python knowledge_base/atl105_kb.py validate-run --run C:\Users\F5QGZOJ\Downloads\65_BR_dump_27_11\eca_telecheck_debit_proprietary --out "C:\Users\F5QGZOJ\OneDrive - Fiserv Corp\Desktop\TestAISol\core-auth-ai-validation-framework\regression-artifact-validator\65_BR_dump_27_11_output\eca_telecheck_debit_proprietary" --label 65BR-27-11 --compare-to mastercard_Credit_27_11_24:main:20261127-171107-62a3bc --sheet ECA_TeleCheck_Debit_Proprietary_Defect_Demo_Sheet.md`.

