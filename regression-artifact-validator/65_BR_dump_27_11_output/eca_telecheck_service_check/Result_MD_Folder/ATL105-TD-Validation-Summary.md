# ATL105 validation of 11 test cases of the run and their 14 test data files

**Run:** [eca_telecheck_service_check](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/) (MasterCard Credit run of 27 Nov 2026), build `atl105-full-generated-afcbdad2d0`  
**Specification:** BUYPASS Platform ATL105 Message Format Specifications, release 2026-4 (October 09, 2026). The attached PDF (`BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-4 (1).pdf`) is byte-identical (SHA-256) to the 2026-4 PDF whose text the validator reads, so every page number below can be opened in that PDF.  
**PDF p.** = page number in the PDF viewer; **printed** = page number in the ATL105 page footer.

ATL105 result of each test case, every segment and field: [TC-016671](TC-016671.md), [TC-016809](TC-016809.md), [TC-016665](TC-016665.md), [TC-016697](TC-016697.md), [TC-016678](TC-016678.md), [TC-016808](TC-016808.md), [TC-016604](TC-016604.md), [TC-016619](TC-016619.md), [TC-016651](TC-016651.md), [TC-016815](TC-016815.md), [TC-016675](TC-016675.md). Detailed step-by-step guides for 5 test cases: [TC-016671](../Manual%20Validation/TC-016671-Manual-Validation.md), [TC-016809](../Manual%20Validation/TC-016809-Manual-Validation.md), [TC-016678](../Manual%20Validation/TC-016678-Manual-Validation.md), [TC-016808](../Manual%20Validation/TC-016808-Manual-Validation.md), [TC-016604](../Manual%20Validation/TC-016604-Manual-Validation.md).

## 1. Result at a glance

| Result | Test cases | Meaning |
|---|---:|---|
| **FAIL** | 10 | At least one test data or test case defect that must be fixed |
| **BLOCKED** | 0 | No defect, but a client value or a run-time value is still missing |
| **REVIEW** | 1 | No defect; a citation must be corrected or a point confirmed with BUYPASS |
| **PASS** | 0 | Nothing found |
| **DEVICE** | 0 | Device-only test: no message to BUYPASS; only its ATL105 citations could be checked |
| Total | 11 | 11 send a message to BUYPASS (14 test data files); 0 are device-only or have no test data |

Findings by kind (a test case can have several):

| Kind | Findings | Test cases | Effect on the result |
|---|---:|---:|---|
| Test data defect | 15 | 10 | FAIL |
| Test case defect | 2 | 2 | FAIL |
| Test case issue to correct | 1 | 1 | REVIEW |
| Citation issue | 3 | 3 | REVIEW |
| Awaiting client input / run-time value | 34 | 10 | BLOCKED |
| To confirm with BUYPASS / SME | 1 | 1 | REVIEW |
| Intended violation of a negative test (correct) | 2 | 2 | none |
| Information | 1 | 1 | none |

Data segments in the test data: 100 (10 files), 105 (3 files), 110 (6 files), 111 (11 files), 113 (7 files), 130 (4 files).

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

- `TOTALS_FLOW_MISMATCH` (TC-016665) - Section 9.2 counts each approved transaction into its card bucket: step 1 purchase $0.00: count +1, amount +$0.00. Card Type Total Amount should be 00000000 ($0.00), the file has 00001500; Grand Total should be 00000000, the file has 00001500.

| Test case | Step | Rule | Where (test data file / field) | Value | Expected / fix |
|---|---|---|---|---|---|
| [TC-016665](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L57) (BR13_TS3_TC13) | 2 | `TOTALS_FLOW_MISMATCH` | [TD-TC-016665.step2.totals.json](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016665.step2.totals.json) | `count 00001, amount 00001500, grand total 00001500` | Count 00001, amount 00000000, grand total 00000000 |
| [TC-016697](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L84) (BR13_TS4_TC12) | 2 | `TOTALS_FLOW_MISMATCH` | [TD-TC-016697.step2.totals.json](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016697.step2.totals.json) | `count 00001, amount 00001500, grand total 00001500` | Count 00001, amount 00000000, grand total 00000000 |

Scenarios: BR13_TS3 (1), BR13_TS4 (1)

**How to check by hand:** Open the Totals Request file, read CardLabel / CardTypeTotalCount / CardTypeTotalAmount / GrandTotal and recompute them from the earlier steps of the same test case (Section 9.2).

**Fix:** Compute the totals from the approved steps of the flow; an Authorization Only goes to the AO bucket and is left out of the grand total; a bucket with net count 0 is not sent; count and amount must agree.

### 3.2 D-09 - A negative test breaks more than the one rule it is meant to break

**4 test cases, 4 findings, 4 test data files** - kind: Test data defect

Rules: `MESSAGE_TYPE` (3), `FIELD_78` (1).

ATL105:

