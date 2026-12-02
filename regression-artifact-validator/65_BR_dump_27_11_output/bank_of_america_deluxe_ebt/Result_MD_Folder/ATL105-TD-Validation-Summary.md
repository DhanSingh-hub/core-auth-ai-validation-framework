# ATL105 validation of 14 test cases of the run and their 25 test data files

**Run:** [bank_of_america_deluxe_ebt](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/) (MasterCard Credit run of 27 Nov 2026), build `atl105-full-generated-980e0013ed`  
**Specification:** BUYPASS Platform ATL105 Message Format Specifications, release 2026-4 (October 09, 2026). The attached PDF (`BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-4 (1).pdf`) is byte-identical (SHA-256) to the 2026-4 PDF whose text the validator reads, so every page number below can be opened in that PDF.  
**PDF p.** = page number in the PDF viewer; **printed** = page number in the ATL105 page footer.

ATL105 result of each test case, every segment and field: [TC-035323](TC-035323.md), [TC-035356](TC-035356.md), [TC-035178](TC-035178.md), [TC-035389](TC-035389.md), [TC-035449](TC-035449.md), [TC-035458](TC-035458.md), [TC-035276](TC-035276.md), [TC-035575](TC-035575.md), [TC-035166](TC-035166.md), [TC-035194](TC-035194.md), [TC-035277](TC-035277.md), [TC-035378](TC-035378.md), [TC-035179](TC-035179.md), [TC-035450](TC-035450.md). Detailed step-by-step guides for 5 test cases: [TC-035323](../Manual%20Validation/TC-035323-Manual-Validation.md), [TC-035356](../Manual%20Validation/TC-035356-Manual-Validation.md), [TC-035178](../Manual%20Validation/TC-035178-Manual-Validation.md), [TC-035389](../Manual%20Validation/TC-035389-Manual-Validation.md), [TC-035276](../Manual%20Validation/TC-035276-Manual-Validation.md).

## 1. Result at a glance

| Result | Test cases | Meaning |
|---|---:|---|
| **FAIL** | 14 | At least one test data or test case defect that must be fixed |
| **BLOCKED** | 0 | No defect, but a client value or a run-time value is still missing |
| **REVIEW** | 0 | No defect; a citation must be corrected or a point confirmed with BUYPASS |
| **PASS** | 0 | Nothing found |
| **DEVICE** | 0 | Device-only test: no message to BUYPASS; only its ATL105 citations could be checked |
| Total | 14 | 14 send a message to BUYPASS (25 test data files); 0 are device-only or have no test data |

Findings by kind (a test case can have several):

| Kind | Findings | Test cases | Effect on the result |
|---|---:|---:|---|
| Test data defect | 34 | 14 | FAIL |
| Test case defect | 2 | 2 | FAIL |
| Test case issue to correct | 4 | 4 | REVIEW |
| Citation issue | 1 | 1 | REVIEW |
| Awaiting client input / run-time value | 89 | 14 | BLOCKED |
| To confirm with BUYPASS / SME | 4 | 4 | REVIEW |
| Intended violation of a negative test (correct) | 6 | 6 | none |
| Information | 9 | 9 | none |

Data segments in the test data: 100 (21 files), 105 (4 files), 111 (21 files), 130 (8 files).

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

- `TOTALS_FLOW_MISMATCH` (TC-035449) - Section 9.2 counts each approved transaction into its card bucket: step 1 return $15.00: count +1, amount -$15.00; step 2 void return $15.00: count -1, amount +$15.00. The EF bucket nets to count 0 and amount 0 (so it is not sent at all), but the file has count 00001 and amount 00000000.

| Test case | Step | Rule | Where (test data file / field) | Value | Expected / fix |
|---|---|---|---|---|---|
| [TC-035449](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L247) (BR58_TS9_TC6) | 3 | `TOTALS_FLOW_MISMATCH` | [TD-TC-035449.step3.totals.json](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035449.step3.totals.json) | `count 00001, amount 00000000, grand total 00000000` | Leave out the EF bucket and send Grand Total 00000000 |
| [TC-035458](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L255) (BR58_TS10_TC6) | 3 | `TOTALS_FLOW_MISMATCH` | [TD-TC-035458.step3.totals.json](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035458.step3.totals.json) | `count 00001, amount 00000000, grand total 00000000` | Leave out the EF bucket and send Grand Total 00000000 |

Scenarios: BR58_TS9 (1), BR58_TS10 (1)

**How to check by hand:** Open the Totals Request file, read CardLabel / CardTypeTotalCount / CardTypeTotalAmount / GrandTotal and recompute them from the earlier steps of the same test case (Section 9.2).

**Fix:** Compute the totals from the approved steps of the flow; an Authorization Only goes to the AO bucket and is left out of the grand total; a bucket with net count 0 is not sent; count and amount must agree.

### 3.2 D-09 - A negative test breaks more than the one rule it is meant to break

**7 test cases, 14 findings, 12 test data files** - kind: Test data defect

Rules: `FIELD_78` (12), `COF_INDICATORS_MISSING` (2).

ATL105:

- Element 78 Prompt Code (Chapter 13), PDF p.400 (printed 13-60): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)."
- Appendix G. Valid Transaction Type Codes, PDF p.545 (printed Appendix G-1): "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion"
- Appendix E. Valid Card Type Codes, PDF p.521 (printed Appendix E-4): "020 Credit Credit"
- Appendix I. Variable Information Data Layouts - POS Additional Information (Table 032), Sub Table 08, PDF p.575 (printed Appendix I-26): "It is merchant’s responsibility to send the indicator as Initial (“I”) or Subsequent Credential on File (“C”) from the terminal for all COF transactions (Authorization, Completion, Cancellation, Reversal etc.)."
- Appendix I. Variable Information Data Layouts - Merchant Supplementary Data (Table 049), Sub Table 02, PDF p.589 (printed Appendix I-40): "This field is required for all subsequent Credential on File transactions."
- Section 10.13.2.4.2 Stored Credential Use Cases, PDF p.144 (printed 10-65): "Table ID 56 (Stored Credentials Transaction Additional Data), Sub Table ID 09 (MIT/CIT category and subcategory data) used to indicate category and subcategory data for Cardholder initiated transaction (CIT) and Merchant initiated transactions (MIT) for MasterCard card type."
- Appendix J. Valid Point-of-Service Entry Mode Codes, PDF p.638 (printed Appendix J-1): "10 Credential on file"

What is wrong (one example per kind of problem):

- `FIELD_78` (TC-035323) - '0073' has Card Type '073', not 020 (Credit).
- `COF_INDICATORS_MISSING` (TC-035389) - Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category).