- Section 11.1 Financial Transactions (Data Section No. 1), PDF p.167 (printed 11-4): "All Financial Transaction Requests contain Element Nos. 55 and 63."
- Element 78 Prompt Code (Chapter 13), PDF p.400 (printed 13-60): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)."
- Appendix G. Valid Transaction Type Codes, PDF p.545 (printed Appendix G-1): "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion"
- Appendix E. Valid Card Type Codes, PDF p.521 (printed Appendix E-4): "020 Credit Credit"

What is wrong (one example per kind of problem):

- `MESSAGE_TYPE` (TC-016671) - The test data root must be 'Financial Transaction Request' or 'EMV Financial Transaction Request'.
- `FIELD_78` (TC-016809) - '0041' has Card Type '041', not 020 (Credit).

| Test case | Step | Rule | Where (test data file / field) | Value | Expected / fix |
|---|---|---|---|---|---|
| [TC-016671](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L61) (BR13_TS3_TC17) | 1 | `MESSAGE_TYPE` | TD-TC-016671.json | `ECA/TeleCheck Service Transaction Request` | Regenerate the test data file. |
| [TC-016809](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L173) (BR13_TS1_TC1) | 1 | `FIELD_78` | [TD-TC-016809.json](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016809.json#L10) | `0041` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '041' = see Appendix E. |
| [TC-016678](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L68) (BR13_TS3_TC24) | 1 | `MESSAGE_TYPE` | TD-TC-016678.json | `ECA/TeleCheck Service Transaction Request` | Regenerate the test data file. |
| [TC-016808](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L172) (BR13_TS5_TC1) | 1 | `MESSAGE_TYPE` | TD-TC-016808.json | `ECA/TeleCheck Service Transaction Request` | Regenerate the test data file. |

Scenarios: BR13_TS3 (2), BR13_TS1 (1), BR13_TS5 (1)

**How to check by hand:** Compare the failing field with the field the test case deliberately changes (flags DELIBERATE_CONSTRAINT_VIOLATION / method deliberate_violation_*).

**Fix:** Keep every other field valid so the decline can only come from the rule under test.

### 3.3 D-11 - Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)

**6 test cases, 9 findings, 9 test data files** - kind: Test data defect

Rules: `MESSAGE_TYPE` (4), `FIELD_105_13` (3), `FIELD_78` (2).

ATL105:

- Section 11.1 Financial Transactions (Data Section No. 1), PDF p.167 (printed 11-4): "All Financial Transaction Requests contain Element Nos. 55 and 63."
- Element 13 Card Label (Chapter 13), PDF p.372 (printed 13-32): "Fixed length of four alphanumeric characters; left-aligned and space-filled"
- Section 12.6 Totals Data Segment, PDF p.237 (printed 12-20): "Field Nos. 15–17 are sent up to a maximum of 18 times—once for each of the following card types—in the order shown and only when data occurs for a card type."
- Element 78 Prompt Code (Chapter 13), PDF p.400 (printed 13-60): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)."
- Appendix G. Valid Transaction Type Codes, PDF p.545 (printed Appendix G-1): "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion"
- Appendix E. Valid Card Type Codes, PDF p.521 (printed Appendix E-4): "020 Credit Credit"

What is wrong (one example per kind of problem):

- `MESSAGE_TYPE` (TC-016665) - The test data root must be 'Financial Transaction Request' or 'EMV Financial Transaction Request'.
- `FIELD_105_13` (TC-016665) - 'CK  ' is not the CC bucket of a MasterCard Credit card.
- `FIELD_78` (TC-016604) - '0041' has Card Type '041', not 020 (Credit).