| Test case | Step | Rule | Where (test data file / field) | Value | Expected / fix |
|---|---|---|---|---|---|
| [TC-035323](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L142) (BR58_TS5_TC10) | 1 | `FIELD_78` | [TD-TC-035323.step1.purchase.json](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035323.step1.purchase.json#L10) | `0073` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '073' = see Appendix E. |
| [TC-035389](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L196) (BR58_TS7_TC10) | 1 | `COF_INDICATORS_MISSING` | [TD-TC-035389.step1.purchase.json](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035389.step1.purchase.json) | `tables sent: 005, 031, 030, 032, 049` | Add Table 056 sub-table 09 (MasterCard MIT/CIT category). |
| [TC-035323](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L142) (BR58_TS5_TC10) | 2 | `FIELD_78` | [TD-TC-035323.step2.reversal.json](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035323.step2.reversal.json#L10) | `8073` | A value that meets: Transaction Type '8' = Purchase reversal; Card Type '073' = see Appendix E. |
| [TC-035356](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L169) (BR58_TS6_TC10) | 1 | `FIELD_78` | [TD-TC-035356.step1.purchase.json](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035356.step1.purchase.json#L10) | `0073` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '073' = see Appendix E. |
| [TC-035356](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L169) (BR58_TS6_TC10) | 2 | `FIELD_78` | [TD-TC-035356.step2.reversal.json](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035356.step2.reversal.json#L10) | `8073` | A value that meets: Transaction Type '8' = Purchase reversal; Card Type '073' = see Appendix E. |
| [TC-035178](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L13) (BR58_TS1_TC16) | 1 | `FIELD_78` | [TD-TC-035178.step1.purchase.json](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035178.step1.purchase.json#L10) | `0073` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '073' = see Appendix E. |
| [TC-035178](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L13) (BR58_TS1_TC16) | 2 | `FIELD_78` | [TD-TC-035178.step2.reversal.json](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035178.step2.reversal.json#L10) | `8073` | A value that meets: Transaction Type '8' = Purchase reversal; Card Type '073' = see Appendix E. |
| [TC-035389](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L196) (BR58_TS7_TC10) | 1 | `FIELD_78` | [TD-TC-035389.step1.purchase.json](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035389.step1.purchase.json#L10) | `0073` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '073' = see Appendix E. |
| [TC-035389](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L196) (BR58_TS7_TC10) | 2 | `FIELD_78` | [TD-TC-035389.step2.reversal.json](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035389.step2.reversal.json#L10) | `8073` | A value that meets: Transaction Type '8' = Purchase reversal; Card Type '073' = see Appendix E. |
| [TC-035389](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L196) (BR58_TS7_TC10) | 2 | `COF_INDICATORS_MISSING` | [TD-TC-035389.step2.reversal.json](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035389.step2.reversal.json) | `tables sent: 005, 031, 030, 032, 049` | Add Table 056 sub-table 09 (MasterCard MIT/CIT category). |
| [TC-035276](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L103) (BR58_TS3_TC32) | 1 | `FIELD_78` | [TD-TC-035276.json](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035276.json#L10) | `C073` | A value that meets: Transaction Type 'C' = Mail/Phone Reversal; Card Type '073' = see Appendix E. |
| [TC-035575](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L357) (BR58_TS1_TC2) | 1 | `FIELD_78` | [TD-TC-035575.json](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035575.json#L10) | `0073` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '073' = see Appendix E. |
| … | | 2 more in the sheet (Findings, filter on D-09) | | | |

Scenarios: BR58_TS1 (5), BR58_TS7 (4), BR58_TS5 (2), BR58_TS6 (2), BR58_TS3 (1)

**How to check by hand:** Compare the failing field with the field the test case deliberately changes (flags DELIBERATE_CONSTRAINT_VIOLATION / method deliberate_violation_*).

**Fix:** Keep every other field valid so the decline can only come from the rule under test.

### 3.3 D-11 - Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)

**7 test cases, 15 findings, 13 test data files** - kind: Test data defect

Rules: `FIELD_78` (9), `FIELD_105_13` (4), `FIELD_EMPTY` (1), `COF_INDICATORS_MISSING` (1).

ATL105:

- Element 78 Prompt Code (Chapter 13), PDF p.400 (printed 13-60): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)."
- Appendix G. Valid Transaction Type Codes, PDF p.546 (printed Appendix G-2): "7 Merchandise return Merchandise return/refund"
- Appendix E. Valid Card Type Codes, PDF p.521 (printed Appendix E-4): "020 Credit Credit"
- Element 13 Card Label (Chapter 13), PDF p.372 (printed 13-32): "Fixed length of four alphanumeric characters; left-aligned and space-filled"
- Section 12.6 Totals Data Segment, PDF p.237 (printed 12-20): "Field Nos. 15–17 are sent up to a maximum of 18 times—once for each of the following card types—in the order shown and only when data occurs for a card type."
- Section 10.1.2.2 Authorization Only Reversal Transaction, PDF p.85 (printed 10-6): "Element No. 5 (Approval Number)—present in the original transaction—must be present and identical in the Authorization Only Reversal transaction."
- Element 5 Approval Number (Chapter 13), PDF p.368 (printed 13-28): "Fixed length of six alphanumeric characters; space-filled"
- Appendix I. Variable Information Data Layouts - POS Additional Information (Table 032), Sub Table 08, PDF p.575 (printed Appendix I-26): "It is merchant’s responsibility to send the indicator as Initial (“I”) or Subsequent Credential on File (“C”) from the terminal for all COF transactions (Authorization, Completion, Cancellation, Reversal etc.)."
- Appendix I. Variable Information Data Layouts - Merchant Supplementary Data (Table 049), Sub Table 02, PDF p.589 (printed Appendix I-40): "This field is required for all subsequent Credential on File transactions."
- Section 10.13.2.4.2 Stored Credential Use Cases, PDF p.144 (printed 10-65): "Table ID 56 (Stored Credentials Transaction Additional Data), Sub Table ID 09 (MIT/CIT category and subcategory data) used to indicate category and subcategory data for Cardholder initiated transaction (CIT) and Merchant initiated transactions (MIT) for MasterCard card type."

What is wrong (one example per kind of problem):

- `FIELD_78` (TC-035449) - '7073' has Card Type '073', not 020 (Credit).
- `FIELD_105_13` (TC-035449) - 'EF  ' is not the CC bucket of a MasterCard Credit card.
- `FIELD_EMPTY` (TC-035277) - The field is empty, but the Approval Number is required on a cancellation.
- `COF_INDICATORS_MISSING` (TC-035378) - Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category).

| Test case | Step | Rule | Where (test data file / field) | Value | Expected / fix |
|---|---|---|---|---|---|
| [TC-035449](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L247) (BR58_TS9_TC6) | 1 | `FIELD_78` | [TD-TC-035449.step1.return.json](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035449.step1.return.json#L10) | `7073` | A value that meets: Transaction Type '7' = Merchandise return; Card Type '073' = see Appendix E. |
| [TC-035449](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L247) (BR58_TS9_TC6) | 3 | `FIELD_105_13` | [TD-TC-035449.step3.totals.json](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035449.step3.totals.json#L20) | `EF  ` | A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket. |
| [TC-035277](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L104) (BR58_TS3_TC33) | 1 | `FIELD_EMPTY` | [TD-TC-035277.json](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035277.json#L23) | `(empty)` | Populate Approval Number. |
| [TC-035378](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L187) (BR58_TS7_TC1) | 1 | `COF_INDICATORS_MISSING` | [TD-TC-035378.json](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035378.json) | `tables sent: 005, 031, 030, 032, 049` | Add Table 056 sub-table 09 (MasterCard MIT/CIT category). |
| [TC-035449](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L247) (BR58_TS9_TC6) | 2 | `FIELD_78` | [TD-TC-035449.step2.void-return.json](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035449.step2.void-return.json#L10) | `U073` | A value that meets: Transaction Type 'U' = Void of a Merchandise Return; Card Type '073' = see Appendix E. |
| [TC-035458](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L255) (BR58_TS10_TC6) | 1 | `FIELD_78` | [TD-TC-035458.step1.return.json](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035458.step1.return.json#L10) | `7073` | A value that meets: Transaction Type '7' = Merchandise return; Card Type '073' = see Appendix E. |
| [TC-035458](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L255) (BR58_TS10_TC6) | 2 | `FIELD_78` | [TD-TC-035458.step2.void-return.json](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035458.step2.void-return.json#L10) | `U073` | A value that meets: Transaction Type 'U' = Void of a Merchandise Return; Card Type '073' = see Appendix E. |
| [TC-035458](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L255) (BR58_TS10_TC6) | 3 | `FIELD_105_13` | [TD-TC-035458.step3.totals.json](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035458.step3.totals.json#L20) | `EF  ` | A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket. |
| [TC-035166](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L1) (BR58_TS1_TC4) | 1 | `FIELD_78` | [TD-TC-035166.json](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035166.json#L10) | `0073` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '073' = see Appendix E. |
| [TC-035194](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L29) (BR58_TS1_TC32) | 1 | `FIELD_78` | [TD-TC-035194.step1.purchase.json](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035194.step1.purchase.json#L10) | `0073` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '073' = see Appendix E. |
| [TC-035194](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L29) (BR58_TS1_TC32) | 2 | `FIELD_105_13` | [TD-TC-035194.step2.totals.json](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035194.step2.totals.json#L20) | `EF  ` | A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket. |
| [TC-035277](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L104) (BR58_TS3_TC33) | 1 | `FIELD_78` | [TD-TC-035277.json](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035277.json#L10) | `S073` | A value that meets: Transaction Type 'S' = Cancellation; Card Type '073' = see Appendix E. |
| … | | 3 more in the sheet (Findings, filter on D-11) | | | |

Scenarios: BR58_TS9 (5), BR58_TS10 (3), BR58_TS1 (3), BR58_TS3 (2), BR58_TS7 (2)

**How to check by hand:** Open the field named in the finding and apply the ATL105 rule quoted with it.

**Fix:** Correct the value as stated in the finding.

### 3.4 D-16 - Follow-on step sends the keyed card's MMYY expiry instead of YYMM

**3 test cases, 3 findings, 3 test data files** - kind: Test data defect

Rules: `FIELD_12` (3).

ATL105:

- Section 10.1.8.2 Track Support Requirements, PDF p.94 (printed 10-15): "The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date (Storage format – YYMM)."
- Section 10.1.1.2 Track Support, PDF p.81 (printed 10-2): "All follow-up transactions should use truncated Track 2 or truncated Track 2 facsimile."

What is wrong (one example per kind of problem):

- `FIELD_12` (TC-035323) - Note: test_data_meta/TD-TC-035323.step2.reversal.meta.json declares CardDiscretionaryBlockData as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '0928' (September 2028). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '2809'; the file repeats '0928', which read as YYMM is month '28' - not a valid month.
- `FIELD_12` (TC-035356) - Note: test_data_meta/TD-TC-035356.step2.reversal.meta.json declares CardDiscretionaryBlockData as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '1230' (December 2030). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '3012'; the file repeats '1230', which read as YYMM is month '30' - not a valid month.
- `FIELD_12` (TC-035389) - Note: test_data_meta/TD-TC-035389.step2.reversal.meta.json declares CardDiscretionaryBlockData as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '0632' (June 2032). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '3206'; the file repeats '0632', which read as YYMM is month '32' - not a valid month.

| Test case | Step | Rule | Where (test data file / field) | Value | Expected / fix |
|---|---|---|---|---|---|
| [TC-035323](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L142) (BR58_TS5_TC10) | 2 | `FIELD_12` | [TD-TC-035323.step2.reversal.json](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035323.step2.reversal.json#L15) | `0928` | A value that meets: Follow-on transaction: expiry as YYMM only (original MMYY 0928 -> 2809). |
| [TC-035356](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L169) (BR58_TS6_TC10) | 2 | `FIELD_12` | [TD-TC-035356.step2.reversal.json](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035356.step2.reversal.json#L15) | `1230` | A value that meets: Follow-on transaction: expiry as YYMM only (original MMYY 1230 -> 3012). |
| [TC-035389](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L196) (BR58_TS7_TC10) | 2 | `FIELD_12` | [TD-TC-035389.step2.reversal.json](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035389.step2.reversal.json#L15) | `0632` | A value that meets: Follow-on transaction: expiry as YYMM only (original MMYY 0632 -> 3206). |

Scenarios: BR58_TS5 (1), BR58_TS6 (1), BR58_TS7 (1)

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
- Section 11.1 Financial Transactions (Data Section No. 3), PDF p.168 (printed 11-5): "All Financial Transaction Requests contain none, one, or more of the following data segments in Field Nos. 4–9."

What is wrong (one example per kind of problem):

- `X_NEG_PREMISE` (TC-035276) - ATL105 Section 10.1.2 lists Mail/Phone Reversal among the point-of-sale transactions supported for credit card processing.
- `X_NEG_PREMISE` (TC-035575) - PDF p.407 (printed 13-67) mentions the segment but does not make it required. The test case's own citation for p.407 (spec_basis, ATL105) reads "001-61 Fleet Data Segment (No. 101) 001-381 Product Code Data Segment (No. 102) 001-3334 EBT Data Segment (No. 103)" - it says nothing about EBT Data Segment. Section 11.1 lists Segment 103 as conditional (C): it is sent only when the transaction needs its data, and nothing in this MasterCard Credit test needs it - so leaving it out is correct and BUYPASS has no reason to decline.

| Test case | Step | Rule | Where (test data file / field) | Value | Expected / fix |
|---|---|---|---|---|---|
| [TC-035276](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L103) (BR58_TS3_TC32) | - | `X_NEG_PREMISE` | test case test_objective | `Single rule broken: Mail/Phone Reversal … -> declined` | Remove or rewrite the test around a rule ATL105 states. |
| [TC-035575](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L357) (BR58_TS1_TC2) | - | `X_NEG_PREMISE` | test case test_objective | `EBT Data Segment (segment 103) omitted w… requires it` | Remove the test or rewrite it around a rule ATL105 states. |

Scenarios: BR58_TS3 (1), BR58_TS1 (1)

**How to check by hand:** Read the test objective, then the cited ATL105 rule: the transaction/field is supported or required.

**Fix:** Remove the test or rewrite it around a rule ATL105 states.

### 4.2 C-04 - Expected Response Code not stated for a step, or several codes accepted

**4 test cases, 4 findings** - kind: Test case issue to correct

Rules: `EXPECTED_RESPONSE_OPEN` (4).

ATL105:

- Element 83 Response Code (Chapter 13), PDF p.404 (printed 13-64): "0 Approved—Purchase/Capture"
- Element 83 Response Code (Chapter 13), PDF p.404 (printed 13-64): "2 Approved—Authorization only"

What is wrong (one example per kind of problem):

- `EXPECTED_RESPONSE_OPEN` (TC-035449) - The expected response is left open ('?'), so a run cannot pass or fail on the Response Code. Element 83 has a separate approval code for each kind of transaction.
- `EXPECTED_RESPONSE_OPEN` (TC-035277) - The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the cancellation step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns.

| Test case | Step | Rule | Where (test data file / field) | Value | Expected / fix |
|---|---|---|---|---|---|
| [TC-035449](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L247) (BR58_TS9_TC6) | - | `EXPECTED_RESPONSE_OPEN` | test case step 1 expected_response | `? (FLAG)` | State the expected Response Code for this transaction type (from BUYPASS or a reference run). |
| [TC-035277](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L104) (BR58_TS3_TC33) | - | `EXPECTED_RESPONSE_OPEN` | test case expected_response.response_code (step 1) | `any of 0, 2` | State the one expected Response Code for this transaction type (from BUYPASS or a reference run). |
| [TC-035458](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L255) (BR58_TS10_TC6) | - | `EXPECTED_RESPONSE_OPEN` | test case step 1 expected_response | `? (FLAG)` | State the expected Response Code for this transaction type (from BUYPASS or a reference run). |
| [TC-035450](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L248) (BR58_TS9_TC7) | - | `EXPECTED_RESPONSE_OPEN` | test case step 1 expected_response | `? (FLAG)` | State the expected Response Code for this transaction type (from BUYPASS or a reference run). |

Scenarios: BR58_TS9 (2), BR58_TS10 (1), BR58_TS3 (1)

**How to check by hand:** Open tx_legs[i].expect / steps[i].expected_response: no response_code value; or expected_response.response_code.acceptable_values lists several approval codes (e.g. 0 and 2) for a non-totals step. Approved-Totals codes 5/6/B/D/N/W for a Totals Request are accepted (Element 83, p.404-405).

**Fix:** State the expected Response Code (from BUYPASS or a reference run).

## 5. Citation issues (the ATL105 text quoted in the test cases)

### 5.1 Q-03 - Quote is not word-for-word

**1 test case, 1 finding** - kind: Citation issue

Rules: `QUOTE_PARAPHRASED` (1).

What is wrong (one example per kind of problem):

- `QUOTE_PARAPHRASED` (TC-035378) - The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form.

| Test case | Step | Rule | Where (test data file / field) | Value | Expected / fix |
|---|---|---|---|---|---|
| [TC-035378](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L187) (BR58_TS7_TC1) | - | `QUOTE_PARAPHRASED` | test case spec_basis | `stored credential POS Entry Mode value of '10'` | Quote the text exactly as it appears on the page. |

Scenarios: BR58_TS7 (1)

**How to check by hand:** Compare the quote with the page text.

**Fix:** Quote word for word.

## 6. Values awaiting client input or run-time values (BLOCKED, not defects)

### 6.1 I-01 - Terminal Identifier is a generated placeholder

**14 test cases, 14 findings** - kind: Awaiting client input / run-time value

Rules: `TERMINAL_PLACEHOLDER` (14).

ATL105:

- Element 102 Terminal Identifier (Chapter 13), PDF p.417 (printed 13-77): "The Terminal Identifier must be assigned by and set up at BUYPASS."
- Element 102 Terminal Identifier (Chapter 13), PDF p.417 (printed 13-77): "State Code (Pos. Nos. 3–4) Any valid 2-character State Code (ANSI® Code)."
- Appendix D. Valid State Codes, PDF p.515 (printed Appendix D-2): "Oregon OR 41"

What is wrong (one example per kind of problem):

- `TERMINAL_PLACEHOLDER` (TC-035323) - The test case flags the merchant as a placeholder (MERCHANT_PLACEHOLDER), so 'JX41894821001' was generated, not assigned by BUYPASS. Its State Code (positions 3-4) '41' = Oregon (OR), United States.

| Test case | Step | Rule | Where (test data file / field) | Value | Expected / fix |
|---|---|---|---|---|---|
| [TC-035323](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L142) (BR58_TS5_TC10) | - | `TERMINAL_PLACEHOLDER` | Standard Message Data Segment -> TerminalIdentifier (every step) | `JX41894821001` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. |
| [TC-035356](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L169) (BR58_TS6_TC10) | - | `TERMINAL_PLACEHOLDER` | Standard Message Data Segment -> TerminalIdentifier (every step) | `JX41894821001` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. |
| [TC-035178](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L13) (BR58_TS1_TC16) | - | `TERMINAL_PLACEHOLDER` | Standard Message Data Segment -> TerminalIdentifier (every step) | `JX41894821001` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. |
| [TC-035389](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L196) (BR58_TS7_TC10) | - | `TERMINAL_PLACEHOLDER` | Standard Message Data Segment -> TerminalIdentifier (every step) | `JX41894821001` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. |
| [TC-035449](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L247) (BR58_TS9_TC6) | - | `TERMINAL_PLACEHOLDER` | Standard Message Data Segment -> TerminalIdentifier (every step) | `JX41894821001` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. |
| [TC-035458](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L255) (BR58_TS10_TC6) | - | `TERMINAL_PLACEHOLDER` | Standard Message Data Segment -> TerminalIdentifier (every step) | `JX41894821001` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. |
| [TC-035276](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L103) (BR58_TS3_TC32) | - | `TERMINAL_PLACEHOLDER` | Standard Message Data Segment -> TerminalIdentifier (every step) | `JX41894821001` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. |
| [TC-035575](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L357) (BR58_TS1_TC2) | - | `TERMINAL_PLACEHOLDER` | Standard Message Data Segment -> TerminalIdentifier (every step) | `JX41894821001` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. |
| [TC-035166](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L1) (BR58_TS1_TC4) | - | `TERMINAL_PLACEHOLDER` | Standard Message Data Segment -> TerminalIdentifier (every step) | `JX41894821001` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. |
| [TC-035194](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L29) (BR58_TS1_TC32) | - | `TERMINAL_PLACEHOLDER` | Standard Message Data Segment -> TerminalIdentifier (every step) | `JX41894821001` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. |
| [TC-035277](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L104) (BR58_TS3_TC33) | - | `TERMINAL_PLACEHOLDER` | Standard Message Data Segment -> TerminalIdentifier (every step) | `JX41894821001` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. |
| [TC-035378](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L187) (BR58_TS7_TC1) | - | `TERMINAL_PLACEHOLDER` | Standard Message Data Segment -> TerminalIdentifier (every step) | `JX41894821001` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. |
| … | | 2 more in the sheet (Findings, filter on I-01) | | | |

Scenarios: BR58_TS1 (5), BR58_TS7 (2), BR58_TS9 (2), BR58_TS3 (2), BR58_TS5 (1), BR58_TS6 (1), BR58_TS10 (1)

**How to check by hand:** merchant_provenance = placeholder; flags MERCHANT_PLACEHOLDER.

**Fix:** Client / BUYPASS to supply the real Terminal Identifier.

### 6.2 I-04 - EMV chip data is generated, not from a card / simulator

**8 test cases, 17 findings** - kind: Awaiting client input / run-time value

Rules: `EMV_CA_CHECKSUM_SAMPLE` (8), `EMV_PLACEHOLDER_CRYPTO` (8), `EMV_CONTACTLESS_TEMPLATE` (1).

ATL105:

- Element 190 EMV Chip Data (Chapter 13), PDF p.478 (printed 13-138): "All data elements must contain the exact values that were present on the card to terminal interface."
- Element 187 CA Public Key File Checksum (Chapter 13), PDF p.477 (printed 13-137): "Once received, the checksum must be used for all subsequent EMV transaction requests from this device."
- Appendix R. EMV Chip Data Example, PDF p.697 (printed Appendix R-1): "The below table does not contain complete list of tags."

What is wrong (one example per kind of problem):

- `EMV_CA_CHECKSUM_SAMPLE` (TC-035178) - The format is right (25 digits), but the value must be the checksum received in the device's last CA Public Key File Load; the test case marks it as a configured test-data value.
- `EMV_PLACEHOLDER_CRYPTO` (TC-035178) - ATL105 requires the exact values from the card-to-terminal interface; generated values cannot be authenticated by the issuer.
- `EMV_CONTACTLESS_TEMPLATE` (TC-035458) - The contactless request carries the same tags as the contact requests and no contactless-specific tag (9F6E, 9F6D, 9F7C, 9F66). ATL105 Appendix R lists an example only, so this cannot be decided from the spec.

| Test case | Step | Rule | Where (test data file / field) | Value | Expected / fix |
|---|---|---|---|---|---|
| [TC-035178](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L13) (BR58_TS1_TC16) | - | `EMV_CA_CHECKSUM_SAMPLE` | EMV Request Data Segment -> CAPublicKeyFileChecksum (every EMV request) | `2012091700000100000102171` | Confirm the checksum of the host's current CA Public Key file before execution. |
| [TC-035178](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L13) (BR58_TS1_TC16) | - | `EMV_PLACEHOLDER_CRYPTO` | EMV Request Data Segment -> EMVChipData (every EMV request) | `9F26=7D310221FEAC0F9D, 9F36=FEE2, 9F37=6…5=8000008000` | Produce the chip data with a card simulator / HSM before execution. |
| [TC-035458](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L255) (BR58_TS10_TC6) | - | `EMV_CONTACTLESS_TEMPLATE` | EMV Request Data Segment -> EMVChipData (every EMV request) | `22 tags, CVM 9F34 = 5E0302` | Confirm the contactless chip data with a MasterCard contactless (M/Chip) kernel trace. |
| [TC-035449](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L247) (BR58_TS9_TC6) | - | `EMV_CA_CHECKSUM_SAMPLE` | EMV Request Data Segment -> CAPublicKeyFileChecksum (every EMV request) | `2012091700000100000102171` | Confirm the checksum of the host's current CA Public Key file before execution. |
| [TC-035449](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L247) (BR58_TS9_TC6) | - | `EMV_PLACEHOLDER_CRYPTO` | EMV Request Data Segment -> EMVChipData (every EMV request) | `9F26=FFBA3A518DE9B7B1, 9F36=8FF6, 9F37=6…5=8000008000` | Produce the chip data with a card simulator / HSM before execution. |
| [TC-035458](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L255) (BR58_TS10_TC6) | - | `EMV_CA_CHECKSUM_SAMPLE` | EMV Request Data Segment -> CAPublicKeyFileChecksum (every EMV request) | `2012091700000100000102171` | Confirm the checksum of the host's current CA Public Key file before execution. |
| [TC-035458](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L255) (BR58_TS10_TC6) | - | `EMV_PLACEHOLDER_CRYPTO` | EMV Request Data Segment -> EMVChipData (every EMV request) | `9F26=D5E93437A12E22C3, 9F36=49FA, 9F37=A…5=8000008000` | Produce the chip data with a card simulator / HSM before execution. |
| [TC-035575](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L357) (BR58_TS1_TC2) | - | `EMV_CA_CHECKSUM_SAMPLE` | EMV Request Data Segment -> CAPublicKeyFileChecksum (every EMV request) | `2012091700000100000102171` | Confirm the checksum of the host's current CA Public Key file before execution. |
| [TC-035575](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L357) (BR58_TS1_TC2) | - | `EMV_PLACEHOLDER_CRYPTO` | EMV Request Data Segment -> EMVChipData (every EMV request) | `9F26=C96AD053157201A1, 9F36=06F6, 9F37=F…5=8000008000` | Produce the chip data with a card simulator / HSM before execution. |
| [TC-035166](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L1) (BR58_TS1_TC4) | - | `EMV_CA_CHECKSUM_SAMPLE` | EMV Request Data Segment -> CAPublicKeyFileChecksum (every EMV request) | `2012091700000100000102171` | Confirm the checksum of the host's current CA Public Key file before execution. |
| [TC-035166](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L1) (BR58_TS1_TC4) | - | `EMV_PLACEHOLDER_CRYPTO` | EMV Request Data Segment -> EMVChipData (every EMV request) | `9F26=6AB0BB2AE64DD225, 9F36=C5F4, 9F37=B…5=8000008000` | Produce the chip data with a card simulator / HSM before execution. |
| [TC-035194](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L29) (BR58_TS1_TC32) | - | `EMV_CA_CHECKSUM_SAMPLE` | EMV Request Data Segment -> CAPublicKeyFileChecksum (every EMV request) | `2012091700000100000102171` | Confirm the checksum of the host's current CA Public Key file before execution. |
| … | | 5 more in the sheet (Findings, filter on I-04) | | | |

Scenarios: BR58_TS1 (10), BR58_TS9 (4), BR58_TS10 (3)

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

- `TOTALS_VERSION_PLACEHOLDER` (TC-035449) - ATL105 requires the device's hardware, software and firmware versions on a Totals Request. The test case generated random values, so they do not identify a certified device.

| Test case | Step | Rule | Where (test data file / field) | Value | Expected / fix |
|---|---|---|---|---|---|
| [TC-035449](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L247) (BR58_TS9_TC6) | 3 | `TOTALS_VERSION_PLACEHOLDER` | [TD-TC-035449.step3.totals.json](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035449.step3.totals.json) | `6JI9MNHO, 66W1PDM8, QOM2JO7A` | Use the versions of the certified device that runs the test. |
| [TC-035458](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L255) (BR58_TS10_TC6) | 3 | `TOTALS_VERSION_PLACEHOLDER` | [TD-TC-035458.step3.totals.json](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035458.step3.totals.json) | `Q9LA42P7, SUZJ70JA, SMJXE7AA` | Use the versions of the certified device that runs the test. |
| [TC-035194](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L29) (BR58_TS1_TC32) | 2 | `TOTALS_VERSION_PLACEHOLDER` | [TD-TC-035194.step2.totals.json](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035194.step2.totals.json) | `6XFMQP3D, 3U6ATXGM, HIW1Y2C8` | Use the versions of the certified device that runs the test. |
| [TC-035450](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L248) (BR58_TS9_TC7) | 2 | `TOTALS_VERSION_PLACEHOLDER` | [TD-TC-035450.step2.totals.json](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035450.step2.totals.json) | `AT8E81SA, EE1MFV0K, N41DVHE7` | Use the versions of the certified device that runs the test. |

Scenarios: BR58_TS9 (2), BR58_TS10 (1), BR58_TS1 (1)

**How to check by hand:** Hardware/Software/Firmware Version hold random strings.

**Fix:** Client to supply the versions of the certified device.

### 6.4 I-12 - Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value)

**14 test cases, 54 findings, 21 test data files** - kind: Awaiting client input / run-time value

Rules: `KB_DECLARED_STAND_IN` (54).

What is wrong (one example per kind of problem):

- `KB_DECLARED_STAND_IN` (TC-035323) - Declared stand-in: test_data_meta/TD-TC-035323.step1.purchase.meta.json lists AccountNumber = '5560910391128189' as awaiting_client_value. The validator reported D-09 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5560910391128189'.
- `KB_DECLARED_STAND_IN` (TC-035323) - Declared stand-in: test_data_meta/TD-TC-035323.step1.purchase.meta.json lists CardDiscretionaryBlockData = '0928' as awaiting_client_value (replaced by data read from the card (p.371) of the client's test card, together with its Account Number). The validator reported D-09 X_TD_DIFFERS_FROM_TC: Card Discretionary Block Data is sent although the test case omits it - The test case leaves Card Discretionary Block Data out (method awaiting_client_value), but the file sends '0928'.
- `KB_DECLARED_STAND_IN` (TC-035323) - Declared stand-in: test_data_meta/TD-TC-035323.step1.purchase.meta.json lists EncryptedPINBlockData = '2801BBB04EE0D2F865FE550755F94021D4E7' as awaiting_client_value (replaced by DUKPT PIN block from the client's EBT test card and key; not required for a completion (p.382)). The validator reported D-09 X_TD_DIFFERS_FROM_TC: Encrypted PIN Block Data is sent although the test case omits it - The test case leaves Encrypted PIN Block Data out (method awaiting_client_value), but the file sends '2801BBB04EE0D2F865FE550755F94021D4E7'.
- `KB_DECLARED_STAND_IN` (TC-035323) - Declared stand-in: test_data_meta/TD-TC-035323.step2.reversal.meta.json lists AccountNumber = '5560910391128189' as awaiting_client_value. The validator reported D-09 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5560910391128189'.
- `KB_DECLARED_STAND_IN` (TC-035323) - Declared stand-in: test_data_meta/TD-TC-035323.step2.reversal.meta.json lists CardDiscretionaryBlockData = '0928' as awaiting_client_value (replaced by expiration date YYMM (follow-on, p.105) of the client's test card, together with its Account Number). The validator reported D-09 X_TD_DIFFERS_FROM_TC: Card Discretionary Block Data is sent although the test case omits it - The test case leaves Card Discretionary Block Data out (method awaiting_client_value), but the file sends '0928'.
- `KB_DECLARED_STAND_IN` (TC-035356) - Declared stand-in: test_data_meta/TD-TC-035356.step1.purchase.meta.json lists EncryptedPINBlockData = 'D2B411EC8B6E42A5F2C86D706A80B0A0DE5D' as awaiting_client_value (replaced by DUKPT PIN block from the client's EBT test card and key; not required for a completion (p.382)). The validator reported D-09 X_TD_DIFFERS_FROM_TC: Encrypted PIN Block Data is sent although the test case omits it - The test case leaves Encrypted PIN Block Data out (method awaiting_client_value), but the file sends 'D2B411EC8B6E42A5F2C86D706A80B0A0DE5D'.
- `KB_DECLARED_STAND_IN` (TC-035178) - Declared stand-in: test_data_meta/TD-TC-035178.step1.purchase.meta.json lists EncryptedPINBlockData = '55AE774ED96A24495AC23598EFBACC2CA77A' as awaiting_client_value (replaced by DUKPT PIN block from the client's EBT test card and key; not required for a completion (p.382)). The validator reported D-09 X_TD_DIFFERS_FROM_TC: Encrypted PIN Block Data is sent although the test case omits it - The test case leaves Encrypted PIN Block Data out (method awaiting_client_value), but the file sends '55AE774ED96A24495AC23598EFBACC2CA77A'.
- `KB_DECLARED_STAND_IN` (TC-035389) - Declared stand-in: test_data_meta/TD-TC-035389.step1.purchase.meta.json lists EncryptedPINBlockData = '0466F3CB2115A099D25A69710FF59BF98F64' as awaiting_client_value (replaced by DUKPT PIN block from the client's EBT test card and key; not required for a completion (p.382)). The validator reported D-09 X_TD_DIFFERS_FROM_TC: Encrypted PIN Block Data is sent although the test case omits it - The test case leaves Encrypted PIN Block Data out (method awaiting_client_value), but the file sends '0466F3CB2115A099D25A69710FF59BF98F64'.
- `KB_DECLARED_STAND_IN` (TC-035449) - Declared stand-in: test_data_meta/TD-TC-035449.step1.return.meta.json lists AccountNumber = '5565060648201655' as awaiting_client_value. The validator reported D-06 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5565060648201655'.
- `KB_DECLARED_STAND_IN` (TC-035449) - Declared stand-in: test_data_meta/TD-TC-035449.step1.return.meta.json lists CardDiscretionaryBlockData = '31032010811816140010' as awaiting_client_value (replaced by data read from the card (p.371) of the client's test card, together with its Account Number). The validator reported D-06 X_TD_DIFFERS_FROM_TC: Card Discretionary Block Data is sent although the test case omits it - The test case leaves Card Discretionary Block Data out (method awaiting_client_value), but the file sends '31032010811816140010'.
- `KB_DECLARED_STAND_IN` (TC-035449) - Declared stand-in: test_data_meta/TD-TC-035449.step1.return.meta.json lists EncryptedPINBlockData = 'A1C9D6F67A0D83724D7589DADBF39F316DE7' as awaiting_client_value (replaced by DUKPT PIN block from the client's EBT test card and key; not required for a completion (p.382)). The validator reported D-06 X_TD_DIFFERS_FROM_TC: Encrypted PIN Block Data is sent although the test case omits it - The test case leaves Encrypted PIN Block Data out (method awaiting_client_value), but the file sends 'A1C9D6F67A0D83724D7589DADBF39F316DE7'.
- `KB_DECLARED_STAND_IN` (TC-035449) - Declared stand-in: test_data_meta/TD-TC-035449.step2.void-return.meta.json lists AccountNumber = '5565060648201655' as awaiting_client_value. The validator reported D-06 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5565060648201655'.

| Test case | Step | Rule | Where (test data file / field) | Value | Expected / fix |
|---|---|---|---|---|---|
| [TC-035323](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L142) (BR58_TS5_TC10) | 1 | `KB_DECLARED_STAND_IN` | [TD-TC-035323.step1.purchase.json](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035323.step1.purchase.json#L14) | `5560910391128189` | Client to supply the value; recalculate the segment length when it is filled in. |
| [TC-035323](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L142) (BR58_TS5_TC10) | 1 | `KB_DECLARED_STAND_IN` | [TD-TC-035323.step1.purchase.json](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035323.step1.purchase.json#L15) | `0928` | Client to supply the value; recalculate the segment length when it is filled in. |
| [TC-035323](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L142) (BR58_TS5_TC10) | 1 | `KB_DECLARED_STAND_IN` | [TD-TC-035323.step1.purchase.json](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035323.step1.purchase.json#L16) | `2801BBB04EE0D2F865FE550755F94021D4E7` | Client to supply the value; recalculate the segment length when it is filled in. |
| [TC-035323](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L142) (BR58_TS5_TC10) | 2 | `KB_DECLARED_STAND_IN` | [TD-TC-035323.step2.reversal.json](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035323.step2.reversal.json#L14) | `5560910391128189` | Client to supply the value; recalculate the segment length when it is filled in. |
| [TC-035323](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L142) (BR58_TS5_TC10) | 2 | `KB_DECLARED_STAND_IN` | [TD-TC-035323.step2.reversal.json](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035323.step2.reversal.json#L15) | `0928` | Client to supply the value; recalculate the segment length when it is filled in. |
| [TC-035356](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L169) (BR58_TS6_TC10) | 1 | `KB_DECLARED_STAND_IN` | [TD-TC-035356.step1.purchase.json](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035356.step1.purchase.json#L16) | `D2B411EC8B6E42A5F2C86D706A80B0A0DE5D` | Client to supply the value; recalculate the segment length when it is filled in. |
| [TC-035178](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L13) (BR58_TS1_TC16) | 1 | `KB_DECLARED_STAND_IN` | [TD-TC-035178.step1.purchase.json](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035178.step1.purchase.json#L16) | `55AE774ED96A24495AC23598EFBACC2CA77A` | Client to supply the value; recalculate the segment length when it is filled in. |
| [TC-035389](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L196) (BR58_TS7_TC10) | 1 | `KB_DECLARED_STAND_IN` | [TD-TC-035389.step1.purchase.json](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035389.step1.purchase.json#L16) | `0466F3CB2115A099D25A69710FF59BF98F64` | Client to supply the value; recalculate the segment length when it is filled in. |
| [TC-035449](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L247) (BR58_TS9_TC6) | 1 | `KB_DECLARED_STAND_IN` | [TD-TC-035449.step1.return.json](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035449.step1.return.json#L14) | `5565060648201655` | Client to supply the value; recalculate the segment length when it is filled in. |
| [TC-035449](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L247) (BR58_TS9_TC6) | 1 | `KB_DECLARED_STAND_IN` | [TD-TC-035449.step1.return.json](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035449.step1.return.json#L15) | `31032010811816140010` | Client to supply the value; recalculate the segment length when it is filled in. |
| [TC-035449](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L247) (BR58_TS9_TC6) | 1 | `KB_DECLARED_STAND_IN` | [TD-TC-035449.step1.return.json](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035449.step1.return.json#L16) | `A1C9D6F67A0D83724D7589DADBF39F316DE7` | Client to supply the value; recalculate the segment length when it is filled in. |
| [TC-035449](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L247) (BR58_TS9_TC6) | 2 | `KB_DECLARED_STAND_IN` | [TD-TC-035449.step2.void-return.json](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035449.step2.void-return.json#L14) | `5565060648201655` | Client to supply the value; recalculate the segment length when it is filled in. |
| … | | 42 more in the sheet (Findings, filter on I-12) | | | |

Scenarios: BR58_TS1 (19), BR58_TS7 (8), BR58_TS9 (8), BR58_TS5 (5), BR58_TS6 (5), BR58_TS10 (5), BR58_TS3 (4)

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

- `X_NEG_RANDOM_TERMINAL` (TC-035179) - Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule.

| Test case | Step | Rule | Where (test data file / field) | Value | Expected / fix |
|---|---|---|---|---|---|
| [TC-035179](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L14) (BR58_TS1_TC17) | 2 | `X_NEG_RANDOM_TERMINAL` | [TD-TC-035179.step2.reversal.json](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035179.step2.reversal.json#L9) | `JX41894821002` | Use a second real terminal of the same merchant. |

Scenarios: BR58_TS1 (1)

**How to check by hand:** Read the follow-on step's Terminal Identifier: method deliberate_violation_missing_carry, a generated value.

**Fix:** Use a second real terminal of the same merchant so the decline proves the same-device rule.

### 7.2 S-01 - Expiry format for stored credentials (entry mode 10) not stated

**2 test cases, 2 findings** - kind: To confirm with BUYPASS / SME

Rules: `COF_EXPIRY_FORMAT` (2).

ATL105:

- Element 12 Card Discretionary Block Data (Chapter 13), PDF p.372 (printed 13-32): "For a card whose number has been manually entered, the expiration date is in MMYY format"
- Section 10.1.8.2 Track Support Requirements, PDF p.94 (printed 10-15): "The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date (Storage format – YYMM)."

What is wrong (one example per kind of problem):

- `COF_EXPIRY_FORMAT` (TC-035389) - The stored-credential steps send the expiry as MMYY, the format for manually entered cards. ATL105 also says that card data the merchant stored is sent as Account Number = YYMM. Entry mode 10 uses stored credentials, and the spec does not say which of the two applies.

| Test case | Step | Rule | Where (test data file / field) | Value | Expected / fix |
|---|---|---|---|---|---|
| [TC-035389](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L196) (BR58_TS7_TC10) | - | `COF_EXPIRY_FORMAT` | Card Discretionary Block Data (entry mode 10 steps) | `0632` | Confirm the expiry format for entry mode 10 with BUYPASS. |
| [TC-035378](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L187) (BR58_TS7_TC1) | - | `COF_EXPIRY_FORMAT` | Card Discretionary Block Data (entry mode 10 steps) | `0431` | Confirm the expiry format for entry mode 10 with BUYPASS. |

Scenarios: BR58_TS7 (2)

**How to check by hand:** See finding text.

**Fix:** Confirm with BUYPASS.

### 7.3 S-06 - Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts

**1 test case, 1 finding, 1 test data file** - kind: To confirm with BUYPASS / SME

Rules: `TOTALS_NEGATIVE_NET` (1).

ATL105:

- Section 9.2 Local Totals, PDF p.72 (printed 9-8): "A Merchandise Return increases the count and decreases the dollar amount for the corresponding category as well as the grand total."
- Element 15 Card Type Total Amount (Chapter 13), PDF p.374 (printed 13-34): "Fixed length of eight digits with two assumed decimal places"

What is wrong (one example per kind of problem):

- `TOTALS_NEGATIVE_NET` (TC-035450) - Section 9.2: a Merchandise Return increases the count and decreases the dollar amount, so the card bucket nets to count 00001 and amount -$15.00. Card Type Total Amount (Element 15) is a fixed-length unsigned 8-digit amount and ATL105 does not say how a negative net amount is sent; the file sends 00000000.

| Test case | Step | Rule | Where (test data file / field) | Value | Expected / fix |
|---|---|---|---|---|---|
| [TC-035450](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl#L248) (BR58_TS9_TC7) | 2 | `TOTALS_NEGATIVE_NET` | [TD-TC-035450.step2.totals.json](../../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_deluxe_ebt/test_data/TD-TC-035450.step2.totals.json) | `count 00001, amount 00000000, grand total 00000000` | Confirm with BUYPASS how a negative net amount is reported in the Totals Request. |

Scenarios: BR58_TS9 (1)

**How to check by hand:** Open the Totals Request file: count 00001 is right (a return increases the count), the amount nets to minus the return amount, and the file sends 00000000.

**Fix:** Confirm with BUYPASS how a negative net amount is reported in the Totals Request.

## 8. Negative tests - intended violations (correct)

6 negative test cases break their rule as designed (6 findings). They are not defects; check that each test breaks only that rule.

| Rule | Findings | Example |
|---|---:|---|
| `LINK_SEQUENCENUMBER` | 4 | TC-035323 step 2: Step 2: same sequence number as the original - check failed - Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined |
| `FIELD_EMPTY` | 1 | TC-035276 step 1: Approval Number is empty - There is no original transaction, so there is no Approval Number to copy. |
| `LINK_TERMINALIDENTIFIER` | 1 | TC-035179 step 2: Step 2: same terminal as the original - check failed - Single rule broken: Purchase/Capture -> Purchase Reversal with Terminal Identifier not matching the original -> declined |

## 9. AI validator rules that did not apply to this run (value checked - correct)

| Rule | Findings | Test cases | Why the value is correct |
|---|---:|---:|---|

Replaced by the extended checks for this run: `SAME_REQUEST_AS_OTHER_TC` (compared only Segment 100 and Tables 005/031, so test cases with extra segments looked identical) and `EXTRA_SEGMENTS` (the trained validator did not read segments 101-153; section 2 point 2 now checks them).

Run-wide checks (all 365 test cases of the run were validated so that these checks see every test case): 12 single-step test cases send the same request as an earlier test case (all segments compared); 362 new transactions checked for a unique Sequence Number per terminal, 0 duplicate(s).

## 10. Result per scenario

| Scenario | Name | Context | Test cases | FAIL | BLOCKED | REVIEW | PASS | DEVICE | Main defects |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| BR58_TS1 | Purchase/Capture – EMV Contact Chip | GENERAL | 5 | 5 | 0 | 0 | 0 | 0 | D-09 (5), D-11 (3), C-02 (1) |
| BR58_TS3 | Purchase/Capture – Magnetic Stripe | GENERAL | 2 | 2 | 0 | 0 | 0 | 0 | D-11 (2), D-09 (1), C-02 (1) |
| BR58_TS5 | Purchase/Capture – Manual / Keyed | GENERAL | 1 | 1 | 0 | 0 | 0 | 0 | D-09 (2), D-16 (1) |
| BR58_TS6 | Purchase/Capture – Chip Fallback | GENERAL | 1 | 1 | 0 | 0 | 0 | 0 | D-09 (2), D-16 (1) |
| BR58_TS7 | Purchase/Capture – Credential on File | CARD_NOT_PRESENT-0100 | 2 | 2 | 0 | 0 | 0 | 0 | D-09 (4), D-11 (2), D-16 (1) |
| BR58_TS9 | Merchandise Return – EMV Contact Chip | GENERAL | 2 | 2 | 0 | 0 | 0 | 0 | D-11 (5), D-01 (1) |
| BR58_TS10 | Merchandise Return – EMV Contactless Chip | GENERAL | 1 | 1 | 0 | 0 | 0 | 0 | D-11 (3), D-01 (1) |

## 11. ATL105 references used

| Reference | Section | PDF p. | Printed | Text (verified on the page) |
|---|---|---:|---|---|
| APPD-41 | Appendix D. Valid State Codes | 515 | Appendix D-2 | Oregon OR 41 |
| APPE-020 | Appendix E. Valid Card Type Codes | 521 | Appendix E-4 | 020 Credit Credit |
| APPG-0 | Appendix G. Valid Transaction Type Codes | 545 | Appendix G-1 | 0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion |
| APPG-7 | Appendix G. Valid Transaction Type Codes | 546 | Appendix G-2 | 7 Merchandise return Merchandise return/refund |
| APPG-8 | Appendix G. Valid Transaction Type Codes | 546 | Appendix G-2 | 8 Purchase reversal Purchase reversal/void |
| APPG-C | Appendix G. Valid Transaction Type Codes | 546 | Appendix G-2 | C Mail/Phone Reversal Mail/Telephone reversal/void |
| APPG-S | Appendix G. Valid Transaction Type Codes | 546 | Appendix G-2 | S Cancellation Cancels a stored value card, credit Authorization Only transaction, and debit Authorization Only transaction. |
| APPG-U | Appendix G. Valid Transaction Type Codes | 546 | Appendix G-2 | U Void of a Merchandise Return Void of a merchandise return |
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
| EL86-REV | Element 86 Sequence Number (Chapter 13) | 409 | 13-69 | In the case of a purchase reversal/void or time-out reversal transaction, the Sequence Number must be the same as in the original transaction request. |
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
| S11.1-DS1 | Section 11.1 Financial Transactions (Data Section No. 1) | 167 | 11-4 | All Financial Transaction Requests contain Element Nos. 55 and 63. |
| S11.1-DS3 | Section 11.1 Financial Transactions (Data Section No. 3) | 168 | 11-5 | All Financial Transaction Requests contain none, one, or more of the following data segments in Field Nos. 4–9. |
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

Regenerate: `python knowledge_base/atl105_kb.py validate-run --run C:\Users\F5QGZOJ\Downloads\65_BR_dump_27_11\bank_of_america_deluxe_ebt --out "C:\Users\F5QGZOJ\OneDrive - Fiserv Corp\Desktop\TestAISol\core-auth-ai-validation-framework\regression-artifact-validator\65_BR_dump_27_11_output\bank_of_america_deluxe_ebt" --label 65BR-27-11 --compare-to mastercard_Credit_27_11_24:main:20261127-171107-62a3bc --sheet Bank_of_America_Deluxe_EBT_Defect_Demo_Sheet.md`.