| Test case | Step | Rule | Where (test data file / field) | Value | Expected / fix |
|---|---|---|---|---|---|
| [TC-016665](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L57) (BR13_TS3_TC13) | 1 | `MESSAGE_TYPE` | TD-TC-016665.step1.purchase.json | `ECA/TeleCheck Service Transaction Request` | Regenerate the test data file. |
| [TC-016665](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L57) (BR13_TS3_TC13) | 2 | `FIELD_105_13` | [TD-TC-016665.step2.totals.json](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016665.step2.totals.json#L20) | `CK  ` | A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket. |
| [TC-016604](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L1) (BR13_TS1_TC4) | 1 | `FIELD_78` | [TD-TC-016604.json](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016604.json#L10) | `0041` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '041' = see Appendix E. |
| [TC-016697](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L84) (BR13_TS4_TC12) | 1 | `MESSAGE_TYPE` | TD-TC-016697.step1.purchase.json | `ECA/TeleCheck Service Transaction Request` | Regenerate the test data file. |
| [TC-016697](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L84) (BR13_TS4_TC12) | 2 | `FIELD_105_13` | [TD-TC-016697.step2.totals.json](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016697.step2.totals.json#L20) | `CK  ` | A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket. |
| [TC-016619](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L16) (BR13_TS1_TC19) | 1 | `FIELD_78` | [TD-TC-016619.step1.purchase.json](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016619.step1.purchase.json#L10) | `0041` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '041' = see Appendix E. |
| [TC-016619](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L16) (BR13_TS1_TC19) | 2 | `FIELD_105_13` | [TD-TC-016619.step2.totals.json](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016619.step2.totals.json#L20) | `CK  ` | A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket. |
| [TC-016651](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L46) (BR13_TS3_TC2) | 1 | `MESSAGE_TYPE` | TD-TC-016651.json | `ECA/TeleCheck Service Transaction Request` | Regenerate the test data file. |
| [TC-016675](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L65) (BR13_TS3_TC21) | 1 | `MESSAGE_TYPE` | TD-TC-016675.json | `ECA/TeleCheck Service Transaction Request` | Regenerate the test data file. |

Scenarios: BR13_TS3 (4), BR13_TS1 (3), BR13_TS4 (2)

**How to check by hand:** Open the field named in the finding and apply the ATL105 rule quoted with it.

**Fix:** Correct the value as stated in the finding.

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

- `X_NEG_PREMISE` (TC-016678) - ATL105 Section 10.1.2 lists Mail/Phone Reversal among the point-of-sale transactions supported for credit card processing.
- `X_NEG_PREMISE` (TC-016808) - PDF p.244 (printed 12-27) mentions the segment but does not make it required. The test case's own citation for p.244 (spec_basis, ATL105) reads "Required for Number manually keyed check data." - it says nothing about Check Data Segment. Section 11.1 lists Segment 110 as conditional (C): it is sent only when the transaction needs its data, and nothing in this MasterCard Credit test needs it - so leaving it out is correct and BUYPASS has no reason to decline.

| Test case | Step | Rule | Where (test data file / field) | Value | Expected / fix |
|---|---|---|---|---|---|
| [TC-016678](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L68) (BR13_TS3_TC24) | - | `X_NEG_PREMISE` | test case test_objective | `Single rule broken: Mail/Phone Reversal … -> declined` | Remove or rewrite the test around a rule ATL105 states. |
| [TC-016808](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L172) (BR13_TS5_TC1) | - | `X_NEG_PREMISE` | test case test_objective | `Check Data Segment (segment 110) omitted… requires it` | Remove the test or rewrite it around a rule ATL105 states. |

Scenarios: BR13_TS3 (1), BR13_TS5 (1)

**How to check by hand:** Read the test objective, then the cited ATL105 rule: the transaction/field is supported or required.

**Fix:** Remove the test or rewrite it around a rule ATL105 states.

### 4.2 C-04 - Expected Response Code not stated for a step, or several codes accepted

**1 test case, 1 finding** - kind: Test case issue to correct

Rules: `EXPECTED_RESPONSE_OPEN` (1).

ATL105:

- Element 83 Response Code (Chapter 13), PDF p.404 (printed 13-64): "0 Approved—Purchase/Capture"
- Element 83 Response Code (Chapter 13), PDF p.404 (printed 13-64): "2 Approved—Authorization only"

What is wrong (one example per kind of problem):

- `EXPECTED_RESPONSE_OPEN` (TC-016675) - The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the return step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns.

| Test case | Step | Rule | Where (test data file / field) | Value | Expected / fix |
|---|---|---|---|---|---|
| [TC-016675](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L65) (BR13_TS3_TC21) | - | `EXPECTED_RESPONSE_OPEN` | test case expected_response.response_code (step 1) | `any of 0, 2` | State the one expected Response Code for this transaction type (from BUYPASS or a reference run). |

Scenarios: BR13_TS3 (1)

**How to check by hand:** Open tx_legs[i].expect / steps[i].expected_response: no response_code value; or expected_response.response_code.acceptable_values lists several approval codes (e.g. 0 and 2) for a non-totals step. Approved-Totals codes 5/6/B/D/N/W for a Totals Request are accepted (Element 83, p.404-405).

**Fix:** State the expected Response Code (from BUYPASS or a reference run).

## 5. Citation issues (the ATL105 text quoted in the test cases)

### 5.1 Q-03 - Quote is not word-for-word

**3 test cases, 3 findings** - kind: Citation issue

Rules: `QUOTE_PARAPHRASED` (3).

ATL105:

- Element 189 EMV Chip Data Length (Chapter 13), PDF p.477 (printed 13-137): "Identifies the length of the following field, EMV Chip Data, in an EMV transaction request and response."

What is wrong (one example per kind of problem):

- `QUOTE_PARAPHRASED` (TC-016809) - The test case quotes "EMV Chip Data Length: N max 3" for p.477. Not word-for-word: all its words are on the cited page, but not in this form.
- `QUOTE_PARAPHRASED` (TC-016808) - The test case quotes "Required for Number manually keyed check data." for p.244. Not word-for-word: all its words are on the cited page, but not in this form.
- `QUOTE_PARAPHRASED` (TC-016651) - The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form.

| Test case | Step | Rule | Where (test data file / field) | Value | Expected / fix |
|---|---|---|---|---|---|
| [TC-016809](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L173) (BR13_TS1_TC1) | - | `QUOTE_PARAPHRASED` | test case spec_basis | `EMV Chip Data Length: N max 3` | Quote the text exactly as it appears: "Identifies the length of the following field, EMV Chip Data, in an EMV transaction request and response.". |
| [TC-016808](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L172) (BR13_TS5_TC1) | - | `QUOTE_PARAPHRASED` | test case spec_basis | `Required for Number manually keyed check data.` | Quote the text exactly as it appears on the page. |
| [TC-016651](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L46) (BR13_TS3_TC2) | - | `QUOTE_PARAPHRASED` | test case spec_basis | `stored credential POS Entry Mode value of '10'` | Quote the text exactly as it appears on the page. |

Scenarios: BR13_TS1 (1), BR13_TS5 (1), BR13_TS3 (1)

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

- `TERMINAL_PLACEHOLDER` (TC-016809) - The test case flags the merchant as a placeholder (MERCHANT_PLACEHOLDER), so 'JX41894821001' was generated, not assigned by BUYPASS. Its State Code (positions 3-4) '41' = Oregon (OR), United States.

| Test case | Step | Rule | Where (test data file / field) | Value | Expected / fix |
|---|---|---|---|---|---|
| [TC-016809](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L173) (BR13_TS1_TC1) | - | `TERMINAL_PLACEHOLDER` | Standard Message Data Segment -> TerminalIdentifier (every step) | `JX41894821001` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. |
| [TC-016665](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L57) (BR13_TS3_TC13) | - | `TERMINAL_PLACEHOLDER` | Standard Message Data Segment -> TerminalIdentifier (every step) | `JX41894821001` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. |
| [TC-016697](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L84) (BR13_TS4_TC12) | - | `TERMINAL_PLACEHOLDER` | Standard Message Data Segment -> TerminalIdentifier (every step) | `JX41894821001` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. |
| [TC-016604](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L1) (BR13_TS1_TC4) | - | `TERMINAL_PLACEHOLDER` | Standard Message Data Segment -> TerminalIdentifier (every step) | `JX41894821001` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. |
| [TC-016619](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L16) (BR13_TS1_TC19) | - | `TERMINAL_PLACEHOLDER` | Standard Message Data Segment -> TerminalIdentifier (every step) | `JX41894821001` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. |

Scenarios: BR13_TS1 (3), BR13_TS3 (1), BR13_TS4 (1)

**How to check by hand:** merchant_provenance = placeholder; flags MERCHANT_PLACEHOLDER.

**Fix:** Client / BUYPASS to supply the real Terminal Identifier.

### 6.2 I-04 - EMV chip data is generated, not from a card / simulator

**3 test cases, 6 findings** - kind: Awaiting client input / run-time value

Rules: `EMV_CA_CHECKSUM_SAMPLE` (3), `EMV_PLACEHOLDER_CRYPTO` (3).

ATL105:

- Element 190 EMV Chip Data (Chapter 13), PDF p.478 (printed 13-138): "All data elements must contain the exact values that were present on the card to terminal interface."
- Element 187 CA Public Key File Checksum (Chapter 13), PDF p.477 (printed 13-137): "Once received, the checksum must be used for all subsequent EMV transaction requests from this device."

What is wrong (one example per kind of problem):

- `EMV_CA_CHECKSUM_SAMPLE` (TC-016809) - The format is right (25 digits), but the value must be the checksum received in the device's last CA Public Key File Load; the test case marks it as a configured test-data value.
- `EMV_PLACEHOLDER_CRYPTO` (TC-016809) - ATL105 requires the exact values from the card-to-terminal interface; generated values cannot be authenticated by the issuer.

| Test case | Step | Rule | Where (test data file / field) | Value | Expected / fix |
|---|---|---|---|---|---|
| [TC-016809](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L173) (BR13_TS1_TC1) | - | `EMV_CA_CHECKSUM_SAMPLE` | EMV Request Data Segment -> CAPublicKeyFileChecksum (every EMV request) | `2012091700000100000102171` | Confirm the checksum of the host's current CA Public Key file before execution. |
| [TC-016809](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L173) (BR13_TS1_TC1) | - | `EMV_PLACEHOLDER_CRYPTO` | EMV Request Data Segment -> EMVChipData (every EMV request) | `9F26=39A6E97B059815FC, 9F36=06C8, 9F37=8…5=8000008000` | Produce the chip data with a card simulator / HSM before execution. |
| [TC-016604](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L1) (BR13_TS1_TC4) | - | `EMV_CA_CHECKSUM_SAMPLE` | EMV Request Data Segment -> CAPublicKeyFileChecksum (every EMV request) | `2012091700000100000102171` | Confirm the checksum of the host's current CA Public Key file before execution. |
| [TC-016604](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L1) (BR13_TS1_TC4) | - | `EMV_PLACEHOLDER_CRYPTO` | EMV Request Data Segment -> EMVChipData (every EMV request) | `9F26=C7574D8812AD6E06, 9F36=0A26, 9F37=B…5=8000008000` | Produce the chip data with a card simulator / HSM before execution. |
| [TC-016619](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L16) (BR13_TS1_TC19) | - | `EMV_CA_CHECKSUM_SAMPLE` | EMV Request Data Segment -> CAPublicKeyFileChecksum (every EMV request) | `2012091700000100000102171` | Confirm the checksum of the host's current CA Public Key file before execution. |
| [TC-016619](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L16) (BR13_TS1_TC19) | - | `EMV_PLACEHOLDER_CRYPTO` | EMV Request Data Segment -> EMVChipData (every EMV request) | `9F26=7EE28D4D5F97D0E3, 9F36=87DC, 9F37=B…5=8000008000` | Produce the chip data with a card simulator / HSM before execution. |

Scenarios: BR13_TS1 (6)

**How to check by hand:** See the EMV finding text in the guide / sheet.

**Fix:** Use chip data captured from the client's test card or card simulator.

### 6.3 I-05 - Totals Request device versions are generated placeholders

**3 test cases, 3 findings, 3 test data files** - kind: Awaiting client input / run-time value

Rules: `TOTALS_VERSION_PLACEHOLDER` (3).

ATL105:

- Element 43 Hardware Version (Chapter 13), PDF p.386 (printed 13-46): "Fixed length of four or eight alphanumeric characters"
- Element 96 Software Version (Chapter 13), PDF p.414 (printed 13-74): "Fixed length of eight alphanumeric characters"
- Element 39 Firmware Version (Chapter 13), PDF p.384 (printed 13-44): "Fixed length of eight alphanumeric characters"

What is wrong (one example per kind of problem):

- `TOTALS_VERSION_PLACEHOLDER` (TC-016665) - ATL105 requires the device's hardware, software and firmware versions on a Totals Request. The test case generated random values, so they do not identify a certified device.

| Test case | Step | Rule | Where (test data file / field) | Value | Expected / fix |
|---|---|---|---|---|---|
| [TC-016665](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L57) (BR13_TS3_TC13) | 2 | `TOTALS_VERSION_PLACEHOLDER` | [TD-TC-016665.step2.totals.json](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016665.step2.totals.json) | `9I3ASGCK, 1PH4P1IX, MI803LQF` | Use the versions of the certified device that runs the test. |
| [TC-016697](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L84) (BR13_TS4_TC12) | 2 | `TOTALS_VERSION_PLACEHOLDER` | [TD-TC-016697.step2.totals.json](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016697.step2.totals.json) | `OAIU8UAG, SMU1CVDG, 98G8ALBP` | Use the versions of the certified device that runs the test. |
| [TC-016619](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L16) (BR13_TS1_TC19) | 2 | `TOTALS_VERSION_PLACEHOLDER` | [TD-TC-016619.step2.totals.json](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016619.step2.totals.json) | `L692CVBG, J6EXQRGV, M3JMLVG0` | Use the versions of the certified device that runs the test. |

Scenarios: BR13_TS3 (1), BR13_TS4 (1), BR13_TS1 (1)

**How to check by hand:** Hardware/Software/Firmware Version hold random strings.

**Fix:** Client to supply the versions of the certified device.

### 6.4 I-12 - Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value)

**10 test cases, 20 findings, 10 test data files** - kind: Awaiting client input / run-time value

Rules: `KB_DECLARED_STAND_IN` (20).

What is wrong (one example per kind of problem):

- `KB_DECLARED_STAND_IN` (TC-016671) - Declared stand-in: test_data_meta/TD-TC-016671.meta.json lists AccountNumber = '5568780988382206' as awaiting_client_value. The validator reported D-09 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5568780988382206'.
- `KB_DECLARED_STAND_IN` (TC-016671) - Declared stand-in: test_data_meta/TD-TC-016671.meta.json lists CardDiscretionaryBlockData = '27031011607560218810' as awaiting_client_value (replaced by data read from the card (p.371) of the client's test card, together with its Account Number). The validator reported D-09 X_TD_DIFFERS_FROM_TC: Card Discretionary Block Data is sent although the test case omits it - The test case leaves Card Discretionary Block Data out (method awaiting_client_value), but the file sends '27031011607560218810'.
- `KB_DECLARED_STAND_IN` (TC-016665) - Declared stand-in: test_data_meta/TD-TC-016665.step1.purchase.meta.json lists AccountNumber = '5565098271394629' as awaiting_client_value. The validator reported D-06 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5565098271394629'.
- `KB_DECLARED_STAND_IN` (TC-016665) - Declared stand-in: test_data_meta/TD-TC-016665.step1.purchase.meta.json lists CardDiscretionaryBlockData = '27071015465203149010' as awaiting_client_value (replaced by data read from the card (p.371) of the client's test card, together with its Account Number). The validator reported D-06 X_TD_DIFFERS_FROM_TC: Card Discretionary Block Data is sent although the test case omits it - The test case leaves Card Discretionary Block Data out (method awaiting_client_value), but the file sends '27071015465203149010'.
- `KB_DECLARED_STAND_IN` (TC-016678) - Declared stand-in: test_data_meta/TD-TC-016678.meta.json lists CardDiscretionaryBlockData = '2902' as awaiting_client_value (replaced by expiration date YYMM (follow-on, p.105) of the client's test card, together with its Account Number). The validator reported D-09 X_TD_DIFFERS_FROM_TC: Card Discretionary Block Data is sent although the test case omits it - The test case leaves Card Discretionary Block Data out (method awaiting_client_value), but the file sends '2902'.

| Test case | Step | Rule | Where (test data file / field) | Value | Expected / fix |
|---|---|---|---|---|---|
| [TC-016671](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L61) (BR13_TS3_TC17) | 1 | `KB_DECLARED_STAND_IN` | [TD-TC-016671.json](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016671.json#L14) | `5568780988382206` | Client to supply the value; recalculate the segment length when it is filled in. |
| [TC-016671](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L61) (BR13_TS3_TC17) | 1 | `KB_DECLARED_STAND_IN` | [TD-TC-016671.json](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016671.json#L15) | `27031011607560218810` | Client to supply the value; recalculate the segment length when it is filled in. |
| [TC-016665](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L57) (BR13_TS3_TC13) | 1 | `KB_DECLARED_STAND_IN` | [TD-TC-016665.step1.purchase.json](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016665.step1.purchase.json#L14) | `5565098271394629` | Client to supply the value; recalculate the segment length when it is filled in. |
| [TC-016665](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L57) (BR13_TS3_TC13) | 1 | `KB_DECLARED_STAND_IN` | [TD-TC-016665.step1.purchase.json](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016665.step1.purchase.json#L15) | `27071015465203149010` | Client to supply the value; recalculate the segment length when it is filled in. |
| [TC-016678](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L68) (BR13_TS3_TC24) | 1 | `KB_DECLARED_STAND_IN` | [TD-TC-016678.json](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016678.json#L15) | `2902` | Client to supply the value; recalculate the segment length when it is filled in. |
| [TC-016809](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L173) (BR13_TS1_TC1) | 1 | `KB_DECLARED_STAND_IN` | [TD-TC-016809.json](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016809.json#L14) | `5533501130721345` | Client to supply the value; recalculate the segment length when it is filled in. |
| [TC-016809](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L173) (BR13_TS1_TC1) | 1 | `KB_DECLARED_STAND_IN` | [TD-TC-016809.json](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016809.json#L15) | `32122019066819964710` | Client to supply the value; recalculate the segment length when it is filled in. |
| [TC-016697](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L84) (BR13_TS4_TC12) | 1 | `KB_DECLARED_STAND_IN` | [TD-TC-016697.step1.purchase.json](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016697.step1.purchase.json#L14) | `5560931173060051` | Client to supply the value; recalculate the segment length when it is filled in. |
| [TC-016697](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L84) (BR13_TS4_TC12) | 1 | `KB_DECLARED_STAND_IN` | [TD-TC-016697.step1.purchase.json](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016697.step1.purchase.json#L15) | `27072017178246418310` | Client to supply the value; recalculate the segment length when it is filled in. |
| [TC-016678](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L68) (BR13_TS3_TC24) | 1 | `KB_DECLARED_STAND_IN` | [TD-TC-016678.json](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016678.json#L14) | `5560892788284504` | Client to supply the value; recalculate the segment length when it is filled in. |
| [TC-016808](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L172) (BR13_TS5_TC1) | 1 | `KB_DECLARED_STAND_IN` | [TD-TC-016808.json](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016808.json#L14) | `5569992530530906` | Client to supply the value; recalculate the segment length when it is filled in. |
| [TC-016808](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L172) (BR13_TS5_TC1) | 1 | `KB_DECLARED_STAND_IN` | [TD-TC-016808.json](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016808.json#L15) | `1032` | Client to supply the value; recalculate the segment length when it is filled in. |
| … | | 8 more in the sheet (Findings, filter on I-12) | | | |

Scenarios: BR13_TS3 (10), BR13_TS1 (6), BR13_TS4 (2), BR13_TS5 (2)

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

- `X_NEG_RANDOM_TERMINAL` (TC-016815) - Step 1 uses the generated Terminal Identifier 'None' (method deliberate_violation_missing_segment). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule.

| Test case | Step | Rule | Where (test data file / field) | Value | Expected / fix |
|---|---|---|---|---|---|
| [TC-016815](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_cases/test_cases.jsonl#L177) (BR13_TS2_TC2) | 1 | `X_NEG_RANDOM_TERMINAL` | [TD-TC-016815.json](../../../../../../../../Downloads/65_BR_dump_27_11/eca_telecheck_service_check/test_data/TD-TC-016815.json) | `None` | Use a second real terminal of the same merchant. |

Scenarios: BR13_TS2 (1)

**How to check by hand:** Read the follow-on step's Terminal Identifier: method deliberate_violation_missing_carry, a generated value.

**Fix:** Use a second real terminal of the same merchant so the decline proves the same-device rule.

## 8. Negative tests - intended violations (correct)

2 negative test cases break their rule as designed (2 findings). They are not defects; check that each test breaks only that rule.

| Rule | Findings | Example |
|---|---:|---|
| `FIELD_189` | 1 | TC-016809 step 1: EMV Chip Data Length (Element 189) does not match the chip data - Required field EMV Chip Data Length omitted |
| `SEG100_MISSING` | 1 | TC-016815 step 1: Segment 100 is missing - required segment 100 Standard Message Data Segment omitted |

## 9. AI validator rules that did not apply to this run (value checked - correct)

| Rule | Findings | Test cases | Why the value is correct |
|---|---:|---:|---|

Replaced by the extended checks for this run: `SAME_REQUEST_AS_OTHER_TC` (compared only Segment 100 and Tables 005/031, so test cases with extra segments looked identical) and `EXTRA_SEGMENTS` (the trained validator did not read segments 101-153; section 2 point 2 now checks them).

Run-wide checks (all 178 test cases of the run were validated so that these checks see every test case): 13 single-step test cases send the same request as an earlier test case (all segments compared); 172 new transactions checked for a unique Sequence Number per terminal, 0 duplicate(s).

## 10. Result per scenario

| Scenario | Name | Context | Test cases | FAIL | BLOCKED | REVIEW | PASS | DEVICE | Main defects |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| BR13_TS1 | Purchase/Capture – EMV Contact Chip | GENERAL | 3 | 3 | 0 | 0 | 0 | 0 | D-11 (3), D-09 (1) |
| BR13_TS2 | Purchase/Capture – EMV Contactless Chip | GENERAL | 1 | 0 | 0 | 1 | 0 | 0 | - |
| BR13_TS3 | Purchase/Capture – Magnetic Stripe | GENERAL | 5 | 5 | 0 | 0 | 0 | 0 | D-11 (4), D-09 (2), D-01 (1) |
| BR13_TS4 | Purchase/Capture – Contactless Magnetic Stripe | GENERAL | 1 | 1 | 0 | 0 | 0 | 0 | D-11 (2), D-01 (1) |
| BR13_TS5 | Purchase/Capture – Manual / Keyed | GENERAL | 1 | 1 | 0 | 0 | 0 | 0 | D-09 (1), C-02 (1) |

## 11. ATL105 references used

| Reference | Section | PDF p. | Printed | Text (verified on the page) |
|---|---|---:|---|---|
| APPD-41 | Appendix D. Valid State Codes | 515 | Appendix D-2 | Oregon OR 41 |
| APPE-020 | Appendix E. Valid Card Type Codes | 521 | Appendix E-4 | 020 Credit Credit |
| APPG-0 | Appendix G. Valid Transaction Type Codes | 545 | Appendix G-1 | 0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion |
| APPI-005 | Appendix I. Variable Information Data Layouts - Point-of-Service Entry Mode Information (Table 005) | 555 | Appendix I-6 | Point-of-Service Entry Mode Information |
| APPI-006 | Appendix I. Variable Information Data Layouts - Currency Code Information (Table 006) | 555 | Appendix I-6 | Identifies the currency of the country in which the transaction originated. [Default value: 840 (United States)] |
| APPI-030 | Appendix I. Variable Information Data Layouts - POS Condition Code (Table 030) | 568 | Appendix I-19 | Required for all EMV transactions, all internet based transactions (Ex: Mobile Commerce, ecommerce and In App), and all Credential on File transactions. |
| APPI-031 | Appendix I. Variable Information Data Layouts - Point-of-Service Terminal Capability Codes (Table 031) | 569 | Appendix I-20 | Terminal Capability values must be populated for all transactions |
| APPI-031-12 | Appendix I. Variable Information Data Layouts - Point-of-Service Terminal Capability Codes (Table 031) | 569 | Appendix I-20 | 12 = Hybrid Integrated Circuit Card Reader (Contact Chip & Contactless Chip) Capabilities |
| APPJ-05 | Appendix J. Valid Point-of-Service Entry Mode Codes | 638 | Appendix J-1 | 05 Integrated circuit card (ICC) read – CVV data reliable (used for EMV chip read) |
| APPJ-PIN1 | Appendix J. Valid Point-of-Service Entry Mode Codes | 639 | Appendix J-2 | 1 PIN entry capability (including both EMV Contact and Contactless) |
| APPQ | Appendix Q. Valid National Point-of-Service Condition Codes | 690 | Appendix Q-1 | This appendix lists valid entries for Variable Information (Element No. 113), Table ID 030 The National Point-of-Service Condition Codes data element contains the following elements: • Terminal Class (Position Nos. 1–3) • Presentation Type (Position Nos. 4–7) • Security Condition (Position No. 8) • Terminal Type (Position Nos. 9–10) |
| APPQ-010-04 | Appendix Q. Valid National Point-of-Service Condition Codes | 693 | Appendix Q-4 | 010 04 Attended on premise Card acceptor-operated ECR |
| APPQ-CLASS | Appendix Q. Valid National Point-of-Service Condition Codes | 691 | Appendix Q-2 | Position No. 1 Value Description 0 Attended 1 Unattended 2–7 Reserved for national use 8–9 Reserved for private use Position No. 2 Value Description 0 Customer-operated 1 Card acceptor-operated 2 Administrative 3–7 Reserved for national use 8–9 Reserved for private use Position No. 3 Value Description 0 On premise 1 Off premise |
| APPQ-PRES | Appendix Q. Valid National Point-of-Service Condition Codes | 696 | Appendix Q-7 | Position Nos. 4–7 Presentation Type Description 0000 Customer and card present 0100 Customer present; card not present 1000 Customer not present; card present 1100 Customer not present; card not present 2100 Mail and/or telephone order 8800 Preauthorized purchase |
| APPQ-SEC | Appendix Q. Valid National Point-of-Service Condition Codes | 696 | Appendix Q-7 | Security Condition Value Description 0 No security concern 1 Suspected fraud 2 Identification verified 3 Electronic commerce transaction with digital signature |
| APPQ-TYPE | Appendix Q. Valid National Point-of-Service Condition Codes | 692 | Appendix Q-3 | Value Description 00 Administrative terminal 01 Point-of-service terminal 02 ATM 03 Home terminal 04 ECR 05 Dial terminal 06 Traveler's check machine 07 Fuel machine |
| APPR-9C | Appendix R. EMV Chip Data Example | 697 | Appendix R-1 | 9C\01\00\ Transaction type |
| APPR-9F02 | Appendix R. EMV Chip Data Example | 697 | Appendix R-1 | 9F\02\06\00\00\00\00\09\00\ Amount, authorized (numeric) |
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
| EL5-PRE | Element 5 Approval Number (Chapter 13) | 368 | 13-28 | If it is included in a Purchase Request, then the Purchase Request is considered preauthorized, and BUYPASS does not go out for authorization. |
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
| EL96 | Element 96 Software Version (Chapter 13) | 414 | 13-74 | Fixed length of eight alphanumeric characters |
| S10.1.2-LIST | Section 10.1.2 Supported Transaction Types | 83 | 10-4 | The following point-of-sale transactions are supported for credit card processing: Purchase/Capture Purchase Reversal Authorization Only Merchandise Return Time-out Reversal Mail/Phone Purchase Mail/Phone Authorization Only Mail/Phone Reversal |
| S10.14.3-ONLINE | Section 10.14.3 EMV PIN (Personal Identification Number) Processing | 162 | 10-83 | Online PIN: This is applicable for credit or debit transactions, in which the PIN is electronically sent to and validated by the card issuer. |
| S11.1-DS1 | Section 11.1 Financial Transactions (Data Section No. 1) | 167 | 11-4 | All Financial Transaction Requests contain Element Nos. 55 and 63. |
| S11.1-DS3 | Section 11.1 Financial Transactions (Data Section No. 3) | 168 | 11-5 | All Financial Transaction Requests contain none, one, or more of the following data segments in Field Nos. 4–9. |
| S11.4-TOTALS | Section 11.4.1.1 Totals Request | 178 | 11-15 | Note: Totals Request messages do not contain Data Section No. 2 [Standard Message Data Segment (Data Segment No. 100)]. |
| S11.8-EMV | Section 11.8.1 EMV Financial Transaction Request | 205 | 11-42 | The following table illustrates the layout of an EMV Financial Transaction Request: |
| S12.1-FS | Section 12.1 Standard Message Data Segment | 223 | 12-6 | When a field is not populated, still send the Field Separator. |
| S12.1-LEN | Section 12.1 Standard Message Data Segment | 223 | 12-6 | Identifies the data segment's length, including Segment Type's length and Field Separators. |
| S12.1-REQ | Section 12.1 Standard Message Data Segment | 223 | 12-6 | It is the only required data segment on all Financial Transaction Request messages. |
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
| S9.2-GT | Section 9.2 Local Totals | 72 | 9-8 | The grand total includes all transactions except the non-financial transactions grouped in the following categories: • AO—Authorization only |
| S9.2-PUR | Section 9.2 Local Totals | 72 | 9-8 | A Purchase/Capture increases the count and dollar amount of the corresponding category as well as the grand total. |
| S9.2-RET | Section 9.2 Local Totals | 72 | 9-8 | A Merchandise Return increases the count and decreases the dollar amount for the corresponding category as well as the grand total. |
| S9.2-REV | Section 9.2 Local Totals | 72 | 9-8 | A Reversal decreases the count and dollar amount of the corresponding category as well as the grand total. |

Regenerate: `python knowledge_base/atl105_kb.py validate-run --run C:\Users\F5QGZOJ\Downloads\65_BR_dump_27_11\eca_telecheck_service_check --out "C:\Users\F5QGZOJ\OneDrive - Fiserv Corp\Desktop\TestAISol\core-auth-ai-validation-framework\regression-artifact-validator\65_BR_dump_27_11_output\eca_telecheck_service_check" --label 65BR-27-11 --compare-to mastercard_Credit_27_11_24:main:20261127-171107-62a3bc --sheet ECA_TeleCheck_Service_Check_Defect_Demo_Sheet.md`.

