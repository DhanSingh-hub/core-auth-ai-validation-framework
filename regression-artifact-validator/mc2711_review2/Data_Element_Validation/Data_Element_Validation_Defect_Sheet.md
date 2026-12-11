# Run 27-11, data element validation part: defect sheet for the BA review

> <!-- ATL105-KB:EASY-READ --> **Easier to read:** [Data_Element_Validation_Defect_Sheet_Easy_Read.md](Data_Element_Validation_Defect_Sheet_Easy_Read.md) lists only the defects, each with one example test case - test data, where the issue is, actual and expected value, what is wrong, and the ATL105 2026-3 PDF page to check it by hand. This sheet keeps the full technical detail.

## Purpose and scope

Data element validation part of the run set `mastercard_Credit_27_11_24`. The sheet shows every defect the validator finds in this part, with all affected test cases, and the actual and expected test data of representative test cases.

| Item | Value |
|---|---|
| Run | [data_element_validation](../../mastercard_Credit_27_11_24/data_element_validation/) - MasterCard Credit run of 27 Nov 2026, build `mastercard-credit-generated-5040fa4fe6` (only this run was used; its files were checked against the run's own MANIFEST.json - see the appendix) |
| Specification | BUYPASS Platform ATL105 Message Format Specifications, release 2026-5 (November 06, 2026) - the attached `BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 (1).pdf` |
| Test cases | [TC-009749](#tc-009749), [TC-009805](#tc-009805), [TC-009884](#tc-009884), [TC-009890](#tc-009890), [TC-009743](#tc-009743), [TC-009969](#tc-009969), [TC-009735](#tc-009735), [TC-009740](#tc-009740), [TC-009765](#tc-009765), [TC-009771](#tc-009771), [TC-010361](#tc-010361), [TC-009739](#tc-009739), [TC-009828](#tc-009828), [TC-009895](#tc-009895), [TC-010462](#tc-010462), [TC-009986](#tc-009986), [TC-009987](#tc-009987) |
| AI result | FAIL 14 · BLOCKED 2 · REVIEW 1 |
| Readiness | 12 `needs_client_input`, 2 `ready`, 1 `blocked_verification`, 1 `blocked_no_test_data`, 1 `requires_review` |

- **TC** = test case: what the test says it will exercise (`test_cases.jsonl`, one test case per line).
- **TD** = test data: the request prepared for transmission to the host (`test_data/TD-TC-....json`).
- **DS** = data segment (Segment 100, 111, ...); **on the wire** = actually included in the transmitted request.
- **Element** = ATL105 data element (Chapter 13); **Table** = Variable Information table in Segment 111 (Appendix I).
- **FAIL** = must be fixed; **BLOCKED** = cannot run until a client or run-time value is supplied; **REVIEW** = to correct or to confirm with BUYPASS.

These are composition defects in the delivered test cases and test data, found by reading them against ATL105 - not observed production failures. No host transactions were executed for this review.

## What changed since the 24-11 run

The same validator (same ATL105 rules) was run on the 24-11 run (`run_set_24_11_mastercard`, 813 test cases, 812 test data files: FAIL 111 · BLOCKED 256 · REVIEW 442 · NOT CHECKED 4) and on this run (805 test cases, 804 test data files: FAIL 96 · BLOCKED 269 · REVIEW 381 · NOT CHECKED 59), so the counts below can be compared. Both runs are recorded in the ATL105 knowledge base (run keys `run_set_24_11_mastercard:data_element_validation:20261125-183353-e77f1d` and `mastercard_Credit_27_11_24:data_element_validation:20261127-171107-62a3bc`). A regenerated run changes test case ids, names and scenario numbers, so the defects are compared by kind.

### Every defect kind - 24-11 run against this run (test cases with the finding)

| Id | Defect | Kind | 24-11 (813 TCs) | this run (805 TCs) | Change |
|---|---|---|---:|---:|---|
| D-02 | Optional Segment 100 fields filled with invalid values or with values whose conditions do not apply | Test data defect | 9 | 8 | fewer |
| D-09 | A negative test breaks more than the one rule it is meant to break | Test data defect | 42 | 29 | fewer |
| D-13 | Card read from the chip / stripe, but Card Discretionary Block Data holds only an MMYY expiry instead of the Track 2 data after the '=' | Test data defect | 33 | 32 | fewer |
| D-15 | Positive boundary test: the value is not at the documented limit or is not a valid value | Test data defect | 32 | 32 | same |
| C-03 | Test case marked 'ready' although its Terminal Identifier is a placeholder | Test case issue to correct | 4 | 4 | same |
| C-04 | Expected Response Code not stated for a step, or several codes accepted | Test case issue to correct | 128 | 121 | fewer |
| Q-01 | Quote not found in ATL105 or missing (generator note or other text cited as ATL105) | Citation issue | 805 | 89 | fewer |
| Q-02 | Quote is on a different page than cited | Citation issue | 10 | 18 | more |
| Q-03 | Quote is not word-for-word | Citation issue | 0 | 559 | **new** |
| I-01 | Terminal Identifier is a generated placeholder | Awaiting client input / run-time value | 341 | 341 | same |
| I-04 | EMV chip data is generated, not from a card / simulator | Awaiting client input / run-time value | 225 | 225 | same |
| I-05 | Totals Request device versions are generated placeholders | Awaiting client input / run-time value | 86 | 86 | same |
| I-08 | No test data generated for a host test case | Awaiting client input / run-time value | 1 | 1 | same |
| I-12 | Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value) | Awaiting client input / run-time value | 21 | 21 | same |
| C-07 | 'Different terminal' negative uses a generated terminal that is not set up at BUYPASS | To confirm with BUYPASS / SME | 18 | 18 | same |
| C-08 | Same request as another test case (difference only on the device / response side) | To confirm with BUYPASS / SME | 94 | 87 | fewer |
| S-01 | Expiry format for stored credentials (entry mode 10) not stated | To confirm with BUYPASS / SME | 2 | 2 | same |
| S-05 | Other points to confirm | To confirm with BUYPASS / SME | 1 | 1 | same |

New in this run: **Q-03**. Gone: none.

### Declared stand-in values

This run declares its run-time links and client values in `test_data_meta/<file>.meta.json` (`valueSubstitutions`), as its DELIVERY_CONTRACT.md describes: the test data carries a format-valid stand-in and the sidecar names what replaces it. 21 findings of checks that only compare the declared stand-in with the test case's placeholder (or with the original step) are reported as I-11 (run-time link) or I-12 (client value) - awaiting values, not defects (decision recorded in the knowledge base); each keeps the validator's own text. The AI review checks one example of each kind ([ATL105_AI_Review_Worklist.md](ATL105_AI_Review_Worklist.md), part E).

| Validator finding | Rule | Declared as | Reported as | Findings |
|---|---|---|---|---:|
| D-09 | `X_TD_DIFFERS_FROM_TC` | awaiting_client_value | I-12 | 18 |
| D-06 | `X_TD_DIFFERS_FROM_TC` | awaiting_client_value | I-12 | 3 |

### Not checked field by field

445 of the 805 test cases of this part send request types the validator has no trained ATL105 rules for: Totals with Proprietary Data Load Request (110), Proprietary Data Load Request (76), Electronic Mail Request (67), CA Public Key File Load Request (53), TransArmor Key Load Request (45), Moneris Key Load Request (27), Software Load Request (25), Table Load Request (25), Date and Time Load Request (8), Phone Load Request (8), Communications Test Request (1). For these only the test case level was checked (status, expected response, citations, identical requests); their test data must be reviewed against their Chapter 11 / 12 layouts by hand.

## Defects in this sheet

**In the run** = test cases of the whole run (805) with the defect; **shown** = test cases of this sheet. Each defect section lists every affected test case of the run.

| Defect | In the run | Shown | Kind | Defect id | Priority |
|---|---:|---:|---|---|---|
| [1. Negative tests that break a second rule besides the one under test](#d1) | 29 | 6 | Test data defect | D-09 (also in 24-11 (42 test cases)) | High |
| [2. Card read from the chip or stripe, but the card data is only an MMYY expiry](#d2) | 32 | 2 | Test data defect | D-13 (also in 24-11 (33 test cases)) | High |
| [3. The Terminal Identifier is a generated placeholder, yet the test cases are marked ready](#d3) | 341 | 15 | Awaiting client input / run-time value, Test case issue to correct | I-01, C-03 (also in 24-11 (341 test cases)) | High |
| [4. Positive boundary test: the value is not at the documented limit or is not a valid value](#d4) | 32 | 5 | Test data defect | D-15 (also in 24-11 (32 test cases)) | High |
| [5. Optional Segment 100 fields filled with invalid values or with values whose conditions do not apply](#d5) | 8 | 2 | Test data defect | D-02 (also in 24-11 (9 test cases)) | High |
| [6. 'Different terminal' negative tests use a terminal BUYPASS does not know](#d6) | 18 | 1 | To confirm with BUYPASS / SME | C-07 (also in 24-11 (18 test cases)) | Medium |
| [7. EMV chip data is generated, not captured from a card or simulator](#d7) | 225 | 9 | Awaiting client input / run-time value | I-04 (also in 24-11 (225 test cases)) | Medium |
| [8. Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value)](#d8) | 21 | 3 | Awaiting client input / run-time value | I-12 (also in 24-11 (21 test cases)) | Medium |
| [9. Totals Request device versions are generated placeholders](#d9) | 86 | 4 | Awaiting client input / run-time value | I-05 (also in 24-11 (86 test cases)) | Medium |
| [10. Expected Response Code not stated for a step, or several codes accepted](#d10) | 121 | 1 | Test case issue to correct | C-04 (also in 24-11 (128 test cases)) | Medium |
| [11. Other points to confirm](#d11) | 1 | 1 | To confirm with BUYPASS / SME | S-05 (also in 24-11 (1 test cases)) | Medium |
| [12. Same request as another test case (difference only on the device / response side)](#d12) | 87 | 1 | To confirm with BUYPASS / SME | C-08 (also in 24-11 (94 test cases)) | Medium |
| [13. No test data generated for a host test case](#d13) | 1 | 1 | Awaiting client input / run-time value | I-08 (also in 24-11 (1 test cases)) | Medium |
| [14. Expiry format for stored credentials (entry mode 10) not stated](#d14) | 2 | 1 | To confirm with BUYPASS / SME | S-01 (also in 24-11 (2 test cases)) | Medium |
| [15. ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context](#d15) | 660 | 11 | Citation issue | Q-03, Q-01 (also in 24-11 (805 test cases)) | Low |

<a id="d1"></a>

## Defect 1: Negative tests that break a second rule besides the one under test

**Priority:** High · **Kind:** Test data defect · **Test cases:** 6 shown (29 in the run) · **Defect id:** D-09 (also in 24-11 (42 test cases))

<details><summary>All 29 test cases of the run with this defect (click to expand)</summary>

[TC-009749](#tc-009749), [TC-009751](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L19), [TC-009805](#tc-009805), [TC-009806](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L74), [TC-009807](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L75), [TC-009884](#tc-009884), [TC-009886](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L154), [TC-009888](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L156), [TC-009889](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L157), [TC-009890](#tc-009890), [TC-009892](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L160), [TC-009894](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L162), [TC-009895](#tc-009895), [TC-009898](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L166), [TC-009900](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L168), [TC-009902](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L170), [TC-009981](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L249), [TC-009982](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L250), [TC-009983](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L251), [TC-009987](#tc-009987), [TC-009988](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L256), [TC-010364](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L631), [TC-010368](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L635), [TC-010373](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L640), [TC-010378](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L645), [TC-010383](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L650), [TC-010388](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L655), [TC-010393](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L660), [TC-010451](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L718)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-009749](#tc-009749) ([definition](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L17)) | `needs_client_input` | Standard Message Data Segment: Card Discretionary Block Data one byte over its documented maximum length (51) | Card Discretionary Block Data one byte over its documented maximum length (51) | [TD-TC-009749.json](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009749.json) |
| [TC-009805](#tc-009805) ([definition](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L73)) | `needs_client_input` | Standard Message Data Segment: Segment Length one more than its rendered bytes | Segment 100 Segment Length one more than its rendered bytes | [TD-TC-009805.json](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009805.json) |
| [TC-009884](#tc-009884) ([definition](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L152)) | `needs_client_input` | Totals Data Segment: Card Label one byte over its documented maximum length (4) | Card Label one byte over its documented maximum length (4) | [TD-TC-009884.json](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009884.json) |
| [TC-009890](#tc-009890) ([definition](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L158)) | `needs_client_input` | Totals Data Segment: Card Type Total Count one byte over its documented maximum length (5) | Card Type Total Count one byte over its documented maximum length (5) | [TD-TC-009890.json](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009890.json) |
| [TC-009895](#tc-009895) ([definition](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L163)) | `needs_client_input` | Totals Data Segment: Card Type Total Count one below its documented range (00001-99999) | Card Type Total Count one below its documented range (00001-99999) | [TD-TC-009895.json](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009895.json) |
| [TC-009987](#tc-009987) ([definition](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L255)) | `requires_review` | Variable Information Data Segment: POS Additional Information Indicator - Initial/Credential on File Indicator (Sub Table 08): code 'X' outside its documented valid codes I/C | Table 032 POS Additional Information Indicator - Initial/Credential on File Indicator (Sub Table 08): code 'X' outside its documented valid codes I/C | [TD-TC-009987.json](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009987.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-009749 | 1 | [TD-TC-009749.json line 14](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009749.json#L14) → `Standard Message Data Segment → AccountNumber` | `TOTALS REQUEST` | Account Number is not valid |
| TC-009805 | 1 | [TD-TC-009805.json line 23](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009805.json#L23) → `Standard Message Data Segment → ApprovalNumber` | `0CI2N6` | Approval Number is not valid |
| TC-009884 | 1 | [TD-TC-009884.json line 5](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009884.json#L5) → `Totals Data Segment → CardTypeTotalCount` | `` | Card Type Total Count (Totals) is not valid |
| TC-009884 | 1 | [TD-TC-009884.json line 5](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009884.json#L5) → `Totals Data Segment → CardTypeTotalAmount` | `` | Card Type Total Amount (Totals) is not valid |
| TC-009890 | 1 | [TD-TC-009890.json line 5](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009890.json#L5) → `Totals Data Segment → CardLabel` | `` | Card Label (Totals) is not valid |
| TC-009890 | 1 | [TD-TC-009890.json line 5](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009890.json#L5) → `Totals Data Segment → CardTypeTotalAmount` | `` | Card Type Total Amount (Totals) is not valid |
| TC-009895 | 1 | [TD-TC-009895.json line 5](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009895.json#L5) → `Totals Data Segment → CardLabel` | `` | Card Label (Totals) is not valid |
| TC-009895 | 1 | [TD-TC-009895.json line 5](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009895.json#L5) → `Totals Data Segment → CardTypeTotalAmount` | `` | Card Type Total Amount (Totals) is not valid |
| TC-009987 | 1 | [TD-TC-009987.json line 27](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009987.json#L27) → `Variable Information Data Segment` | `tables sent: 005, 032, 031` | Table 030 (POS Condition Code) is missing |
| TC-009987 | 1 | [TD-TC-009987.json line 27](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009987.json#L27) → `Variable Information Data Segment` | `tables sent: 005, 032, 031` | The Credential on File indicators are missing |

### Expected behavior

- A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule).
- A value that meets: Not sent on a purchase.
- A value that meets: Required.
- Add Table 030 (10 digits, values from Appendix Q) for the certified terminal.
- Add Table 032 sub-table 08 = 'C' (Credential on File); Table 049 sub-table 02 (Transaction Initiation Indicator 'C' or 'M'); Table 056 sub-table 09 (MasterCard MIT/CIT category).

### Why this is a defect

- 'TOTALS REQUEST' fails the card-number check digit (Luhn).
- '0CI2N6' is sent on a purchase, which makes it preauthorized, so BUYPASS does not go out for authorization.
- '' Card Type Total Count is required.
- '' Card Type Total Amount is required.
- '' Card Label is required.
- This step is a Credential on File transaction. Table 030 identifies the device class, presentation data, security condition and terminal type, and ATL105 requires it for all EMV and all Credential on File transactions.
- Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 032 sub-table 08 = 'C' (Credential on File); Table 049 sub-table 02 (Transaction Initiation Indicator 'C' or 'M'); Table 056 sub-table 09 (MasterCard MIT/CIT category).

**BA explanation:** "A negative test must break exactly one rule, so that the decline can only come from that rule. These requests also break another ATL105 rule (missing Table 030 / Credential on File indicators, wrong segment length, entry mode that does not fit the scenario), so the cause of a decline cannot be told."

### Acceptance criteria

- Every field except the one under test is valid for the scenario; the other rule named in each finding is fixed.
- A regression check validates the whole request of each negative test except its deliberate field.

**Specification reference (ATL105, word for word):**

- Element 2 Account Number (Chapter 13), PDF p.364 (printed 13-24): "a variable length (up to 24 alphanumeric bytes) Account Number" ([ATL105 text line 21375](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L21375))
- Element 5 Approval Number (Chapter 13), PDF p.368 (printed 13-28): "If it is included in a Purchase Request, then the Purchase Request is considered preauthorized, and BUYPASS does not go out for authorization." ([ATL105 text line 21570](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L21570))
- Element 16 Card Type Total Count (Chapter 13), PDF p.375 (printed 13-35): "Fixed length of five digits" ([ATL105 text line 21890](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L21890))
- Element 16 Card Type Total Count (Chapter 13), PDF p.375 (printed 13-35): "Valid Codes/Values: 00001–99999" ([ATL105 text line 21894](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L21894))
- Element 15 Card Type Total Amount (Chapter 13), PDF p.374 (printed 13-34): "Fixed length of eight digits with two assumed decimal places" ([ATL105 text line 21868](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L21868))
- Element 13 Card Label (Chapter 13), PDF p.372 (printed 13-32): "Fixed length of four alphanumeric characters; left-aligned and space-filled" ([ATL105 text line 21792](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L21792))
- Section 12.6 Totals Data Segment, PDF p.237 (printed 12-20): "Field Nos. 15–17 are sent up to a maximum of 18 times—once for each of the following card types—in the order shown and only when data occurs for a card type." ([ATL105 text line 13692](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L13692))
- Appendix I. Variable Information Data Layouts - POS Condition Code (Table 030), PDF p.568 (printed Appendix I-19): "Required for all EMV transactions, all internet based transactions (Ex: Mobile Commerce, ecommerce and In App), and all Credential on File transactions." ([ATL105 text line 30379](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L30379))
- Appendix I. Variable Information Data Layouts - POS Additional Information (Table 032), Sub Table 08, PDF p.575 (printed Appendix I-26): "It is merchant’s responsibility to send the indicator as Initial (“I”) or Subsequent Credential on File (“C”) from the terminal for all COF transactions (Authorization, Completion, Cancellation, Reversal etc.)." ([ATL105 text line 30662](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L30662))
- Appendix I. Variable Information Data Layouts - Merchant Supplementary Data (Table 049), Sub Table 02, PDF p.589 (printed Appendix I-40): "This field is required for all subsequent Credential on File transactions." ([ATL105 text line 31460](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L31460))
- Section 10.13.2.4.2 Stored Credential Use Cases, PDF p.144 (printed 10-65): "Table ID 56 (Stored Credentials Transaction Additional Data), Sub Table ID 09 (MIT/CIT category and subcategory data) used to indicate category and subcategory data for Cardholder initiated transaction (CIT) and Merchant initiated transactions (MIT) for MasterCard card type." ([ATL105 text line 6708](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L6708))
- Appendix J. Valid Point-of-Service Entry Mode Codes, PDF p.638 (printed Appendix J-1): "10 Credential on file" ([ATL105 text line 34760](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L34760))

**Test data excerpt - [TC-009749](#tc-009749), step 1, `TD-TC-009749.json` (selected fields, actual then expected):**

```jsonc
// actual - line 14
"AccountNumber": "TOTALS REQUEST",
// expected
"AccountNumber": "TOTALS REQUEST",  // D-09: A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule).
```

<a id="d2"></a>

## Defect 2: Card read from the chip or stripe, but the card data is only an MMYY expiry

**Priority:** High · **Kind:** Test data defect · **Test cases:** 2 shown (32 in the run) · **Defect id:** D-13 (also in 24-11 (33 test cases))

<details><summary>All 32 test cases of the run with this defect (click to expand)</summary>

[TC-009743](#tc-009743), [TC-009744](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L12), [TC-009745](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L13), [TC-009746](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L14), [TC-009748](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L16), [TC-009814](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L82), [TC-009815](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L83), [TC-009816](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L84), [TC-009817](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L85), [TC-009818](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L86), [TC-009819](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L87), [TC-009969](#tc-009969), [TC-009970](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L238), [TC-009971](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L239), [TC-009972](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L240), [TC-009983](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L251), [TC-010356](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L623), [TC-010357](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L624), [TC-010378](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L645), [TC-010379](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L646), [TC-010380](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L647), [TC-010383](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L650), [TC-010384](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L651), [TC-010385](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L652), [TC-010400](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L667), [TC-010401](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L668), [TC-010422](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L689), [TC-010423](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L690), [TC-010424](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L691), [TC-010425](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L692), [TC-010426](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L693), [TC-010427](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L694)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-009743](#tc-009743) ([definition](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L11)) | `needs_client_input` | Standard Message Data Segment: Prompt Code one byte over its documented maximum length (4) | Prompt Code one byte over its documented maximum length (4) | [TD-TC-009743.json](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009743.json) |
| [TC-009969](#tc-009969) ([definition](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L237)) | `needs_client_input` | Variable Information Data Segment: Variable Information Indicator one byte over its documented maximum length (3) | Variable Information Indicator one byte over its documented maximum length (3) | [TD-TC-009969.json](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009969.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-009743 | 1 | [TD-TC-009743.json line 12](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009743.json#L12) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `1029` | Card Discretionary Block Data is not valid |
| TC-009969 | 1 | [TD-TC-009969.json line 15](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009969.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `0331` | Card Discretionary Block Data is not valid |

### Expected behavior

- `CardDiscretionaryBlockData` = the card's Track 2 data after the '=' (expiry YYMM + 3-digit service code + discretionary data) from the client's test card - or a keyed entry mode if only the expiry is known.

### Why this is a defect

- '1029' does not start with an expiry (YYMM) and a 3-digit service code, as Track 2 data does.

**BA explanation:** "Table 005 says the card was read (chip or magnetic stripe), so ATL105 expects the track data after the '=' (expiry YYMM, service code, discretionary data). The request sends only a 4-digit MMYY expiry, as for a keyed card - the message contradicts itself."

### Acceptance criteria

- A read card sends its Track 2 (equivalent) data after the '=' in Card Discretionary Block Data, or the test uses a keyed entry mode when only the expiry is known.

**Specification reference (ATL105, word for word):**

- Element 12 Card Discretionary Block Data (Chapter 13), PDF p.371 (printed 13-31): "Account Number is considered the data before the = character, and Card Discretionary Block Data is considered the data after the = character." ([ATL105 text line 21712](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L21712))
- Element 12 Card Discretionary Block Data (Chapter 13), PDF p.371 (printed 13-31): "Account Number and Card Discretionary Block Data combined do not exceed 76 characters for Track 1 or 37 characters for Track 2." ([ATL105 text line 21710](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L21710))

**Test data excerpt - [TC-009743](#tc-009743), step 1, `TD-TC-009743.json` (selected fields, actual then expected):**

```jsonc
// actual - line 7
"SegmentLength": "073",
// expected
"SegmentLength": "073",  // D-13/I-01: recalculate: 056 + length of the track data + length of the real Terminal Identifier
// actual - line 12
"CardDiscretionaryBlockData": "1029",
// expected
"CardDiscretionaryBlockData": "<Track 2 data after '=': 2910 + service code + discretionary data>",  // D-13: the card was read (Table 005) - send the track data after the '=': expiry 2910 (YYMM), service code, discretionary data - from the client's test card
```

<a id="d3"></a>

## Defect 3: The Terminal Identifier is a generated placeholder, yet the test cases are marked ready

**Priority:** High · **Kind:** Awaiting client input / run-time value, Test case issue to correct · **Test cases:** 15 shown (341 in the run) · **Defect id:** C-03, I-01 (also in 24-11 (341 test cases))

<details><summary>All 341 test cases of the run with this defect (click to expand)</summary>

[TC-009733](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L1), [TC-009734](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L2), [TC-009735](#tc-009735), [TC-009736](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L4), [TC-009737](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L5), [TC-009738](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L6), [TC-009739](#tc-009739), [TC-009740](#tc-009740), [TC-009741](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L9), [TC-009743](#tc-009743), [TC-009744](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L12), [TC-009745](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L13), [TC-009746](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L14), [TC-009747](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L15), [TC-009748](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L16), [TC-009749](#tc-009749), [TC-009750](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L18), [TC-009751](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L19), [TC-009752](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L20), [TC-009753](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L21), [TC-009754](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L22), [TC-009755](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L23), [TC-009756](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L24), [TC-009757](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L25), [TC-009758](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L26), [TC-009759](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L27), [TC-009760](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L28), [TC-009761](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L29), [TC-009762](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L30), [TC-009763](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L31), [TC-009764](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L32), [TC-009765](#tc-009765), [TC-009766](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L34), [TC-009767](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L35), [TC-009768](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L36), [TC-009769](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L37), [TC-009770](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L38), [TC-009771](#tc-009771), [TC-009772](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L40), [TC-009773](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L41), [TC-009774](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L42), [TC-009775](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L43), [TC-009776](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L44), [TC-009777](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L45), [TC-009778](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L46), [TC-009779](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L47), [TC-009780](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L48), [TC-009781](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L49), [TC-009782](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L50), [TC-009783](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L51), [TC-009784](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L52), [TC-009785](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L53), [TC-009786](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L54), [TC-009787](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L55), [TC-009788](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L56), [TC-009789](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L57), [TC-009790](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L58), [TC-009791](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L59), [TC-009792](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L60), [TC-009793](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L61), [TC-009794](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L62), [TC-009795](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L63), [TC-009796](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L64), [TC-009797](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L65), [TC-009798](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L66), [TC-009799](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L67), [TC-009800](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L68), [TC-009801](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L69), [TC-009802](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L70), [TC-009803](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L71), [TC-009804](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L72), [TC-009805](#tc-009805), [TC-009806](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L74), [TC-009807](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L75), [TC-009808](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L76), [TC-009809](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L77), [TC-009810](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L78), [TC-009814](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L82), [TC-009815](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L83), [TC-009816](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L84), [TC-009817](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L85), [TC-009818](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L86), [TC-009819](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L87), [TC-009820](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L88), [TC-009821](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L89), [TC-009822](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L90), [TC-009823](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L91), [TC-009824](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L92), [TC-009825](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L93), [TC-009826](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L94), [TC-009827](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L95), [TC-009828](#tc-009828), [TC-009829](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L97), [TC-009830](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L98), [TC-009831](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L99), [TC-009832](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L100), [TC-009833](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L101), [TC-009834](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L102), [TC-009836](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L104), [TC-009837](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L105), [TC-009838](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L106), [TC-009839](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L107), [TC-009840](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L108), [TC-009841](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L109), [TC-009842](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L110), [TC-009843](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L111), [TC-009844](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L112), [TC-009845](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L113), [TC-009846](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L114), [TC-009847](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L115), [TC-009848](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L116), [TC-009849](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L117), [TC-009850](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L118), [TC-009851](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L119), [TC-009852](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L120), [TC-009853](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L121), [TC-009854](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L122), [TC-009855](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L123), [TC-009856](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L124), [TC-009857](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L125), [TC-009858](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L126), [TC-009859](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L127), [TC-009860](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L128), [TC-009861](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L129), [TC-009862](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L130), [TC-009863](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L131), [TC-009864](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L132), [TC-009865](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L133), [TC-009866](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L134), [TC-009867](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L135), [TC-009868](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L136), [TC-009869](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L137), [TC-009870](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L138), [TC-009871](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L139), [TC-009872](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L140), [TC-009873](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L141), [TC-009874](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L142), [TC-009875](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L143), [TC-009876](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L144), [TC-009877](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L145), [TC-009878](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L146), [TC-009879](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L147), [TC-009880](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L148), [TC-009881](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L149), [TC-009882](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L150), [TC-009883](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L151), [TC-009884](#tc-009884), [TC-009885](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L153), [TC-009886](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L154), [TC-009887](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L155), [TC-009888](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L156), [TC-009889](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L157), [TC-009890](#tc-009890), [TC-009891](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L159), [TC-009892](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L160), [TC-009893](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L161), [TC-009894](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L162), [TC-009895](#tc-009895), [TC-009896](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L164), [TC-009897](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L165), [TC-009898](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L166), [TC-009899](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L167), [TC-009900](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L168), [TC-009901](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L169), [TC-009902](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L170), [TC-009903](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L171), [TC-009904](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L172), [TC-009905](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L173), [TC-009906](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L174), [TC-009968](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L236), [TC-009969](#tc-009969), [TC-009970](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L238), [TC-009971](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L239), [TC-009972](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L240), [TC-009973](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L241), [TC-009974](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L242), [TC-009975](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L243), [TC-009976](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L244), [TC-009977](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L245), [TC-009978](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L246), [TC-009979](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L247), [TC-009980](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L248), [TC-009981](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L249), [TC-009982](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L250), [TC-009983](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L251), [TC-009984](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L252), [TC-009985](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L253), [TC-009987](#tc-009987), [TC-009988](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L256), [TC-009989](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L257), [TC-009990](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L258), [TC-009991](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L259), [TC-009992](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L260), [TC-009993](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L261), [TC-009994](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L262), [TC-009995](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L263), [TC-009996](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L264), [TC-009997](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L265), [TC-010183](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L451), [TC-010184](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L452), [TC-010185](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L453), [TC-010186](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L454), [TC-010187](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L455), [TC-010188](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L456), [TC-010189](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L457), [TC-010190](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L458), [TC-010191](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L459), [TC-010192](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L460), [TC-010193](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L461), [TC-010194](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L462), [TC-010195](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L463), [TC-010196](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L464), [TC-010197](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L465), [TC-010198](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L466), [TC-010199](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L467), [TC-010200](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L468), [TC-010201](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L469), [TC-010202](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L470), [TC-010203](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L471), [TC-010204](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L472), [TC-010205](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L473), [TC-010206](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L474), [TC-010207](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L475), [TC-010208](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L476), [TC-010209](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L477), [TC-010210](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L478), [TC-010211](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L479), [TC-010212](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L480), [TC-010213](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L481), [TC-010214](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L482), [TC-010215](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L483), [TC-010216](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L484), [TC-010217](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L485), [TC-010218](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L486), [TC-010219](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L487), [TC-010220](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L488), [TC-010221](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L489), [TC-010222](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L490), [TC-010223](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L491), [TC-010224](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L492), [TC-010225](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L493), [TC-010226](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L494), [TC-010227](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L495), [TC-010228](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L496), [TC-010229](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L497), [TC-010230](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L498), [TC-010231](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L499), [TC-010232](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L500), [TC-010233](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L501), [TC-010234](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L502) and 91 more - every one is in [Defects_in_the_run.csv](Defects_in_the_run.csv)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-009749](#tc-009749) ([definition](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L17)) | `needs_client_input` | Standard Message Data Segment: Card Discretionary Block Data one byte over its documented maximum length (51) | Card Discretionary Block Data one byte over its documented maximum length (51) | [TD-TC-009749.json](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009749.json) |
| [TC-009805](#tc-009805) ([definition](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L73)) | `needs_client_input` | Standard Message Data Segment: Segment Length one more than its rendered bytes | Segment 100 Segment Length one more than its rendered bytes | [TD-TC-009805.json](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009805.json) |
| [TC-009884](#tc-009884) ([definition](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L152)) | `needs_client_input` | Totals Data Segment: Card Label one byte over its documented maximum length (4) | Card Label one byte over its documented maximum length (4) | [TD-TC-009884.json](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009884.json) |
| [TC-009890](#tc-009890) ([definition](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L158)) | `needs_client_input` | Totals Data Segment: Card Type Total Count one byte over its documented maximum length (5) | Card Type Total Count one byte over its documented maximum length (5) | [TD-TC-009890.json](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009890.json) |
| [TC-009743](#tc-009743) ([definition](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L11)) | `needs_client_input` | Standard Message Data Segment: Prompt Code one byte over its documented maximum length (4) | Prompt Code one byte over its documented maximum length (4) | [TD-TC-009743.json](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009743.json) |
| [TC-009969](#tc-009969) ([definition](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L237)) | `needs_client_input` | Variable Information Data Segment: Variable Information Indicator one byte over its documented maximum length (3) | Variable Information Indicator one byte over its documented maximum length (3) | [TD-TC-009969.json](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009969.json) |
| [TC-009735](#tc-009735) ([definition](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L3)) | `needs_client_input` | Standard Message Data Segment: Information Byte exactly at its documented maximum length (1 bytes) is accepted | Information Byte exactly at its documented maximum length (1 bytes) is accepted | [TD-TC-009735.json](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009735.json) |
| [TC-009740](#tc-009740) ([definition](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L8)) | `needs_client_input` | Standard Message Data Segment: Terminal Identifier exactly at its documented maximum length (22 bytes) is accepted | Terminal Identifier exactly at its documented maximum length (22 bytes) is accepted | [TD-TC-009740.json](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009740.json) |
| [TC-009765](#tc-009765) ([definition](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L33)) | `needs_client_input` | Standard Message Data Segment: Fuel Purchase Amount exactly at its documented range minimum (1-99999999) is accepted | Fuel Purchase Amount exactly at its documented range minimum (1-99999999) is accepted | [TD-TC-009765.json](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009765.json) |
| [TC-009771](#tc-009771) ([definition](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L39)) | `blocked_verification` | Standard Message Data Segment: Nonfuel Amount exactly at its documented range minimum (1-99999999) is accepted | Nonfuel Amount exactly at its documented range minimum (1-99999999) is accepted | [TD-TC-009771.json](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009771.json) |
| [TC-010361](#tc-010361) ([definition](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L628)) | `needs_client_input` | Financial Transaction Request – Message structure: Maximal field-inclusion profile request is accepted | Maximal field-inclusion profile request is accepted | [TD-TC-010361.json](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-010361.json) |
| [TC-009739](#tc-009739) ([definition](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L7)) | `ready` | Standard Message Data Segment: Terminal Identifier one byte over its documented maximum length (22) | Terminal Identifier one byte over its documented maximum length (22) | [TD-TC-009739.json](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009739.json) |
| + 3 more: [TC-009828](#tc-009828), [TC-009895](#tc-009895), [TC-009987](#tc-009987) | | | | |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-009749 | - | [TD-TC-009749.json line 9](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009749.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-009805 | - | [TD-TC-009805.json line 9](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009805.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-009884 | - |  → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-009890 | - |  → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-009743 | - | [TD-TC-009743.json line 9](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009743.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-009969 | - | [TD-TC-009969.json line 9](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009969.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-009735 | - | [TD-TC-009735.json line 9](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009735.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-009740 | - | [TD-TC-009740.json line 9](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009740.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-009765 | - | [TD-TC-009765.json line 9](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009765.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-009771 | - | [TD-TC-009771.json line 9](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009771.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-010361 | - | [TD-TC-010361.json line 9](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-010361.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-009739 | - | [TD-TC-009739.json line 9](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009739.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `AAAAAAAAAAAAAAAAAAAAAAA` | The Terminal Identifier is a placeholder |
| TC-009739 | - | test case record [test_cases.jsonl line 7](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L7) → `status` | `status` = `ready` | Marked 'ready' although the terminal is a placeholder |
| TC-009828 | - |  → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-009895 | - |  → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-009987 | - | [TD-TC-009987.json line 9](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009987.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |

### Expected behavior

- Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier.
- `status` = `requires_review` (not `ready`) until the real Terminal Identifier is supplied.

### Why it matters

- The test case flags the merchant as a placeholder (MERCHANT_PLACEHOLDER), so 'JX41894821001' was generated, not assigned by BUYPASS. Its State Code (positions 3-4) '41' = Oregon (OR), United States.
- The test case flags the merchant as a placeholder (MERCHANT_PLACEHOLDER), so 'AAAAAAAAAAAAAAAAAAAAAAA' was generated, not assigned by BUYPASS. Its State Code (positions 3-4) 'AA' = not a valid State Code.
- The test case status is 'ready', but its Terminal Identifier is still a placeholder.

**BA explanation:** "Every request uses a made-up terminal. BUYPASS only accepts terminals it has set up, so these tests cannot run until the real Terminal ID is supplied - and they should not be 'ready' until then."

### Acceptance criteria

- Client / BUYPASS supply the real Terminal Identifier of the merchant's terminal; every step uses it and the Segment 100 length is recalculated.
- A test case with a placeholder terminal has a status other than 'ready'.
- A regression check flags 'ready' test cases whose merchant is a placeholder.

**Specification reference (ATL105, word for word):**

- Element 102 Terminal Identifier (Chapter 13), PDF p.417 (printed 13-77): "The Terminal Identifier must be assigned by and set up at BUYPASS." ([ATL105 text line 23795](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L23795))
- Element 102 Terminal Identifier (Chapter 13), PDF p.417 (printed 13-77): "State Code (Pos. Nos. 3–4) Any valid 2-character State Code (ANSI® Code)." ([ATL105 text line 23816](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L23816))
- Appendix D. Valid State Codes, PDF p.515 (printed Appendix D-2): "Oregon OR 41" ([ATL105 text line 28244](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L28244))

**Test data excerpt - [TC-009749](#tc-009749), step 1, `TD-TC-009749.json` (selected fields, actual then expected):**

```jsonc
// actual - line 7
"SegmentLength": "118",
// expected
"SegmentLength": "118",  // I-01: recalculate: 105 + length of the real Terminal Identifier
// actual - line 9
"TerminalIdentifier": "JX41894821001",
// expected
"TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
```

<a id="d4"></a>

## Defect 4: Positive boundary test: the value is not at the documented limit or is not a valid value

**Priority:** High · **Kind:** Test data defect · **Test cases:** 5 shown (32 in the run) · **Defect id:** D-15 (also in 24-11 (32 test cases))

<details><summary>All 32 test cases of the run with this defect (click to expand)</summary>

[TC-009735](#tc-009735), [TC-009740](#tc-009740), [TC-009747](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L15), [TC-009750](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L18), [TC-009756](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L24), [TC-009762](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L30), [TC-009765](#tc-009765), [TC-009766](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L34), [TC-009768](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L36), [TC-009771](#tc-009771), [TC-009773](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L41), [TC-009777](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L45), [TC-009778](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L46), [TC-009780](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L48), [TC-009828](#tc-009828), [TC-009833](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L101), [TC-009845](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L113), [TC-009914](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L182), [TC-009957](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L225), [TC-009979](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L247), [TC-009980](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L248), [TC-010008](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L276), [TC-010047](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L315), [TC-010099](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L367), [TC-010167](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L435), [TC-010203](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L471), [TC-010248](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L516), [TC-010282](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L549), [TC-010288](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L555), [TC-010310](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L577), [TC-010316](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L583), [TC-010336](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L603)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-009735](#tc-009735) ([definition](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L3)) | `needs_client_input` | Standard Message Data Segment: Information Byte exactly at its documented maximum length (1 bytes) is accepted | Information Byte exactly at its documented maximum length (1 bytes) is accepted | [TD-TC-009735.json](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009735.json) |
| [TC-009740](#tc-009740) ([definition](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L8)) | `needs_client_input` | Standard Message Data Segment: Terminal Identifier exactly at its documented maximum length (22 bytes) is accepted | Terminal Identifier exactly at its documented maximum length (22 bytes) is accepted | [TD-TC-009740.json](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009740.json) |
| [TC-009765](#tc-009765) ([definition](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L33)) | `needs_client_input` | Standard Message Data Segment: Fuel Purchase Amount exactly at its documented range minimum (1-99999999) is accepted | Fuel Purchase Amount exactly at its documented range minimum (1-99999999) is accepted | [TD-TC-009765.json](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009765.json) |
| [TC-009771](#tc-009771) ([definition](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L39)) | `blocked_verification` | Standard Message Data Segment: Nonfuel Amount exactly at its documented range minimum (1-99999999) is accepted | Nonfuel Amount exactly at its documented range minimum (1-99999999) is accepted | [TD-TC-009771.json](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009771.json) |
| [TC-009828](#tc-009828) ([definition](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L96)) | `needs_client_input` | Totals Data Segment: Information Byte exactly at its documented maximum length (1 bytes) is accepted | Information Byte exactly at its documented maximum length (1 bytes) is accepted | [TD-TC-009828.json](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009828.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-009735 | 1 | [TD-TC-009735.json line 8](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009735.json#L8) → `Standard Message Data Segment → InformationByte` | `A` | Information Byte is not valid |
| TC-009740 | 1 | [TD-TC-009740.json line 9](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009740.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | Terminal Identifier is not at its documented maximum length |
| TC-009765 | 1 | [TD-TC-009765.json line 18](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009765.json#L18) → `Standard Message Data Segment → FuelPurchaseAmount` | `00000001` | Fuel Purchase Amount is not valid |
| TC-009771 | 1 | [TD-TC-009771.json line 19](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009771.json#L19) → `Standard Message Data Segment → NonfuelAmount` | `00000001` | Nonfuel Amount is not valid |
| TC-009771 | 1 | test case record [test_cases.jsonl line 39](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L39) → `rule_checks LEG-NONFUEL-AMOUNT-MAX-LENGTH (step 1)` | `rule_checks LEG-NONFUEL-AMOUNT-MAX-LENGTH (step 1)` = `null` | Test data does not meet the test case's own rule check LEG-NONFUEL-AMOUNT-MAX-LENGTH |
| TC-009828 | 1 | [TD-TC-009828.json line 8](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009828.json#L8) → `Totals Data Segment → InformationByte` | `A` | Information Byte (Totals) is not valid |

### Expected behavior

- A value that meets: 1 character: 'A' = not a valid code.
- A valid Terminal Identifier of exactly 22 characters, or drop the test if no such value can be approved.
- A value that meets: N, variable length 7 with two assumed decimals: '00000001' = $0.01.
- A value that meets: Digits only, at most 7 for MasterCard (8 only for Amex): '00000001' = $0.01.
- Correct the test data (or the rule check) so that the assertion holds.
- A value that meets: 'A' = not valid.

### Why this is a defect

- 'A' is not a valid Information Byte (?, 0 or 1).
- The test is meant to send Terminal Identifier at exactly 22 characters, but 'JX41894821001' has 13, so the boundary is not tested.
- '00000001' is 8 characters long; the field allows at most 7.
- The test case asserts 'Nonfuel Amount maximum length 7 for this network (p.393: A maximum length of 7 bytes is allowed for all other card types.)' (value_length_max, expect hold), but in the test data: Nonfuel Amount '00000001' has 8 characters, maximum 7.

### Acceptance criteria

- Send a valid value of exactly the documented maximum length; if no such value can be approved (a MasterCard card number is 16 digits, not 24), drop the positive boundary test.

**Specification reference (ATL105, word for word):**

- Element 44 Information Byte (Chapter 13), PDF p.386 (printed 13-46): "0 Single-message transmission" ([ATL105 text line 22405](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L22405))
- Element 41 Fuel Purchase Amount (Chapter 13), PDF p.385 (printed 13-45): "Representation: Variable length of up to eight digits with two assumed decimal places" ([ATL105 text line 22330](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L22330))
- Element 41 Fuel Purchase Amount (Chapter 13), PDF p.385 (printed 13-45): "Included on any transactions with fuel sales." ([ATL105 text line 22349](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L22349))
- Element 58 Nonfuel Amount (Chapter 13), PDF p.393 (printed 13-53): "A maximum length of 7 bytes is allowed for all other card types." ([ATL105 text line 22691](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L22691))

**Test data excerpt - [TC-009735](#tc-009735), step 1, `TD-TC-009735.json` (selected fields, actual then expected):**

```jsonc
// actual - line 8
"InformationByte": "A",
// expected
"InformationByte": "A",  // D-15: A value that meets: 1 character: 'A' = not a valid code.
```

<a id="d5"></a>

## Defect 5: Optional Segment 100 fields filled with invalid values or with values whose conditions do not apply

**Priority:** High · **Kind:** Test data defect · **Test cases:** 2 shown (8 in the run) · **Defect id:** D-02 (also in 24-11 (9 test cases))

<details><summary>All 8 test cases of the run with this defect (click to expand)</summary>

[TC-009759](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L27), [TC-009760](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L28), [TC-009765](#tc-009765), [TC-009766](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L34), [TC-009794](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L62), [TC-009798](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L66), [TC-010361](#tc-010361), [TC-010410](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L677)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-009765](#tc-009765) ([definition](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L33)) | `needs_client_input` | Standard Message Data Segment: Fuel Purchase Amount exactly at its documented range minimum (1-99999999) is accepted | Fuel Purchase Amount exactly at its documented range minimum (1-99999999) is accepted | [TD-TC-009765.json](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009765.json) |
| [TC-010361](#tc-010361) ([definition](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L628)) | `needs_client_input` | Financial Transaction Request – Message structure: Maximal field-inclusion profile request is accepted | Maximal field-inclusion profile request is accepted | [TD-TC-010361.json](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-010361.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-009765 | 1 | [TD-TC-009765.json line 18](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009765.json#L18) → `Standard Message Data Segment → FuelPurchaseAmount` | Fuel Purchase Amount '00000001' at a general (non-petroleum) merchant | Conditional fields sent although their condition does not apply |
| TC-010361 | 1 | [TD-TC-010361.json line 24](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-010361.json#L24), [TD-TC-010361.json line 17](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-010361.json#L17), [TD-TC-010361.json line 18](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-010361.json#L18) → `Standard Message Data Segment → LocalDateandLocalTime, PumpLaneNumber, FuelPurchaseAmount` | Local Date and Local Time '0615251430' (Element 49 identifies the date/time of a preauthorized transaction; this step is not one); Pump/Lane Number '1' at a general (non-petroleum) merchant; Fuel Purchase Amount '1' at a general (non-petroleum) merchant | Conditional fields sent although their condition does not apply |

### Expected behavior

- Send conditional fields only when their condition holds.

### Why this is a defect

- Fuel Purchase Amount '00000001' at a general (non-petroleum) merchant.
- Local Date and Local Time '0615251430' (Element 49 identifies the date/time of a preauthorized transaction; this step is not one); Pump/Lane Number '1' at a general (non-petroleum) merchant; Fuel Purchase Amount '1' at a general (non-petroleum) merchant.

### Acceptance criteria

- Send only the conditional fields whose condition holds: no Approval Number / Local Date and Time on a new authorization, a real DUKPT KSN + PIN block (32-36 characters) or nothing in Element 33, no fuel or pump data outside petroleum.

**Specification reference (ATL105, word for word):**

- Section 12.1 Standard Message Data Segment, PDF p.225 (printed 12-8): "Identifies the local date and local time of the preauthorized transaction." ([ATL105 text line 12991](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L12991))

**Test data excerpt - [TC-009765](#tc-009765), step 1, `TD-TC-009765.json` (selected fields, actual then expected):**

```jsonc
// actual - line 7
"SegmentLength": "091",
// expected
"SegmentLength": "091",  // I-01/D-02: recalculate: 070 + length of the real Terminal Identifier
// actual - line 18
"FuelPurchaseAmount": "00000001",
// expected
"FuelPurchaseAmount": "",  // D-15: A value that meets: N, variable length 7 with two assumed decimals: '00000001' = $0.01.; D-02: empty - fuel field at a non-petroleum merchant
```

<a id="d6"></a>

## Defect 6: 'Different terminal' negative tests use a terminal BUYPASS does not know

**Priority:** Medium · **Kind:** To confirm with BUYPASS / SME · **Test cases:** 1 shown (18 in the run) · **Defect id:** C-07 (also in 24-11 (18 test cases))

<details><summary>All 18 test cases of the run with this defect (click to expand)</summary>

[TC-009739](#tc-009739), [TC-009741](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L9), [TC-009742](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L10), [TC-009811](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L79), [TC-009812](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L80), [TC-009813](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L81), [TC-010355](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L622), [TC-010363](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L630), [TC-010373](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L640), [TC-010374](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L641), [TC-010375](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L642), [TC-010376](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L643), [TC-010377](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L644), [TC-010399](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L666), [TC-010412](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L679), [TC-010419](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L686), [TC-010420](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L687), [TC-010421](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L688)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-009739](#tc-009739) ([definition](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L7)) | `ready` | Standard Message Data Segment: Terminal Identifier one byte over its documented maximum length (22) | Terminal Identifier one byte over its documented maximum length (22) | [TD-TC-009739.json](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009739.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-009739 | 1 | [TD-TC-009739.json line 9](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009739.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `AAAAAAAAAAAAAAAAAAAAAAA` | The 'different terminal' is a generated value not set up at BUYPASS |

### Expected behavior

- Use a second real terminal of the same merchant.

### Why it matters

- Step 1 uses the generated Terminal Identifier 'AAAAAAAAAAAAAAAAAAAAAAA' (method deliberate_violation_length). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule.

**BA explanation:** "To prove that a follow-on from another device is declined, the other device must be a real terminal of the same merchant. With a made-up terminal the decline only proves that unknown terminals are rejected."

### Acceptance criteria

- The follow-on step uses a second real Terminal Identifier of the same merchant, assigned by BUYPASS.

**Specification reference (ATL105, word for word):**

- Element 102 Terminal Identifier (Chapter 13), PDF p.417 (printed 13-77): "The Terminal Identifier must be assigned by and set up at BUYPASS." ([ATL105 text line 23795](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L23795))
- Section 2.3.1 Time-out by Customer's Host/Controller/POS System, PDF p.40 (printed 2-5): "A TOR must be sent from the same device as the original financial transaction request that resulted in the TOR." ([ATL105 text line 2181](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L2181))

**Test data excerpt - [TC-009739](#tc-009739), step 1, `TD-TC-009739.json` (selected fields, actual then expected):**

```jsonc
// actual - line 7
"SegmentLength": "093",
// expected
"SegmentLength": "093",  // I-01/C-07: recalculate: 070 + length of the real Terminal Identifier
// actual - line 9
"TerminalIdentifier": "AAAAAAAAAAAAAAAAAAAAAAA",
// expected
"TerminalIdentifier": "<second Terminal Identifier of the same merchant, assigned by BUYPASS>",  // N-01: different from step None ('A value that meets: Device Type 'AA' + State Code 'AA' (not in Appendix D) + Merchant Number and Device Number 'AAAAAAAAAAAAAAAAAAA'.') on purpose - the rule this negative test breaks; keep; I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal; C-07: a second real terminal of the same merchant (still different from step None)
```

<a id="d7"></a>

## Defect 7: EMV chip data is generated, not captured from a card or simulator

**Priority:** Medium · **Kind:** Awaiting client input / run-time value · **Test cases:** 9 shown (225 in the run) · **Defect id:** I-04 (also in 24-11 (225 test cases))

<details><summary>All 225 test cases of the run with this defect (click to expand)</summary>

[TC-009733](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L1), [TC-009734](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L2), [TC-009735](#tc-009735), [TC-009736](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L4), [TC-009737](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L5), [TC-009738](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L6), [TC-009739](#tc-009739), [TC-009740](#tc-009740), [TC-009741](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L9), [TC-009742](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L10), [TC-009743](#tc-009743), [TC-009744](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L12), [TC-009745](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L13), [TC-009746](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L14), [TC-009747](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L15), [TC-009748](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L16), [TC-009749](#tc-009749), [TC-009750](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L18), [TC-009751](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L19), [TC-009752](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L20), [TC-009753](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L21), [TC-009754](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L22), [TC-009755](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L23), [TC-009756](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L24), [TC-009757](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L25), [TC-009758](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L26), [TC-009759](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L27), [TC-009760](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L28), [TC-009761](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L29), [TC-009762](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L30), [TC-009763](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L31), [TC-009764](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L32), [TC-009765](#tc-009765), [TC-009766](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L34), [TC-009767](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L35), [TC-009768](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L36), [TC-009769](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L37), [TC-009770](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L38), [TC-009771](#tc-009771), [TC-009772](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L40), [TC-009773](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L41), [TC-009774](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L42), [TC-009775](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L43), [TC-009776](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L44), [TC-009777](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L45), [TC-009778](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L46), [TC-009779](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L47), [TC-009780](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L48), [TC-009781](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L49), [TC-009782](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L50), [TC-009783](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L51), [TC-009784](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L52), [TC-009785](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L53), [TC-009786](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L54), [TC-009787](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L55), [TC-009788](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L56), [TC-009789](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L57), [TC-009790](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L58), [TC-009791](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L59), [TC-009792](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L60), [TC-009793](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L61), [TC-009794](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L62), [TC-009795](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L63), [TC-009796](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L64), [TC-009797](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L65), [TC-009798](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L66), [TC-009799](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L67), [TC-009800](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L68), [TC-009801](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L69), [TC-009802](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L70), [TC-009803](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L71), [TC-009804](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L72), [TC-009805](#tc-009805), [TC-009806](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L74), [TC-009808](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L76), [TC-009809](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L77), [TC-009810](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L78), [TC-009811](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L79), [TC-009812](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L80), [TC-009813](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L81), [TC-009814](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L82), [TC-009815](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L83), [TC-009816](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L84), [TC-009817](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L85), [TC-009818](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L86), [TC-009819](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L87), [TC-009820](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L88), [TC-009821](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L89), [TC-009822](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L90), [TC-009823](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L91), [TC-009824](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L92), [TC-009825](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L93), [TC-009968](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L236), [TC-009969](#tc-009969), [TC-009970](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L238), [TC-009971](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L239), [TC-009972](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L240), [TC-009973](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L241), [TC-009974](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L242), [TC-009975](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L243), [TC-009976](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L244), [TC-009977](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L245), [TC-009978](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L246), [TC-009979](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L247), [TC-009980](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L248), [TC-009981](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L249), [TC-009982](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L250), [TC-009983](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L251), [TC-009984](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L252), [TC-009985](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L253), [TC-009989](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L257), [TC-009990](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L258), [TC-009991](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L259), [TC-009992](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L260), [TC-009993](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L261), [TC-009994](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L262), [TC-009995](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L263), [TC-009996](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L264), [TC-009997](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L265), [TC-010183](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L451), [TC-010184](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L452), [TC-010185](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L453), [TC-010186](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L454), [TC-010187](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L455), [TC-010188](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L456), [TC-010189](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L457), [TC-010190](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L458), [TC-010191](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L459), [TC-010192](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L460), [TC-010193](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L461), [TC-010194](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L462), [TC-010195](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L463), [TC-010196](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L464), [TC-010197](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L465), [TC-010198](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L466), [TC-010199](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L467), [TC-010200](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L468), [TC-010201](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L469), [TC-010202](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L470), [TC-010203](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L471), [TC-010204](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L472), [TC-010205](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L473), [TC-010206](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L474), [TC-010207](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L475), [TC-010208](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L476), [TC-010209](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L477), [TC-010210](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L478), [TC-010211](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L479), [TC-010212](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L480), [TC-010213](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L481), [TC-010214](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L482), [TC-010215](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L483), [TC-010216](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L484), [TC-010217](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L485), [TC-010218](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L486), [TC-010219](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L487), [TC-010220](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L488), [TC-010221](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L489), [TC-010222](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L490), [TC-010223](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L491), [TC-010224](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L492), [TC-010225](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L493), [TC-010226](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L494), [TC-010227](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L495), [TC-010228](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L496), [TC-010229](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L497), [TC-010230](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L498), [TC-010231](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L499), [TC-010232](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L500), [TC-010233](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L501), [TC-010234](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L502), [TC-010235](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L503), [TC-010236](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L504), [TC-010237](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L505), [TC-010364](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L631), [TC-010398](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L665), [TC-010399](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L666), [TC-010400](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L667), [TC-010401](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L668), [TC-010402](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L669), [TC-010403](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L670), [TC-010404](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L671), [TC-010405](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L672), [TC-010406](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L673), [TC-010407](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L674), [TC-010408](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L675), [TC-010409](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L676), [TC-010410](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L677), [TC-010411](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L678), [TC-010413](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L680), [TC-010414](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L681), [TC-010415](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L682), [TC-010416](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L683), [TC-010417](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L684), [TC-010418](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L685), [TC-010419](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L686), [TC-010420](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L687), [TC-010421](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L688), [TC-010422](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L689), [TC-010423](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L690), [TC-010424](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L691), [TC-010425](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L692), [TC-010426](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L693), [TC-010427](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L694), [TC-010428](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L695), [TC-010429](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L696), [TC-010430](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L697), [TC-010431](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L698), [TC-010432](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L699), [TC-010433](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L700), [TC-010434](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L701), [TC-010435](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L702), [TC-010436](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L703), [TC-010437](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L704), [TC-010438](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L705), [TC-010439](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L706), [TC-010440](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L707), [TC-010441](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L708), [TC-010442](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L709), [TC-010443](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L710), [TC-010444](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L711), [TC-010445](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L712), [TC-010446](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L713), [TC-010447](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L714), [TC-010448](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L715)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-009749](#tc-009749) ([definition](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L17)) | `needs_client_input` | Standard Message Data Segment: Card Discretionary Block Data one byte over its documented maximum length (51) | Card Discretionary Block Data one byte over its documented maximum length (51) | [TD-TC-009749.json](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009749.json) |
| [TC-009805](#tc-009805) ([definition](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L73)) | `needs_client_input` | Standard Message Data Segment: Segment Length one more than its rendered bytes | Segment 100 Segment Length one more than its rendered bytes | [TD-TC-009805.json](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009805.json) |
| [TC-009743](#tc-009743) ([definition](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L11)) | `needs_client_input` | Standard Message Data Segment: Prompt Code one byte over its documented maximum length (4) | Prompt Code one byte over its documented maximum length (4) | [TD-TC-009743.json](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009743.json) |
| [TC-009969](#tc-009969) ([definition](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L237)) | `needs_client_input` | Variable Information Data Segment: Variable Information Indicator one byte over its documented maximum length (3) | Variable Information Indicator one byte over its documented maximum length (3) | [TD-TC-009969.json](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009969.json) |
| [TC-009735](#tc-009735) ([definition](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L3)) | `needs_client_input` | Standard Message Data Segment: Information Byte exactly at its documented maximum length (1 bytes) is accepted | Information Byte exactly at its documented maximum length (1 bytes) is accepted | [TD-TC-009735.json](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009735.json) |
| [TC-009740](#tc-009740) ([definition](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L8)) | `needs_client_input` | Standard Message Data Segment: Terminal Identifier exactly at its documented maximum length (22 bytes) is accepted | Terminal Identifier exactly at its documented maximum length (22 bytes) is accepted | [TD-TC-009740.json](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009740.json) |
| [TC-009765](#tc-009765) ([definition](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L33)) | `needs_client_input` | Standard Message Data Segment: Fuel Purchase Amount exactly at its documented range minimum (1-99999999) is accepted | Fuel Purchase Amount exactly at its documented range minimum (1-99999999) is accepted | [TD-TC-009765.json](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009765.json) |
| [TC-009771](#tc-009771) ([definition](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L39)) | `blocked_verification` | Standard Message Data Segment: Nonfuel Amount exactly at its documented range minimum (1-99999999) is accepted | Nonfuel Amount exactly at its documented range minimum (1-99999999) is accepted | [TD-TC-009771.json](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009771.json) |
| [TC-009739](#tc-009739) ([definition](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L7)) | `ready` | Standard Message Data Segment: Terminal Identifier one byte over its documented maximum length (22) | Terminal Identifier one byte over its documented maximum length (22) | [TD-TC-009739.json](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009739.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-009749 | - | [TD-TC-009749.json line 51](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009749.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-009749 | - | [TD-TC-009749.json line 54](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009749.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=9BDD6CCFC3C2EE60, 9F36=1AD3, 9F37=F57376F6, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-009805 | - | [TD-TC-009805.json line 51](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009805.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-009805 | - | [TD-TC-009805.json line 54](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009805.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=6F1D5B4CA7CC2180, 9F36=9DED, 9F37=BC8BBA14, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-009743 | - | [TD-TC-009743.json line 48](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009743.json#L48) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-009743 | - | [TD-TC-009743.json line 51](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009743.json#L51) → `EMV Request Data Segment → EMVChipData` | `9F26=51852C6869DB235B, 9F36=F4BC, 9F37=DB45900C, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-009969 | - | [TD-TC-009969.json line 56](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009969.json#L56) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-009969 | - | [TD-TC-009969.json line 59](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009969.json#L59) → `EMV Request Data Segment → EMVChipData` | `9F26=981248349FA4D156, 9F36=4790, 9F37=C9A0D978, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-009735 | - | [TD-TC-009735.json line 51](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009735.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-009735 | - | [TD-TC-009735.json line 54](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009735.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=10E40F248A144726, 9F36=474D, 9F37=32180A66, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-009740 | - | [TD-TC-009740.json line 51](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009740.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-009740 | - | [TD-TC-009740.json line 54](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009740.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=077BCB0AACD5A10C, 9F36=1A07, 9F37=291CF6D3, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-009765 | - | [TD-TC-009765.json line 51](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009765.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-009765 | - | [TD-TC-009765.json line 54](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009765.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=D2DA1E1BF0755E0D, 9F36=4A53, 9F37=197ABC64, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-009771 | - | [TD-TC-009771.json line 51](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009771.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-009771 | - | [TD-TC-009771.json line 54](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009771.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=D32061BEEC05FFB2, 9F36=41D2, 9F37=2CFA7590, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-009739 | - | [TD-TC-009739.json line 51](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009739.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-009739 | - | [TD-TC-009739.json line 54](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009739.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=42B3EFDEDF06EDD1, 9F36=4BB2, 9F37=EA771E6A, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |

### Expected behavior

- Confirm the checksum of the host's current CA Public Key file before execution.
- Produce the chip data with a card simulator / HSM before execution.

### Why it matters

- The format is right (25 digits), but the value must be the checksum received in the device's last CA Public Key File Load; the test case marks it as a configured test-data value.
- ATL105 requires the exact values from the card-to-terminal interface; generated values cannot be authenticated by the issuer.

**BA explanation:** "Cryptogram, counters and terminal results in the chip data are generated values. The issuer cannot validate them, so the test needs chip data from the client's test card or simulator."

### Acceptance criteria

- Element 190 comes from the client's test card or simulator; the CA Public Key checksum comes from the current key load.

**Specification reference (ATL105, word for word):**

- Element 187 CA Public Key File Checksum (Chapter 13), PDF p.477 (printed 13-137): "Once received, the checksum must be used for all subsequent EMV transaction requests from this device." ([ATL105 text line 26381](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L26381))
- Element 190 EMV Chip Data (Chapter 13), PDF p.478 (printed 13-138): "All data elements must contain the exact values that were present on the card to terminal interface." ([ATL105 text line 26438](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L26438))

<a id="d8"></a>

## Defect 8: Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value)

**Priority:** Medium · **Kind:** Awaiting client input / run-time value · **Test cases:** 3 shown (21 in the run) · **Defect id:** I-12 (also in 24-11 (21 test cases))

<details><summary>All 21 test cases of the run with this defect (click to expand)</summary>

[TC-009743](#tc-009743), [TC-009744](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L12), [TC-009745](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L13), [TC-009753](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L21), [TC-009805](#tc-009805), [TC-009806](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L74), [TC-009814](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L82), [TC-009815](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L83), [TC-009816](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L84), [TC-010356](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L623), [TC-010361](#tc-010361), [TC-010378](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L645), [TC-010379](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L646), [TC-010380](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L647), [TC-010381](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L648), [TC-010382](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L649), [TC-010400](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L667), [TC-010410](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L677), [TC-010422](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L689), [TC-010423](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L690), [TC-010424](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L691)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-009805](#tc-009805) ([definition](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L73)) | `needs_client_input` | Standard Message Data Segment: Segment Length one more than its rendered bytes | Segment 100 Segment Length one more than its rendered bytes | [TD-TC-009805.json](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009805.json) |
| [TC-009743](#tc-009743) ([definition](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L11)) | `needs_client_input` | Standard Message Data Segment: Prompt Code one byte over its documented maximum length (4) | Prompt Code one byte over its documented maximum length (4) | [TD-TC-009743.json](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009743.json) |
| [TC-010361](#tc-010361) ([definition](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L628)) | `needs_client_input` | Financial Transaction Request – Message structure: Maximal field-inclusion profile request is accepted | Maximal field-inclusion profile request is accepted | [TD-TC-010361.json](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-010361.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-009805 | 1 | [TD-TC-009805.json line 16](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009805.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | `159B7473F748D976BBDA563A04B1182C240B` | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data |
| TC-009743 | 1 | [TD-TC-009743.json line 11](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009743.json#L11) → `Standard Message Data Segment → AccountNumber` | `5151415036705883` | Declared stand-in (awaiting_client_value): Account Number |
| TC-010361 | 1 | [TD-TC-010361.json line 16](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-010361.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | `E5621433217C49D58F0F6BADD5BA43E85899` | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data |

### Expected behavior

- Client to supply the value; recalculate the segment length when it is filled in.

### Why it matters

- Declared stand-in: test_data_meta/TD-TC-009805.meta.json lists EncryptedPINBlockData = '159B7473F748D976BBDA563A04B1182C240B' as awaiting_client_value (replaced by value from the client's PIN encryption device / test key profile). The validator reported D-09 X_TD_DIFFERS_FROM_TC: Encrypted PIN Block Data is sent although the test case omits it - The test case leaves Encrypted PIN Block Data out (method awaiting_client_value), but the file sends '159B7473F748D976BBDA563A04B1182C240B'.
- Declared stand-in: test_data_meta/TD-TC-009743.meta.json lists AccountNumber = '5151415036705883' as awaiting_client_value. The validator reported D-09 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5151415036705883'.
- Declared stand-in: test_data_meta/TD-TC-010361.meta.json lists EncryptedPINBlockData = 'E5621433217C49D58F0F6BADD5BA43E85899' as awaiting_client_value (replaced by value from the client's PIN encryption device / test key profile). The validator reported D-06 X_TD_DIFFERS_FROM_TC: Encrypted PIN Block Data is sent although the test case omits it - The test case leaves Encrypted PIN Block Data out (method awaiting_client_value), but the file sends 'E5621433217C49D58F0F6BADD5BA43E85899'.

### Acceptance criteria

- Client to supply the value; recalculate the segment length when it is filled in.

**Test data excerpt - [TC-009805](#tc-009805), step 1, `TD-TC-009805.json` (selected fields, actual then expected):**

```jsonc
// actual - line 16
"EncryptedPINBlockData": "159B7473F748D976BBDA563A04B1182C240B",
// expected
"EncryptedPINBlockData": "159B7473F748D976BBDA563A04B1182C240B",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
```

<a id="d9"></a>

## Defect 9: Totals Request device versions are generated placeholders

**Priority:** Medium · **Kind:** Awaiting client input / run-time value · **Test cases:** 4 shown (86 in the run) · **Defect id:** I-05 (also in 24-11 (86 test cases))

<details><summary>All 86 test cases of the run with this defect (click to expand)</summary>

[TC-009826](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L94), [TC-009827](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L95), [TC-009828](#tc-009828), [TC-009829](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L97), [TC-009830](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L98), [TC-009831](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L99), [TC-009832](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L100), [TC-009833](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L101), [TC-009834](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L102), [TC-009835](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L103), [TC-009836](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L104), [TC-009837](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L105), [TC-009838](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L106), [TC-009839](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L107), [TC-009840](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L108), [TC-009841](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L109), [TC-009842](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L110), [TC-009843](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L111), [TC-009844](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L112), [TC-009845](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L113), [TC-009846](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L114), [TC-009847](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L115), [TC-009848](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L116), [TC-009849](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L117), [TC-009850](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L118), [TC-009851](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L119), [TC-009852](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L120), [TC-009853](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L121), [TC-009854](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L122), [TC-009855](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L123), [TC-009856](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L124), [TC-009857](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L125), [TC-009858](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L126), [TC-009859](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L127), [TC-009860](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L128), [TC-009861](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L129), [TC-009862](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L130), [TC-009863](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L131), [TC-009864](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L132), [TC-009865](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L133), [TC-009866](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L134), [TC-009867](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L135), [TC-009868](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L136), [TC-009869](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L137), [TC-009870](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L138), [TC-009871](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L139), [TC-009872](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L140), [TC-009873](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L141), [TC-009874](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L142), [TC-009875](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L143), [TC-009876](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L144), [TC-009877](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L145), [TC-009878](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L146), [TC-009879](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L147), [TC-009880](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L148), [TC-009881](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L149), [TC-009882](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L150), [TC-009883](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L151), [TC-009884](#tc-009884), [TC-009885](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L153), [TC-009886](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L154), [TC-009887](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L155), [TC-009888](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L156), [TC-009889](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L157), [TC-009890](#tc-009890), [TC-009891](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L159), [TC-009892](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L160), [TC-009893](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L161), [TC-009894](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L162), [TC-009895](#tc-009895), [TC-009896](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L164), [TC-009897](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L165), [TC-009898](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L166), [TC-009899](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L167), [TC-009900](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L168), [TC-009901](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L169), [TC-009902](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L170), [TC-009903](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L171), [TC-009904](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L172), [TC-009905](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L173), [TC-009906](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L174), [TC-010449](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L716), [TC-010450](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L717), [TC-010452](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L719), [TC-010453](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L720), [TC-010454](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L721)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-009884](#tc-009884) ([definition](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L152)) | `needs_client_input` | Totals Data Segment: Card Label one byte over its documented maximum length (4) | Card Label one byte over its documented maximum length (4) | [TD-TC-009884.json](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009884.json) |
| [TC-009890](#tc-009890) ([definition](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L158)) | `needs_client_input` | Totals Data Segment: Card Type Total Count one byte over its documented maximum length (5) | Card Type Total Count one byte over its documented maximum length (5) | [TD-TC-009890.json](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009890.json) |
| [TC-009828](#tc-009828) ([definition](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L96)) | `needs_client_input` | Totals Data Segment: Information Byte exactly at its documented maximum length (1 bytes) is accepted | Information Byte exactly at its documented maximum length (1 bytes) is accepted | [TD-TC-009828.json](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009828.json) |
| [TC-009895](#tc-009895) ([definition](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L163)) | `needs_client_input` | Totals Data Segment: Card Type Total Count one below its documented range (00001-99999) | Card Type Total Count one below its documented range (00001-99999) | [TD-TC-009895.json](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009895.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-009884 | 1 | [TD-TC-009884.json line 5](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009884.json#L5) → `Totals Data Segment` | `4C7QT1BE, 6XSCQHWT, W6T6RW0B` | The device version fields of the Totals Request are generated values |
| TC-009890 | 1 | [TD-TC-009890.json line 5](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009890.json#L5) → `Totals Data Segment` | `4C7QT1BE, 6XSCQHWT, W6T6RW0B` | The device version fields of the Totals Request are generated values |
| TC-009828 | 1 | [TD-TC-009828.json line 5](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009828.json#L5) → `Totals Data Segment` | `4C7QT1BE, 6XSCQHWT, W6T6RW0B` | The device version fields of the Totals Request are generated values |
| TC-009895 | 1 | [TD-TC-009895.json line 5](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009895.json#L5) → `Totals Data Segment` | `4C7QT1BE, 6XSCQHWT, W6T6RW0B` | The device version fields of the Totals Request are generated values |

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

**Test data excerpt - [TC-009884](#tc-009884), step 1, `TD-TC-009884.json` (selected fields, actual then expected):**

```jsonc
// actual - line 5
"Totals Data Segment": {
// expected
"Totals Data Segment": {  // I-05: Use the versions of the certified device that runs the test.
```

<a id="d10"></a>

## Defect 10: Expected Response Code not stated for a step, or several codes accepted

**Priority:** Medium · **Kind:** Test case issue to correct · **Test cases:** 1 shown (121 in the run) · **Defect id:** C-04 (also in 24-11 (128 test cases))

<details><summary>All 121 test cases of the run with this defect (click to expand)</summary>

[TC-009828](#tc-009828), [TC-009833](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L101), [TC-009838](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L106), [TC-009842](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L110), [TC-009845](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L113), [TC-009852](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L120), [TC-009856](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L124), [TC-009861](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L129), [TC-009866](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L134), [TC-009871](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L139), [TC-009872](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L140), [TC-009874](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L142), [TC-009878](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L146), [TC-009882](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L150), [TC-009883](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L151), [TC-009885](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L153), [TC-009891](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L159), [TC-009896](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L164), [TC-009897](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L165), [TC-009899](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L167), [TC-009903](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L171), [TC-009904](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L172), [TC-009909](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L177), [TC-009914](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L182), [TC-009921](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L189), [TC-009927](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L195), [TC-009931](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L199), [TC-009934](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L202), [TC-009939](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L207), [TC-009940](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L208), [TC-009942](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L210), [TC-009947](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L215), [TC-009952](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L220), [TC-009957](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L225), [TC-009961](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L229), [TC-009962](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L230), [TC-009964](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L232), [TC-010000](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L268), [TC-010005](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L273), [TC-010006](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L274), [TC-010008](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L276), [TC-010013](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L281), [TC-010017](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L285), [TC-010022](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L290), [TC-010027](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L295), [TC-010034](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L302), [TC-010039](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L307), [TC-010040](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L308), [TC-010042](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L310), [TC-010047](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L315), [TC-010054](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L322), [TC-010060](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L328), [TC-010065](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L333), [TC-010070](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L338), [TC-010076](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L344), [TC-010081](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L349), [TC-010086](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L354), [TC-010094](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L362), [TC-010099](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L367), [TC-010104](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L372), [TC-010108](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L376), [TC-010111](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L379), [TC-010118](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L386), [TC-010122](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L390), [TC-010127](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L395), [TC-010132](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L400), [TC-010137](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L405), [TC-010138](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L406), [TC-010140](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L408), [TC-010145](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L413), [TC-010150](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L418), [TC-010154](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L422), [TC-010158](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L426), [TC-010159](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L427), [TC-010161](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L429), [TC-010167](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L435), [TC-010172](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L440), [TC-010173](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L441), [TC-010175](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L443), [TC-010179](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L447), [TC-010180](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L448), [TC-010240](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L508), [TC-010245](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L513), [TC-010246](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L514), [TC-010248](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L516), [TC-010253](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L521), [TC-010257](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L525), [TC-010262](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L530), [TC-010267](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L535), [TC-010272](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L540), [TC-010282](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L549), [TC-010288](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L555), [TC-010294](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L561), [TC-010299](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L566), [TC-010304](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L571), [TC-010310](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L577), [TC-010316](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L583), [TC-010321](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L588), [TC-010325](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L592), [TC-010330](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L597), [TC-010336](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L603), [TC-010341](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L608), [TC-010345](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L612), [TC-010350](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L617), [TC-010449](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L716), [TC-010450](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L717), [TC-010455](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L722), [TC-010456](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L723), [TC-010466](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L733), [TC-010467](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L734), [TC-010482](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L749), [TC-010483](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L750), [TC-010501](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L768), [TC-010502](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L769), [TC-010514](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L781), [TC-010520](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L786), [TC-010526](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L791), [TC-010529](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L793), [TC-010532](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L795), [TC-010538](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L800), [TC-010544](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L805)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-009828](#tc-009828) ([definition](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L96)) | `needs_client_input` | Totals Data Segment: Information Byte exactly at its documented maximum length (1 bytes) is accepted | Information Byte exactly at its documented maximum length (1 bytes) is accepted | [TD-TC-009828.json](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009828.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-009828 | - | test case record [test_cases.jsonl line 96](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L96) → `expected_response.response_code (step 1)` | `expected_response.response_code (step 1)` = `null` | The test case accepts several Response Codes instead of one |

### Expected behavior

- State the one expected Response Code for this transaction type (from BUYPASS or a reference run).

### Why it matters

- The test case accepts any of 5 = Approved - Totals; 6 = Approved - Totals with electronic mail retrieval pending; B = Approved - Totals with electronic mail retrieval pending and proprietary data pending; D = Approved - Totals with proprietary data pending; N = Approved - Totals with Proprietary Host Discount data pending; W = Approved - Totals with Proprietary Custom Receipt Text pending for the purchase step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns.

### Acceptance criteria

- State the expected Response Code (from BUYPASS or a reference run).

**Specification reference (ATL105, word for word):**

- Element 83 Response Code (Chapter 13), PDF p.404 (printed 13-64): "5 Approved—Totals" ([ATL105 text line 23213](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L23213))
- Element 83 Response Code (Chapter 13), PDF p.404 (printed 13-64): "6 Approved—Totals with electronic mail retrieval pending" ([ATL105 text line 23214](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L23214))
- Element 83 Response Code (Chapter 13), PDF p.404 (printed 13-64): "B Approved—Totals with electronic mail retrieval pending and proprietary data pending" ([ATL105 text line 23221](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L23221))
- Element 83 Response Code (Chapter 13), PDF p.404 (printed 13-64): "D Approved—Totals with proprietary data pending" ([ATL105 text line 23227](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L23227))
- Element 83 Response Code (Chapter 13), PDF p.404 (printed 13-64): "N Approved—Totals with Proprietary Host Discount data pending" ([ATL105 text line 23247](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L23247))
- Element 83 Response Code (Chapter 13), PDF p.405 (printed 13-65): "W Approved—Totals with Proprietary Custom Receipt Text pending" ([ATL105 text line 23271](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L23271))

<a id="d11"></a>

## Defect 11: Other points to confirm

**Priority:** Medium · **Kind:** To confirm with BUYPASS / SME · **Test cases:** 1 shown (1 in the run) · **Defect id:** S-05 (also in 24-11 (1 test cases))

<details><summary>All 1 test cases of the run with this defect (click to expand)</summary>

[TC-009895](#tc-009895)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-009895](#tc-009895) ([definition](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L163)) | `needs_client_input` | Totals Data Segment: Card Type Total Count one below its documented range (00001-99999) | Card Type Total Count one below its documented range (00001-99999) | [TD-TC-009895.json](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009895.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-009895 | 1 | [TD-TC-009895.json line 20](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009895.json#L20) → `Totals Data Segment → CardTypeTotalCount` | `00000` | The totals bucket is sent with a count of 00000 |

### Expected behavior

- Confirm with BUYPASS whether a bucket with a net count of zero is omitted or sent.

### Why it matters

- Element 16 allows 00001-99999, and the category section is sent only when data occurs for a card type. A net count of 00000 suggests the bucket should not be sent at all.

### Acceptance criteria

- Confirm with BUYPASS / SME.

**Specification reference (ATL105, word for word):**

- Element 16 Card Type Total Count (Chapter 13), PDF p.375 (printed 13-35): "Valid Codes/Values: 00001–99999" ([ATL105 text line 21894](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L21894))
- Section 12.6 Totals Data Segment, PDF p.237 (printed 12-20): "Field Nos. 15–17 are sent up to a maximum of 18 times—once for each of the following card types—in the order shown and only when data occurs for a card type." ([ATL105 text line 13692](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L13692))

**Test data excerpt - [TC-009895](#tc-009895), step 1, `TD-TC-009895.json` (selected fields, actual then expected):**

```jsonc
// actual - line 20
"CardTypeTotalCount": "00000"
// expected
"CardTypeTotalCount": "00000"  // S-05: Confirm with BUYPASS whether a bucket with a net count of zero is omitted or sent.
```

<a id="d12"></a>

## Defect 12: Same request as another test case (difference only on the device / response side)

**Priority:** Medium · **Kind:** To confirm with BUYPASS / SME · **Test cases:** 1 shown (87 in the run) · **Defect id:** C-08 (also in 24-11 (94 test cases))

<details><summary>All 87 test cases of the run with this defect (click to expand)</summary>

[TC-009912](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L180), [TC-009921](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L189), [TC-009938](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L206), [TC-009939](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L207), [TC-009957](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L225), [TC-010004](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L272), [TC-010008](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L276), [TC-010038](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L306), [TC-010045](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L313), [TC-010047](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L315), [TC-010057](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L325), [TC-010073](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L341), [TC-010097](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L365), [TC-010114](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L382), [TC-010136](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L404), [TC-010137](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L405), [TC-010154](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L422), [TC-010158](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L426), [TC-010164](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L432), [TC-010169](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L437), [TC-010172](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L440), [TC-010175](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L443), [TC-010179](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L447), [TC-010244](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L512), [TC-010248](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L516), [TC-010272](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L540), [TC-010455](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L722), [TC-010458](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L725), [TC-010461](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L728), [TC-010462](#tc-010462), [TC-010463](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L730), [TC-010464](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L731), [TC-010465](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L732), [TC-010466](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L733), [TC-010472](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L739), [TC-010473](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L740), [TC-010474](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L741), [TC-010475](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L742), [TC-010476](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L743), [TC-010477](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L744), [TC-010478](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L745), [TC-010479](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L746), [TC-010480](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L747), [TC-010481](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L748), [TC-010482](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L749), [TC-010483](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L750), [TC-010488](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L755), [TC-010489](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L756), [TC-010490](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L757), [TC-010491](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L758), [TC-010492](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L759), [TC-010493](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L760), [TC-010494](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L761), [TC-010495](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L762), [TC-010496](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L763), [TC-010497](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L764), [TC-010498](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L765), [TC-010499](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L766), [TC-010500](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L767), [TC-010507](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L774), [TC-010508](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L775), [TC-010509](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L776), [TC-010510](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L777), [TC-010511](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L778), [TC-010512](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L779), [TC-010513](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L780), [TC-010514](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L781), [TC-010519](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L785), [TC-010522](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L787), [TC-010523](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L788), [TC-010524](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L789), [TC-010525](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L790), [TC-010526](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L791), [TC-010528](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L792), [TC-010529](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L793), [TC-010531](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L794), [TC-010532](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L795), [TC-010534](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L796), [TC-010535](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L797), [TC-010536](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L798), [TC-010537](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L799), [TC-010538](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L800), [TC-010540](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L801), [TC-010541](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L802), [TC-010542](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L803), [TC-010543](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L804), [TC-010544](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L805)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-010462](#tc-010462) ([definition](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L729)) | `ready` | TransArmor Key Load Request – Message structure: Required field Terminal Identifier omitted | Required field Terminal Identifier omitted | [TD-TC-010462.json](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-010462.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-010462 | 1 | TD-TC-010462.json vs TD-TC-010010.json | `expected 1 vs 1` | Same request as TC-010010 (BRDE_TS13_TC23) |

### Expected behavior

- Check the difference on the device / in the response; optionally use another card.

### Why it matters

- Apart from the Sequence Number the message is identical to TC-010010 (all segments compared). TC-010010 expects 1; this test expects 1. What makes the two tests different is not in the message sent to BUYPASS.

### Acceptance criteria

- Check the difference on the device or in the response; optionally use another card.

<a id="d13"></a>

## Defect 13: No test data generated for a host test case

**Priority:** Medium · **Kind:** Awaiting client input / run-time value · **Test cases:** 1 shown (1 in the run) · **Defect id:** I-08 (also in 24-11 (1 test cases))

<details><summary>All 1 test cases of the run with this defect (click to expand)</summary>

[TC-009986](#tc-009986)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-009986](#tc-009986) ([definition](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L254)) | `blocked_no_test_data` | Variable Information Data Segment: Variable Information Length one more than the length of Variable Information | Variable Information Length one more than the length of Variable Information |  |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-009986 | - | test case record [test_cases.jsonl line 254](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L254) → `test_data_file` | `test_data_file` = `null` | No test data was generated for this host test case |

### Expected behavior

- Generate the test data once the missing input is available.

### Why it matters

- The test case sends a message to BUYPASS (EMV Financial Transaction Request) but has no test data file (status blocked_no_test_data).

### Acceptance criteria

- Generate the test data when the missing input is available.

<a id="d14"></a>

## Defect 14: Expiry format for stored credentials (entry mode 10) not stated

**Priority:** Medium · **Kind:** To confirm with BUYPASS / SME · **Test cases:** 1 shown (2 in the run) · **Defect id:** S-01 (also in 24-11 (2 test cases))

<details><summary>All 2 test cases of the run with this defect (click to expand)</summary>

[TC-009987](#tc-009987), [TC-009988](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L256)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-009987](#tc-009987) ([definition](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L255)) | `requires_review` | Variable Information Data Segment: POS Additional Information Indicator - Initial/Credential on File Indicator (Sub Table 08): code 'X' outside its documented valid codes I/C | Table 032 POS Additional Information Indicator - Initial/Credential on File Indicator (Sub Table 08): code 'X' outside its documented valid codes I/C | [TD-TC-009987.json](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009987.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-009987 | - | Card Discretionary Block Data (entry mode 10 steps) | `1229` | Expiry format for stored credentials is not stated |

### Expected behavior

- Confirm the expiry format for entry mode 10 with BUYPASS.

### Why it matters

- The stored-credential steps send the expiry as MMYY, the format for manually entered cards. ATL105 also says that card data the merchant stored is sent as Account Number = YYMM. Entry mode 10 uses stored credentials, and the spec does not say which of the two applies.

### Acceptance criteria

- Confirm with BUYPASS.

**Specification reference (ATL105, word for word):**

- Element 12 Card Discretionary Block Data (Chapter 13), PDF p.372 (printed 13-32): "For a card whose number has been manually entered, the expiration date is in MMYY format" ([ATL105 text line 21761](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L21761))
- Section 10.1.8.2 Track Support Requirements, PDF p.94 (printed 10-15): "The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date (Storage format – YYMM)." ([ATL105 text line 4564](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L4564))

<a id="d15"></a>

## Defect 15: ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context

**Priority:** Low · **Kind:** Citation issue · **Test cases:** 11 shown (660 in the run) · **Defect id:** Q-01, Q-03 (also in 24-11 (805 test cases))

<details><summary>All 660 test cases of the run with this defect (click to expand)</summary>

[TC-009733](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L1), [TC-009734](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L2), [TC-009735](#tc-009735), [TC-009736](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L4), [TC-009737](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L5), [TC-009738](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L6), [TC-009739](#tc-009739), [TC-009740](#tc-009740), [TC-009741](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L9), [TC-009742](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L10), [TC-009743](#tc-009743), [TC-009744](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L12), [TC-009745](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L13), [TC-009746](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L14), [TC-009747](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L15), [TC-009748](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L16), [TC-009749](#tc-009749), [TC-009750](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L18), [TC-009751](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L19), [TC-009752](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L20), [TC-009753](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L21), [TC-009754](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L22), [TC-009755](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L23), [TC-009756](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L24), [TC-009757](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L25), [TC-009758](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L26), [TC-009759](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L27), [TC-009760](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L28), [TC-009761](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L29), [TC-009762](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L30), [TC-009763](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L31), [TC-009767](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L35), [TC-009768](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L36), [TC-009769](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L37), [TC-009772](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L40), [TC-009773](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L41), [TC-009774](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L42), [TC-009779](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L47), [TC-009780](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L48), [TC-009781](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L49), [TC-009785](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L53), [TC-009786](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L54), [TC-009787](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L55), [TC-009788](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L56), [TC-009793](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L61), [TC-009794](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L62), [TC-009795](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L63), [TC-009797](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L65), [TC-009798](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L66), [TC-009799](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L67), [TC-009800](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L68), [TC-009801](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L69), [TC-009802](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L70), [TC-009803](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L71), [TC-009804](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L72), [TC-009808](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L76), [TC-009809](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L77), [TC-009810](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L78), [TC-009811](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L79), [TC-009812](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L80), [TC-009813](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L81), [TC-009814](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L82), [TC-009815](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L83), [TC-009816](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L84), [TC-009817](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L85), [TC-009818](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L86), [TC-009819](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L87), [TC-009820](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L88), [TC-009821](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L89), [TC-009822](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L90), [TC-009823](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L91), [TC-009824](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L92), [TC-009825](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L93), [TC-009826](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L94), [TC-009827](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L95), [TC-009828](#tc-009828), [TC-009829](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L97), [TC-009830](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L98), [TC-009831](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L99), [TC-009832](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L100), [TC-009833](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L101), [TC-009834](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L102), [TC-009835](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L103), [TC-009836](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L104), [TC-009837](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L105), [TC-009838](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L106), [TC-009839](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L107), [TC-009841](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L109), [TC-009842](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L110), [TC-009843](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L111), [TC-009844](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L112), [TC-009845](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L113), [TC-009846](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L114), [TC-009847](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L115), [TC-009848](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L116), [TC-009850](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L118), [TC-009851](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L119), [TC-009852](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L120), [TC-009853](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L121), [TC-009854](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L122), [TC-009855](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L123), [TC-009856](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L124), [TC-009857](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L125), [TC-009858](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L126), [TC-009860](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L128), [TC-009861](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L129), [TC-009862](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L130), [TC-009863](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L131), [TC-009865](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L133), [TC-009866](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L134), [TC-009867](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L135), [TC-009868](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L136), [TC-009873](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L141), [TC-009874](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L142), [TC-009875](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L143), [TC-009877](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L145), [TC-009878](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L146), [TC-009879](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L147), [TC-009880](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L148), [TC-009884](#tc-009884), [TC-009885](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L153), [TC-009886](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L154), [TC-009887](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L155), [TC-009888](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L156), [TC-009890](#tc-009890), [TC-009891](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L159), [TC-009892](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L160), [TC-009893](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L161), [TC-009898](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L166), [TC-009899](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L167), [TC-009900](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L168), [TC-009901](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L169), [TC-009907](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L175), [TC-009908](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L176), [TC-009909](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L177), [TC-009910](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L178), [TC-009911](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L179), [TC-009912](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L180), [TC-009913](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L181), [TC-009914](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L182), [TC-009915](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L183), [TC-009916](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L184), [TC-009917](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L185), [TC-009918](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L186), [TC-009919](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L187), [TC-009920](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L188), [TC-009921](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L189), [TC-009922](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L190), [TC-009923](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L191), [TC-009924](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L192), [TC-009926](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L194), [TC-009927](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L195), [TC-009928](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L196), [TC-009930](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L198), [TC-009931](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L199), [TC-009932](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L200), [TC-009933](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L201), [TC-009934](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L202), [TC-009935](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L203), [TC-009936](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L204), [TC-009941](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L209), [TC-009942](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L210), [TC-009943](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L211), [TC-009945](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L213), [TC-009946](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L214), [TC-009947](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L215), [TC-009948](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L216), [TC-009950](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L218), [TC-009951](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L219), [TC-009952](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L220), [TC-009953](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L221), [TC-009955](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L223), [TC-009956](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L224), [TC-009957](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L225), [TC-009958](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L226), [TC-009963](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L231), [TC-009964](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L232), [TC-009965](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L233), [TC-009968](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L236), [TC-009969](#tc-009969), [TC-009970](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L238), [TC-009971](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L239), [TC-009972](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L240), [TC-009974](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L242), [TC-009975](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L243), [TC-009976](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L244), [TC-009977](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L245), [TC-009978](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L246), [TC-009979](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L247), [TC-009980](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L248), [TC-009981](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L249), [TC-009982](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L250), [TC-009983](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L251), [TC-009989](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L257), [TC-009990](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L258), [TC-009991](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L259), [TC-009992](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L260), [TC-009993](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L261), [TC-009994](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L262), [TC-009995](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L263), [TC-009996](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L264), [TC-009997](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L265), [TC-009998](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L266), [TC-009999](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L267), [TC-010000](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L268), [TC-010001](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L269), [TC-010002](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L270), [TC-010007](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L275), [TC-010008](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L276), [TC-010009](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L277), [TC-010010](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L278), [TC-010011](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L279), [TC-010012](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L280), [TC-010013](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L281), [TC-010014](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L282), [TC-010015](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L283), [TC-010016](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L284), [TC-010017](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L285), [TC-010018](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L286), [TC-010019](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L287), [TC-010021](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L289), [TC-010022](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L290), [TC-010023](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L291), [TC-010024](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L292), [TC-010026](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L294), [TC-010027](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L295), [TC-010028](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L296), [TC-010032](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L300), [TC-010033](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L301), [TC-010034](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L302), [TC-010035](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L303), [TC-010036](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L304), [TC-010041](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L309), [TC-010042](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L310), [TC-010043](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L311), [TC-010044](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L312), [TC-010045](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L313), [TC-010046](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L314), [TC-010047](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L315), [TC-010048](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L316), [TC-010049](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L317), [TC-010050](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L318), [TC-010051](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L319), [TC-010052](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L320), [TC-010053](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L321), [TC-010054](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L322), [TC-010055](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L323), [TC-010056](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L324), [TC-010057](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L325), [TC-010059](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L327) and 410 more - every one is in [Defects_in_the_run.csv](Defects_in_the_run.csv)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-009749](#tc-009749) ([definition](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L17)) | `needs_client_input` | Standard Message Data Segment: Card Discretionary Block Data one byte over its documented maximum length (51) | Card Discretionary Block Data one byte over its documented maximum length (51) | [TD-TC-009749.json](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009749.json) |
| [TC-009884](#tc-009884) ([definition](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L152)) | `needs_client_input` | Totals Data Segment: Card Label one byte over its documented maximum length (4) | Card Label one byte over its documented maximum length (4) | [TD-TC-009884.json](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009884.json) |
| [TC-009890](#tc-009890) ([definition](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L158)) | `needs_client_input` | Totals Data Segment: Card Type Total Count one byte over its documented maximum length (5) | Card Type Total Count one byte over its documented maximum length (5) | [TD-TC-009890.json](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009890.json) |
| [TC-009743](#tc-009743) ([definition](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L11)) | `needs_client_input` | Standard Message Data Segment: Prompt Code one byte over its documented maximum length (4) | Prompt Code one byte over its documented maximum length (4) | [TD-TC-009743.json](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009743.json) |
| [TC-009969](#tc-009969) ([definition](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L237)) | `needs_client_input` | Variable Information Data Segment: Variable Information Indicator one byte over its documented maximum length (3) | Variable Information Indicator one byte over its documented maximum length (3) | [TD-TC-009969.json](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009969.json) |
| [TC-009735](#tc-009735) ([definition](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L3)) | `needs_client_input` | Standard Message Data Segment: Information Byte exactly at its documented maximum length (1 bytes) is accepted | Information Byte exactly at its documented maximum length (1 bytes) is accepted | [TD-TC-009735.json](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009735.json) |
| [TC-009740](#tc-009740) ([definition](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L8)) | `needs_client_input` | Standard Message Data Segment: Terminal Identifier exactly at its documented maximum length (22 bytes) is accepted | Terminal Identifier exactly at its documented maximum length (22 bytes) is accepted | [TD-TC-009740.json](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009740.json) |
| [TC-010361](#tc-010361) ([definition](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L628)) | `needs_client_input` | Financial Transaction Request – Message structure: Maximal field-inclusion profile request is accepted | Maximal field-inclusion profile request is accepted | [TD-TC-010361.json](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-010361.json) |
| [TC-009739](#tc-009739) ([definition](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L7)) | `ready` | Standard Message Data Segment: Terminal Identifier one byte over its documented maximum length (22) | Terminal Identifier one byte over its documented maximum length (22) | [TD-TC-009739.json](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009739.json) |
| [TC-009828](#tc-009828) ([definition](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L96)) | `needs_client_input` | Totals Data Segment: Information Byte exactly at its documented maximum length (1 bytes) is accepted | Information Byte exactly at its documented maximum length (1 bytes) is accepted | [TD-TC-009828.json](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009828.json) |
| [TC-010462](#tc-010462) ([definition](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L729)) | `ready` | TransArmor Key Load Request – Message structure: Required field Terminal Identifier omitted | Required field Terminal Identifier omitted | [TD-TC-010462.json](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-010462.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-009749 | - | test case record [test_cases.jsonl line 17](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L17) → `spec_basis[0]` | `spec_basis[0]` = `p.371: "Card Discretionary Block Data: AN max 51"` | The quote cited for p.371 is not word-for-word in ATL105 |
| TC-009884 | - | test case record [test_cases.jsonl line 152](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L152) → `spec_basis[0]` | `spec_basis[0]` = `p.372: "Card Label: AN max 4"` | The quote cited for p.372 is not word-for-word in ATL105 |
| TC-009890 | - | test case record [test_cases.jsonl line 158](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L158) → `spec_basis[0]` | `spec_basis[0]` = `p.375: "Card Type Total Count: N max 5"` | The quote cited for p.375 is not word-for-word in ATL105 |
| TC-009743 | - | test case record [test_cases.jsonl line 11](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L11) → `spec_basis[0]` | `spec_basis[0]` = `p.400: "Prompt Code: AN max 4"` | The quote cited for p.400 is not word-for-word in ATL105 |
| TC-009969 | - | test case record [test_cases.jsonl line 237](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L237) → `spec_basis[0]` | `spec_basis[0]` = `p.422: "Variable Information Indicator: AN max 3"` | The quote cited for p.422 is not word-for-word in ATL105 |
| TC-009735 | - | test case record [test_cases.jsonl line 3](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L3) → `spec_basis[0]` | `spec_basis[0]` = `p.386: "Information Byte: AN max 1"` | The quote cited for p.386 is not word-for-word in ATL105 |
| TC-009740 | - | test case record [test_cases.jsonl line 8](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L8) → `spec_basis[0]` | `spec_basis[0]` = `p.417: "Terminal Identifier: AN max 22"` | The quote cited for p.417 is not word-for-word in ATL105 |
| TC-010361 | - | test case record [test_cases.jsonl line 628](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L628) → `spec_basis[0]` | `spec_basis[0]` = `p.None: "maximal"` | The citation of the rule gives no ATL105 page |
| TC-009739 | - | test case record [test_cases.jsonl line 7](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L7) → `spec_basis[0]` | `spec_basis[0]` = `p.417: "Terminal Identifier: AN max 22"` | The quote cited for p.417 is not word-for-word in ATL105 |
| TC-009828 | - | test case record [test_cases.jsonl line 96](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L96) → `spec_basis[0]` | `spec_basis[0]` = `p.386: "Information Byte: AN max 1"` | The quote cited for p.386 is not word-for-word in ATL105 |
| TC-010462 | - | test case record [test_cases.jsonl line 729](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L729) → `spec_basis[0]` | `spec_basis[0]` = `p.417: "Terminal Identifier: AN max 22"` | The quote cited for p.417 is not word-for-word in ATL105 |

### Expected behavior

- Quote the text exactly as it appears: "Account Number is considered the data before the = character, and Card Discretionary Block Data is considered the data after the = character.".
- Quote the text exactly as it appears on the page.
- Cite the Chapter 13 page of the element and quote its ATL105 text word for word.

### Why it matters

- The test case quotes "Card Discretionary Block Data: AN max 51" for p.371. Not word-for-word: all its words are on the cited page, but not in this form.
- The spec_basis entry quotes "maximal" with page = null, so it cannot be traced to ATL105. The text is a summary of the element's attributes, not an ATL105 sentence.

**BA explanation:** "Some quotes the generator wrote into the test cases cite the wrong page, give no page, or are not ATL105 text. They do not change the request, but a reviewer following the citation will not find the rule."

### Acceptance criteria

- Every spec_basis quote is ATL105 text, word for word, on the cited page and about this transaction.

**Specification reference (ATL105, word for word):**

- Element 12 Card Discretionary Block Data (Chapter 13), PDF p.371 (printed 13-31): "Account Number is considered the data before the = character, and Card Discretionary Block Data is considered the data after the = character." ([ATL105 text line 21712](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L21712))
- Element 78 Prompt Code (Chapter 13), PDF p.400 (printed 13-60): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." ([ATL105 text line 23036](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L23036))
- Element 102 Terminal Identifier (Chapter 13), PDF p.417 (printed 13-77): "The Terminal Identifier must be assigned by and set up at BUYPASS." ([ATL105 text line 23795](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L23795))

<a id="not-defects"></a>

## Not defects (shown so they are not raised again)

One row per kind of finding with its first example; each test case section below lists its own.

| Kind | Finding (first example) | Test cases | Actual | Where | Why it is correct |
|---|---|---|---|---|---|
| Intended violation of a negative test (correct) | Card Discretionary Block Data is not valid | [TC-009749](#tc-009749) | `AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA` | [TD-TC-009749.json line 15](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009749.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `A value that meets: AN, variable length 51.`). |
| Intended violation of a negative test (correct) | Segment Length is not valid | [TC-009805](#tc-009805) | `140` | [TD-TC-009805.json line 7](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009805.json#L7) → `Standard Message Data Segment → SegmentLength` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `139`). |
| Intended violation of a negative test (correct) | Segment 105 length is counted with the wrong separators and label width | [TC-009884](#tc-009884), [TC-009890](#tc-009890), [TC-009895](#tc-009895) | `089` | [TD-TC-009884.json line 7](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009884.json#L7) → `Totals Data Segment → SegmentLength` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `088`). |
| Intended violation of a negative test (correct) | Card Label (Element 13) is not 4 characters | [TC-009884](#tc-009884) | `'AAAAA'` | [TD-TC-009884.json line 20](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009884.json#L20) → `Totals Data Segment → CardLabel` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `'AAAAA' (AAAAA followed by -1 spaces)`). |
| Intended violation of a negative test (correct) | Card Label (Totals) is not valid | [TC-009884](#tc-009884) | `AAAAA` | [TD-TC-009884.json line 20](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009884.json#L20) → `Totals Data Segment → CardLabel` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.`). |
| Intended violation of a negative test (correct) | Card Type Total Count (Totals) is not valid | [TC-009890](#tc-009890) | `000000` | [TD-TC-009890.json line 20](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009890.json#L20) → `Totals Data Segment → CardTypeTotalCount` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `A value that meets: 5 digits, 00001-99999.`). |
| Intended violation of a negative test (correct) | Prompt Code is not valid | [TC-009743](#tc-009743) | `AAAAA` | [TD-TC-009743.json line 10](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009743.json#L10) → `Standard Message Data Segment → PromptCode` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `A value that meets: Transaction Type 'A' = Account Verification; Card Type 'AAAA' = see Appendix E.`). |
| Intended violation of a negative test (correct) | Table 005 value is not valid | [TC-009969](#tc-009969) | `480` | [TD-TC-009969.json line 27](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009969.json#L27) → `Variable Information Data Segment → VariableInformationSection[3]` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `A valid code.`). |
| Intended violation of a negative test (correct) | Variable Information Indicator 'AAAA' is not an ATL105 table ID | [TC-009969](#tc-009969) | `AAAA` | [TD-TC-009969.json line 27](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009969.json#L27) → `Variable Information Data Segment → VariableInformationSection[0]` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `A valid table ID.`). |
| Intended violation of a negative test (correct) | Terminal Identifier is not valid | [TC-009739](#tc-009739) | `AAAAAAAAAAAAAAAAAAAAAAA` | [TD-TC-009739.json line 9](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009739.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `A value that meets: Device Type 'AA' + State Code 'AA' (not in Appendix D) + Merchant Number and Device Number 'AAAAAAAAAAAAAAAAAAA'.`). |

<a id="test-data"></a>

## Test data - actual and expected, per test case

For each test case: its findings (actual value, where it is, what it should be), the test data as delivered (click to expand) and the expected test data - the same file with every change; each changed line ends with a `//` comment naming the defect id. Values in `<...>` must come from the client, BUYPASS or the previous response.

<a id="tc-009749"></a>

### TC-009749 (BRDE_TS1_TC17) - Card Discretionary Block Data one byte over its documented maximum length (51)

**Test name:** Standard Message Data Segment: Card Discretionary Block Data one byte over its documented maximum length (51). **What the test does:** step 1 sends `0020` (POS Purchase/Capture), expected Response Code `1`.

**Status:** `needs_client_input` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 17](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L17) · **Every field against ATL105:** [Result_MD_Folder/TC-009749.md](Result_MD_Folder/TC-009749.md) · **Step-by-step guide:** [TC-009749-Manual-Validation.md](Manual%20Validation/TC-009749-Manual-Validation.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Account Number is not valid | Test data defect | `TOTALS REQUEST` | [TD-TC-009749.json line 14](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009749.json#L14) → `Standard Message Data Segment → AccountNumber` | A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule). |
| Q-03 | The quote cited for p.371 is not word-for-word in ATL105 | Citation issue | `spec_basis[0]` = `p.371: "Card Discretionary Block Data: AN max 51"` | test case record [test_cases.jsonl line 17](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L17) → `spec_basis[0]` | Quote the text exactly as it appears: "Account Number is considered the data before the = character, and Card Discretionary Block Data is considered the data after the = character.". |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-009749.json line 51](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009749.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=9BDD6CCFC3C2EE60, 9F36=1AD3, 9F37=F57376F6, 95=8000008000` | [TD-TC-009749.json line 54](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009749.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-009749.json line 9](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009749.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| N-01 | Card Discretionary Block Data is not valid | Intended violation of a negative test (correct) | `AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA` | [TD-TC-009749.json line 15](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009749.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `A value that meets: AN, variable length 51.`). |

<details><summary>Test data - actual, step 1: TD-TC-009749.json (click to expand)</summary>

```json
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "118",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "020"
      },
      "AccountNumber": "TOTALS REQUEST",
      "CardDiscretionaryBlockData": "AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "097491",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601209C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26089BDD6CCFC3C2EE609F2701809F3303E0F0C89F34035E03029F3501229F36021AD39F3704F57376F69F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-009749.json (changed lines end with //)</summary>

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "118",  // I-01: recalculate: 105 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "020"
      },
      "AccountNumber": "TOTALS REQUEST",  // D-09: A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule).
      "CardDiscretionaryBlockData": "AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA",  // N-01: different from step None ('A value that meets: AN, variable length 51.') on purpose - the rule this negative test breaks; keep
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "097491",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601209C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26089BDD6CCFC3C2EE609F2701809F3303E0F0C89F34035E03029F3501229F36021AD39F3704F57376F69F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<a id="tc-009805"></a>

### TC-009805 (BRDE_TS1_TC93) - Segment 100 Segment Length one more than its rendered bytes

**Test name:** Standard Message Data Segment: Segment Length one more than its rendered bytes. **What the test does:** step 1 sends `0020` (POS Purchase/Capture), expected Response Code `1`.

**Status:** `needs_client_input` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 73](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L73) · **Every field against ATL105:** [Result_MD_Folder/TC-009805.md](Result_MD_Folder/TC-009805.md) · **Step-by-step guide:** [TC-009805-Manual-Validation.md](Manual%20Validation/TC-009805-Manual-Validation.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Approval Number is not valid | Test data defect | `0CI2N6` | [TD-TC-009805.json line 23](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009805.json#L23) → `Standard Message Data Segment → ApprovalNumber` | A value that meets: Not sent on a purchase. |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-009805.json line 51](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009805.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=6F1D5B4CA7CC2180, 9F36=9DED, 9F37=BC8BBA14, 95=8000008000` | [TD-TC-009805.json line 54](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009805.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-009805.json line 9](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009805.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data | Awaiting client input / run-time value | `159B7473F748D976BBDA563A04B1182C240B` | [TD-TC-009805.json line 16](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009805.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| N-01 | Segment Length is not valid | Intended violation of a negative test (correct) | `140` | [TD-TC-009805.json line 7](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009805.json#L7) → `Standard Message Data Segment → SegmentLength` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `139`). |

<details><summary>Test data - actual, step 1: TD-TC-009805.json (click to expand)</summary>

```json
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "140",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "020"
      },
      "AccountNumber": "5147295465216009",
      "CardDiscretionaryBlockData": "310920107515544",
      "EncryptedPINBlockData": "159B7473F748D976BBDA563A04B1182C240B",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "098051",
      "ApprovalNumber": "0CI2N6",
      "LocalDateandLocalTime": "0615251430",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601029C01099F02060000000015039F03060000000000019F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26086F1D5B4CA7CC21809F2701809F3303E0F0C89F34035E03029F3501229F36029DED9F3704BC8BBA149F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-009805.json (changed lines end with //)</summary>

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "140",  // N-01: different from step None ('139') on purpose - the rule this negative test breaks; keep; I-01: recalculate: 126 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "020"
      },
      "AccountNumber": "5147295465216009",
      "CardDiscretionaryBlockData": "310920107515544",
      "EncryptedPINBlockData": "159B7473F748D976BBDA563A04B1182C240B",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "098051",
      "ApprovalNumber": "0CI2N6",  // D-09: A value that meets: Not sent on a purchase.
      "LocalDateandLocalTime": "0615251430",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601029C01099F02060000000015039F03060000000000019F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26086F1D5B4CA7CC21809F2701809F3303E0F0C89F34035E03029F3501229F36029DED9F3704BC8BBA149F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<a id="tc-009884"></a>

### TC-009884 (BRDE_TS6_TC15) - Card Label one byte over its documented maximum length (4)

**Test name:** Totals Data Segment: Card Label one byte over its documented maximum length (4). **What the test does:** step 1 sends `` (?), expected Response Code `1`.

**Status:** `needs_client_input` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 152](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L152) · **Every field against ATL105:** [Result_MD_Folder/TC-009884.md](Result_MD_Folder/TC-009884.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Card Type Total Count (Totals) is not valid | Test data defect | `` | [TD-TC-009884.json line 5](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009884.json#L5) → `Totals Data Segment → CardTypeTotalCount` | A value that meets: Required. |
| D-09 | Card Type Total Amount (Totals) is not valid | Test data defect | `` | [TD-TC-009884.json line 5](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009884.json#L5) → `Totals Data Segment → CardTypeTotalAmount` | A value that meets: Required. |
| Q-03 | The quote cited for p.372 is not word-for-word in ATL105 | Citation issue | `spec_basis[0]` = `p.372: "Card Label: AN max 4"` | test case record [test_cases.jsonl line 152](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L152) → `spec_basis[0]` | Quote the text exactly as it appears on the page. |
| I-05 | The device version fields of the Totals Request are generated values | Awaiting client input / run-time value | `4C7QT1BE, 6XSCQHWT, W6T6RW0B` | [TD-TC-009884.json line 5](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009884.json#L5) → `Totals Data Segment` | Use the versions of the certified device that runs the test. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` |  → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| N-01 | Segment 105 length is counted with the wrong separators and label width | Intended violation of a negative test (correct) | `089` | [TD-TC-009884.json line 7](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009884.json#L7) → `Totals Data Segment → SegmentLength` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `088`). |
| N-01 | Card Label (Element 13) is not 4 characters | Intended violation of a negative test (correct) | `'AAAAA'` | [TD-TC-009884.json line 20](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009884.json#L20) → `Totals Data Segment → CardLabel` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `'AAAAA' (AAAAA followed by -1 spaces)`). |
| N-01 | Card Label (Totals) is not valid | Intended violation of a negative test (correct) | `AAAAA` | [TD-TC-009884.json line 20](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009884.json#L20) → `Totals Data Segment → CardLabel` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.`). |

<details><summary>Test data - actual, step 1: TD-TC-009884.json (click to expand)</summary>

```json
{
  "Totals Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "01",
    "Totals Data Segment": {
      "SegmentType": "105",
      "SegmentLength": "089",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": "990",
      "EmployeeNumber": "",
      "Password": "",
      "TotalsDate": "111111",
      "HardwareVersion": "4C7QT1BE",
      "SoftwareVersion": "6XSCQHWT",
      "FirmwareVersion": "W6T6RW0B",
      "SequenceNumber": "098841",
      "CurrencyCode": "840",
      "GrandTotal": "00000000",
      "CardLabel": "AAAAA"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-009884.json (changed lines end with //)</summary>

```jsonc
{
  "Totals Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "01",
    "Totals Data Segment": {  // I-05: Use the versions of the certified device that runs the test.
      "SegmentType": "105",
      "SegmentLength": "089",  // N-01: different from step None ('088') on purpose - the rule this negative test breaks; keep
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": "990",
      "EmployeeNumber": "",
      "Password": "",
      "TotalsDate": "111111",
      "HardwareVersion": "4C7QT1BE",
      "SoftwareVersion": "6XSCQHWT",
      "FirmwareVersion": "W6T6RW0B",
      "SequenceNumber": "098841",
      "CurrencyCode": "840",
      "GrandTotal": "00000000",
      "CardLabel": "AAAAA"  // N-01: different from step None (''AAAAA' (AAAAA followed by -1 spaces)') on purpose - the rule this negative test breaks; keep; N-01: different from step None ('A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.') on purpose - the rule this negative test breaks; keep
    }
  }
}
```

</details>

<a id="tc-009890"></a>

### TC-009890 (BRDE_TS6_TC17) - Card Type Total Count one byte over its documented maximum length (5)

**Test name:** Totals Data Segment: Card Type Total Count one byte over its documented maximum length (5). **What the test does:** step 1 sends `` (?), expected Response Code `1`.

**Status:** `needs_client_input` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 158](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L158) · **Every field against ATL105:** [Result_MD_Folder/TC-009890.md](Result_MD_Folder/TC-009890.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Card Label (Totals) is not valid | Test data defect | `` | [TD-TC-009890.json line 5](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009890.json#L5) → `Totals Data Segment → CardLabel` | A value that meets: Required. |
| D-09 | Card Type Total Amount (Totals) is not valid | Test data defect | `` | [TD-TC-009890.json line 5](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009890.json#L5) → `Totals Data Segment → CardTypeTotalAmount` | A value that meets: Required. |
| Q-03 | The quote cited for p.375 is not word-for-word in ATL105 | Citation issue | `spec_basis[0]` = `p.375: "Card Type Total Count: N max 5"` | test case record [test_cases.jsonl line 158](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L158) → `spec_basis[0]` | Quote the text exactly as it appears on the page. |
| I-05 | The device version fields of the Totals Request are generated values | Awaiting client input / run-time value | `4C7QT1BE, 6XSCQHWT, W6T6RW0B` | [TD-TC-009890.json line 5](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009890.json#L5) → `Totals Data Segment` | Use the versions of the certified device that runs the test. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` |  → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| N-01 | Segment 105 length is counted with the wrong separators and label width | Intended violation of a negative test (correct) | `090` | [TD-TC-009890.json line 7](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009890.json#L7) → `Totals Data Segment → SegmentLength` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `084`). |
| N-01 | Card Type Total Count (Totals) is not valid | Intended violation of a negative test (correct) | `000000` | [TD-TC-009890.json line 20](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009890.json#L20) → `Totals Data Segment → CardTypeTotalCount` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `A value that meets: 5 digits, 00001-99999.`). |

<details><summary>Test data - actual, step 1: TD-TC-009890.json (click to expand)</summary>

```json
{
  "Totals Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "01",
    "Totals Data Segment": {
      "SegmentType": "105",
      "SegmentLength": "090",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": "990",
      "EmployeeNumber": "",
      "Password": "",
      "TotalsDate": "111111",
      "HardwareVersion": "4C7QT1BE",
      "SoftwareVersion": "6XSCQHWT",
      "FirmwareVersion": "W6T6RW0B",
      "SequenceNumber": "098901",
      "CurrencyCode": "840",
      "GrandTotal": "00000000",
      "CardTypeTotalCount": "000000"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-009890.json (changed lines end with //)</summary>

```jsonc
{
  "Totals Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "01",
    "Totals Data Segment": {  // I-05: Use the versions of the certified device that runs the test.
      "SegmentType": "105",
      "SegmentLength": "090",  // N-01: different from step None ('084') on purpose - the rule this negative test breaks; keep
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": "990",
      "EmployeeNumber": "",
      "Password": "",
      "TotalsDate": "111111",
      "HardwareVersion": "4C7QT1BE",
      "SoftwareVersion": "6XSCQHWT",
      "FirmwareVersion": "W6T6RW0B",
      "SequenceNumber": "098901",
      "CurrencyCode": "840",
      "GrandTotal": "00000000",
      "CardTypeTotalCount": "000000"  // N-01: different from step None ('A value that meets: 5 digits, 00001-99999.') on purpose - the rule this negative test breaks; keep
    }
  }
}
```

</details>

<a id="tc-009743"></a>

### TC-009743 (BRDE_TS1_TC25) - Prompt Code one byte over its documented maximum length (4)

**Test name:** Standard Message Data Segment: Prompt Code one byte over its documented maximum length (4). **What the test does:** step 1 sends `AAAAA` (Account Verification), expected Response Code `1`.

**Status:** `needs_client_input` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 11](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L11) · **Every field against ATL105:** [Result_MD_Folder/TC-009743.md](Result_MD_Folder/TC-009743.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-13 | Card Discretionary Block Data is not valid | Test data defect | `1029` | [TD-TC-009743.json line 12](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009743.json#L12) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `CardDiscretionaryBlockData` = the card's Track 2 data after the '=' (expiry YYMM + 3-digit service code + discretionary data) from the client's test card - or a keyed entry mode if only the expiry is known. |
| Q-03 | The quote cited for p.400 is not word-for-word in ATL105 | Citation issue | `spec_basis[0]` = `p.400: "Prompt Code: AN max 4"` | test case record [test_cases.jsonl line 11](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L11) → `spec_basis[0]` | Quote the text exactly as it appears: "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters).". |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-009743.json line 48](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009743.json#L48) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=51852C6869DB235B, 9F36=F4BC, 9F37=DB45900C, 95=8000008000` | [TD-TC-009743.json line 51](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009743.json#L51) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-009743.json line 9](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009743.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5151415036705883` | [TD-TC-009743.json line 11](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009743.json#L11) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| N-01 | Prompt Code is not valid | Intended violation of a negative test (correct) | `AAAAA` | [TD-TC-009743.json line 10](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009743.json#L10) → `Standard Message Data Segment → PromptCode` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `A value that meets: Transaction Type 'A' = Account Verification; Card Type 'AAAA' = see Appendix E.`). |

<details><summary>Test data - actual, step 1: TD-TC-009743.json (click to expand)</summary>

```json
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "073",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": "AAAAA",
      "AccountNumber": "5151415036705883",
      "CardDiscretionaryBlockData": "1029",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "097431",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601259C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260851852C6869DB235B9F2701809F3303E0F0C89F34035E03029F3501229F3602F4BC9F3704DB45900C9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-009743.json (changed lines end with //)</summary>

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "073",  // D-13/I-01: recalculate: 056 + length of the track data + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": "AAAAA",  // N-01: different from step None ('A value that meets: Transaction Type 'A' = Account Verification; Card Type 'AAAA' = see Appendix E.') on purpose - the rule this negative test breaks; keep
      "AccountNumber": "5151415036705883",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "<Track 2 data after '=': 2910 + service code + discretionary data>",  // D-13: the card was read (Table 005) - send the track data after the '=': expiry 2910 (YYMM), service code, discretionary data - from the client's test card
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "097431",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601259C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260851852C6869DB235B9F2701809F3303E0F0C89F34035E03029F3501229F3602F4BC9F3704DB45900C9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<a id="tc-009969"></a>

### TC-009969 (BRDE_TS10_TC1) - Variable Information Indicator one byte over its documented maximum length (3)

**Test name:** Variable Information Data Segment: Variable Information Indicator one byte over its documented maximum length (3). **What the test does:** step 1 sends `0020` (POS Purchase/Capture), expected Response Code `1`.

**Status:** `needs_client_input` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 237](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L237) · **Every field against ATL105:** [Result_MD_Folder/TC-009969.md](Result_MD_Folder/TC-009969.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-13 | Card Discretionary Block Data is not valid | Test data defect | `0331` | [TD-TC-009969.json line 15](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009969.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `CardDiscretionaryBlockData` = the card's Track 2 data after the '=' (expiry YYMM + 3-digit service code + discretionary data) from the client's test card - or a keyed entry mode if only the expiry is known. |
| Q-03 | The quote cited for p.422 is not word-for-word in ATL105 | Citation issue | `spec_basis[0]` = `p.422: "Variable Information Indicator: AN max 3"` | test case record [test_cases.jsonl line 237](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L237) → `spec_basis[0]` | Quote the text exactly as it appears on the page. |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-009969.json line 56](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009969.json#L56) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=981248349FA4D156, 9F36=4790, 9F37=C9A0D978, 95=8000008000` | [TD-TC-009969.json line 59](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009969.json#L59) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-009969.json line 9](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009969.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| N-01 | Table 005 value is not valid | Intended violation of a negative test (correct) | `480` | [TD-TC-009969.json line 27](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009969.json#L27) → `Variable Information Data Segment → VariableInformationSection[3]` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `A valid code.`). |
| N-01 | Variable Information Indicator 'AAAA' is not an ATL105 table ID | Intended violation of a negative test (correct) | `AAAA` | [TD-TC-009969.json line 27](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009969.json#L27) → `Variable Information Data Segment → VariableInformationSection[0]` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `A valid table ID.`). |

<details><summary>Test data - actual, step 1: TD-TC-009969.json (click to expand)</summary>

```json
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "072",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "020"
      },
      "AccountNumber": "5179380097997563",
      "CardDiscretionaryBlockData": "0331",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "099691",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "052",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "AAAA",
          "VariableInformationLength": "003",
          "VariableInformation": "000"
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
        },
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "480"
        }
      ]
    },
    "EMV Request Data Segment": {
      "SegmentType": "130",
      "SegmentLength": "0204",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "001",
      "EMVChipDataLength": "147",
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601229C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608981248349FA4D1569F2701809F3303E0F0C89F34035E03029F3501229F360247909F3704C9A0D9789F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-009969.json (changed lines end with //)</summary>

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "072",  // D-13/I-01: recalculate: 055 + length of the track data + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "020"
      },
      "AccountNumber": "5179380097997563",
      "CardDiscretionaryBlockData": "<Track 2 data after '=': 3103 + service code + discretionary data>",  // D-13: the card was read (Table 005) - send the track data after the '=': expiry 3103 (YYMM), service code, discretionary data - from the client's test card
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "099691",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "052",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "AAAA",
          "VariableInformationLength": "003",
          "VariableInformation": "000"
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
        },
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "480"
        }
      ]
    },
    "EMV Request Data Segment": {
      "SegmentType": "130",
      "SegmentLength": "0204",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "001",
      "EMVChipDataLength": "147",
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601229C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608981248349FA4D1569F2701809F3303E0F0C89F34035E03029F3501229F360247909F3704C9A0D9789F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<a id="tc-009735"></a>

### TC-009735 (BRDE_TS1_TC7) - Information Byte exactly at its documented maximum length (1 bytes) is accepted

**Test name:** Standard Message Data Segment: Information Byte exactly at its documented maximum length (1 bytes) is accepted. **What the test does:** step 1 sends `0020` (POS Purchase/Capture), expected Response Code `0`.

**Status:** `needs_client_input` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 3](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L3) · **Every field against ATL105:** [Result_MD_Folder/TC-009735.md](Result_MD_Folder/TC-009735.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-15 | Information Byte is not valid | Test data defect | `A` | [TD-TC-009735.json line 8](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009735.json#L8) → `Standard Message Data Segment → InformationByte` | A value that meets: 1 character: 'A' = not a valid code. |
| Q-03 | The quote cited for p.386 is not word-for-word in ATL105 | Citation issue | `spec_basis[0]` = `p.386: "Information Byte: AN max 1"` | test case record [test_cases.jsonl line 3](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L3) → `spec_basis[0]` | Quote the text exactly as it appears on the page. |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-009735.json line 51](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009735.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=10E40F248A144726, 9F36=474D, 9F37=32180A66, 95=8000008000` | [TD-TC-009735.json line 54](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009735.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-009735.json line 9](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009735.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |

<details><summary>Test data - actual, step 1: TD-TC-009735.json (click to expand)</summary>

```json
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "083",
      "InformationByte": "A",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "020"
      },
      "AccountNumber": "5191233100426753",
      "CardDiscretionaryBlockData": "290320120264017",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "097351",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601199C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260810E40F248A1447269F2701809F3303E0F0C89F34035E03029F3501229F3602474D9F370432180A669F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-009735.json (changed lines end with //)</summary>

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "083",  // I-01: recalculate: 070 + length of the real Terminal Identifier
      "InformationByte": "A",  // D-15: A value that meets: 1 character: 'A' = not a valid code.
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "020"
      },
      "AccountNumber": "5191233100426753",
      "CardDiscretionaryBlockData": "290320120264017",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "097351",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601199C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260810E40F248A1447269F2701809F3303E0F0C89F34035E03029F3501229F3602474D9F370432180A669F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<a id="tc-009740"></a>

### TC-009740 (BRDE_TS1_TC14) - Terminal Identifier exactly at its documented maximum length (22 bytes) is accepted

**Test name:** Standard Message Data Segment: Terminal Identifier exactly at its documented maximum length (22 bytes) is accepted. **What the test does:** step 1 sends `0020` (POS Purchase/Capture), expected Response Code `0`.

**Status:** `needs_client_input` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 8](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L8) · **Every field against ATL105:** [Result_MD_Folder/TC-009740.md](Result_MD_Folder/TC-009740.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-15 | Terminal Identifier is not at its documented maximum length | Test data defect | `JX41894821001` | [TD-TC-009740.json line 9](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009740.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | A valid Terminal Identifier of exactly 22 characters, or drop the test if no such value can be approved. |
| Q-03 | The quote cited for p.417 is not word-for-word in ATL105 | Citation issue | `spec_basis[0]` = `p.417: "Terminal Identifier: AN max 22"` | test case record [test_cases.jsonl line 8](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L8) → `spec_basis[0]` | Quote the text exactly as it appears: "The Terminal Identifier must be assigned by and set up at BUYPASS.". |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-009740.json line 51](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009740.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=077BCB0AACD5A10C, 9F36=1A07, 9F37=291CF6D3, 95=8000008000` | [TD-TC-009740.json line 54](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009740.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-009740.json line 9](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009740.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |

<details><summary>Test data - actual, step 1: TD-TC-009740.json (click to expand)</summary>

```json
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "083",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "020"
      },
      "AccountNumber": "5146671598291674",
      "CardDiscretionaryBlockData": "300120126202517",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "097401",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601159C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608077BCB0AACD5A10C9F2701809F3303E0F0C89F34035E03029F3501229F36021A079F3704291CF6D39F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-009740.json (changed lines end with //)</summary>

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "083",  // I-01: recalculate: 070 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal; D-15: A valid Terminal Identifier of exactly 22 characters, or drop the test if no such value can be approved.
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "020"
      },
      "AccountNumber": "5146671598291674",
      "CardDiscretionaryBlockData": "300120126202517",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "097401",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601159C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608077BCB0AACD5A10C9F2701809F3303E0F0C89F34035E03029F3501229F36021A079F3704291CF6D39F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<a id="tc-009765"></a>

### TC-009765 (BRDE_TS1_TC74) - Fuel Purchase Amount exactly at its documented range minimum (1-99999999) is accepted

**Test name:** Standard Message Data Segment: Fuel Purchase Amount exactly at its documented range minimum (1-99999999) is accepted. **What the test does:** step 1 sends `0020` (POS Purchase/Capture), expected Response Code `0`.

**Status:** `needs_client_input` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 33](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L33) · **Every field against ATL105:** [Result_MD_Folder/TC-009765.md](Result_MD_Folder/TC-009765.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-15 | Fuel Purchase Amount is not valid | Test data defect | `00000001` | [TD-TC-009765.json line 18](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009765.json#L18) → `Standard Message Data Segment → FuelPurchaseAmount` | A value that meets: N, variable length 7 with two assumed decimals: '00000001' = $0.01. |
| D-02 | Conditional fields sent although their condition does not apply | Test data defect | Fuel Purchase Amount '00000001' at a general (non-petroleum) merchant | [TD-TC-009765.json line 18](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009765.json#L18) → `Standard Message Data Segment → FuelPurchaseAmount` | Send conditional fields only when their condition holds. |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-009765.json line 51](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009765.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=D2DA1E1BF0755E0D, 9F36=4A53, 9F37=197ABC64, 95=8000008000` | [TD-TC-009765.json line 54](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009765.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-009765.json line 9](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009765.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |

<details><summary>Test data - actual, step 1: TD-TC-009765.json (click to expand)</summary>

```json
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "091",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "020"
      },
      "AccountNumber": "5134170024635947",
      "CardDiscretionaryBlockData": "280420179414247",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "00000001",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "097651",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601249C01009F02060000000015019F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608D2DA1E1BF0755E0D9F2701809F3303E0F0C89F34035E03029F3501229F36024A539F3704197ABC649F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-009765.json (changed lines end with //)</summary>

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "091",  // I-01/D-02: recalculate: 070 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "020"
      },
      "AccountNumber": "5134170024635947",
      "CardDiscretionaryBlockData": "280420179414247",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",  // D-15: A value that meets: N, variable length 7 with two assumed decimals: '00000001' = $0.01.; D-02: empty - fuel field at a non-petroleum merchant
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "097651",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601249C01009F02060000000015019F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608D2DA1E1BF0755E0D9F2701809F3303E0F0C89F34035E03029F3501229F36024A539F3704197ABC649F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<a id="tc-009771"></a>

### TC-009771 (BRDE_TS1_TC75) - Nonfuel Amount exactly at its documented range minimum (1-99999999) is accepted

**Test name:** Standard Message Data Segment: Nonfuel Amount exactly at its documented range minimum (1-99999999) is accepted. **What the test does:** step 1 sends `0020` (POS Purchase/Capture), expected Response Code `0`.

**Status:** `blocked_verification` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 39](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L39) · **Every field against ATL105:** [Result_MD_Folder/TC-009771.md](Result_MD_Folder/TC-009771.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-15 | Nonfuel Amount is not valid | Test data defect | `00000001` | [TD-TC-009771.json line 19](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009771.json#L19) → `Standard Message Data Segment → NonfuelAmount` | A value that meets: Digits only, at most 7 for MasterCard (8 only for Amex): '00000001' = $0.01. |
| D-15 | Test data does not meet the test case's own rule check LEG-NONFUEL-AMOUNT-MAX-LENGTH | Test data defect | `rule_checks LEG-NONFUEL-AMOUNT-MAX-LENGTH (step 1)` = `null` | test case record [test_cases.jsonl line 39](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L39) → `rule_checks LEG-NONFUEL-AMOUNT-MAX-LENGTH (step 1)` | Correct the test data (or the rule check) so that the assertion holds. |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-009771.json line 51](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009771.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=D32061BEEC05FFB2, 9F36=41D2, 9F37=2CFA7590, 95=8000008000` | [TD-TC-009771.json line 54](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009771.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-009771.json line 9](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009771.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |

<details><summary>Test data - actual, step 1: TD-TC-009771.json (click to expand)</summary>

```json
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "087",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "020"
      },
      "AccountNumber": "5114711194843284",
      "CardDiscretionaryBlockData": "290520187355603",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "00000001",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "097711",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601269C01009F02060000000000019F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608D32061BEEC05FFB29F2701809F3303E0F0C89F34035E03029F3501229F360241D29F37042CFA75909F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-009771.json (changed lines end with //)</summary>

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "087",  // I-01: recalculate: 074 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "020"
      },
      "AccountNumber": "5114711194843284",
      "CardDiscretionaryBlockData": "290520187355603",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "00000001",  // D-15: A value that meets: Digits only, at most 7 for MasterCard (8 only for Amex): '00000001' = $0.01.
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "097711",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601269C01009F02060000000000019F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608D32061BEEC05FFB29F2701809F3303E0F0C89F34035E03029F3501229F360241D29F37042CFA75909F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<a id="tc-010361"></a>

### TC-010361 (BRDE_TS30_TC1) - Maximal field-inclusion profile request is accepted

**Test name:** Financial Transaction Request – Message structure: Maximal field-inclusion profile request is accepted. **What the test does:** step 1 sends `0020` (POS Purchase/Capture), expected Response Code `0`.

**Status:** `needs_client_input` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 628](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L628) · **Every field against ATL105:** [Result_MD_Folder/TC-010361.md](Result_MD_Folder/TC-010361.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-02 | Conditional fields sent although their condition does not apply | Test data defect | Local Date and Local Time '0615251430' (Element 49 identifies the date/time of a preauthorized transaction; this step is not one); Pump/Lane Number '1' at a general (non-petroleum) merchant; Fuel Purchase Amount '1' at a general (non-petroleum) merchant | [TD-TC-010361.json line 24](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-010361.json#L24), [TD-TC-010361.json line 17](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-010361.json#L17), [TD-TC-010361.json line 18](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-010361.json#L18) → `Standard Message Data Segment → LocalDateandLocalTime, PumpLaneNumber, FuelPurchaseAmount` | Send conditional fields only when their condition holds. |
| Q-01 | The citation of the rule gives no ATL105 page | Citation issue | `spec_basis[0]` = `p.None: "maximal"` | test case record [test_cases.jsonl line 628](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L628) → `spec_basis[0]` | Cite the Chapter 13 page of the element and quote its ATL105 text word for word. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-010361.json line 9](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-010361.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data | Awaiting client input / run-time value | `E5621433217C49D58F0F6BADD5BA43E85899` | [TD-TC-010361.json line 16](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-010361.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |

<details><summary>Test data - actual, step 1: TD-TC-010361.json (click to expand)</summary>

```json
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "133",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "020"
      },
      "AccountNumber": "5168232454390762",
      "CardDiscretionaryBlockData": "320420174256613",
      "EncryptedPINBlockData": "E5621433217C49D58F0F6BADD5BA43E85899",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "103611",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "026",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "911"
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

<details open><summary>Test data - expected, step 1: TD-TC-010361.json (changed lines end with //)</summary>

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "133",  // I-01/D-02: recalculate: 108 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "020"
      },
      "AccountNumber": "5168232454390762",
      "CardDiscretionaryBlockData": "320420174256613",
      "EncryptedPINBlockData": "E5621433217C49D58F0F6BADD5BA43E85899",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "PumpLaneNumber": "",  // D-02: empty - fuel field at a non-petroleum merchant
      "FuelPurchaseAmount": "",  // D-02: empty - fuel field at a non-petroleum merchant
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "103611",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",  // D-02: empty - Element 49 is for a preauthorized transaction; this request is not one
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "026",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "911"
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

<a id="tc-009739"></a>

### TC-009739 (BRDE_TS1_TC29) - Terminal Identifier one byte over its documented maximum length (22)

**Test name:** Standard Message Data Segment: Terminal Identifier one byte over its documented maximum length (22). **What the test does:** step 1 sends `0020` (POS Purchase/Capture), expected Response Code `1`.

**Status:** `ready` · **AI result:** BLOCKED - Only after the client / run-time values are filled in · **Test case record:** [test_cases.jsonl line 7](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L7) · **Every field against ATL105:** [Result_MD_Folder/TC-009739.md](Result_MD_Folder/TC-009739.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| C-03 | Marked 'ready' although the terminal is a placeholder | Test case issue to correct | `status` = `ready` | test case record [test_cases.jsonl line 7](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L7) → `status` | `status` = `requires_review` (not `ready`) until the real Terminal Identifier is supplied. |
| Q-03 | The quote cited for p.417 is not word-for-word in ATL105 | Citation issue | `spec_basis[0]` = `p.417: "Terminal Identifier: AN max 22"` | test case record [test_cases.jsonl line 7](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L7) → `spec_basis[0]` | Quote the text exactly as it appears: "The Terminal Identifier must be assigned by and set up at BUYPASS.". |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-009739.json line 51](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009739.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=42B3EFDEDF06EDD1, 9F36=4BB2, 9F37=EA771E6A, 95=8000008000` | [TD-TC-009739.json line 54](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009739.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `AAAAAAAAAAAAAAAAAAAAAAA` | [TD-TC-009739.json line 9](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009739.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 23 (this placeholder) plus the length of the real Terminal Identifier. |
| C-07 | The 'different terminal' is a generated value not set up at BUYPASS | To confirm with BUYPASS / SME | `AAAAAAAAAAAAAAAAAAAAAAA` | [TD-TC-009739.json line 9](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009739.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Use a second real terminal of the same merchant. |
| N-01 | Terminal Identifier is not valid | Intended violation of a negative test (correct) | `AAAAAAAAAAAAAAAAAAAAAAA` | [TD-TC-009739.json line 9](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009739.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `A value that meets: Device Type 'AA' + State Code 'AA' (not in Appendix D) + Merchant Number and Device Number 'AAAAAAAAAAAAAAAAAAA'.`). |

<details><summary>Test data - actual, step 1: TD-TC-009739.json (click to expand)</summary>

```json
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "093",
      "InformationByte": "0",
      "TerminalIdentifier": "AAAAAAAAAAAAAAAAAAAAAAA",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "020"
      },
      "AccountNumber": "5108703576384621",
      "CardDiscretionaryBlockData": "310220179863896",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "097391",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601179C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260842B3EFDEDF06EDD19F2701809F3303E0F0C89F34035E03029F3501229F36024BB29F3704EA771E6A9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-009739.json (changed lines end with //)</summary>

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "093",  // I-01/C-07: recalculate: 070 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<second Terminal Identifier of the same merchant, assigned by BUYPASS>",  // N-01: different from step None ('A value that meets: Device Type 'AA' + State Code 'AA' (not in Appendix D) + Merchant Number and Device Number 'AAAAAAAAAAAAAAAAAAA'.') on purpose - the rule this negative test breaks; keep; I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal; C-07: a second real terminal of the same merchant (still different from step None)
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "020"
      },
      "AccountNumber": "5108703576384621",
      "CardDiscretionaryBlockData": "310220179863896",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "097391",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601179C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260842B3EFDEDF06EDD19F2701809F3303E0F0C89F34035E03029F3501229F36024BB29F3704EA771E6A9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<a id="tc-009828"></a>

### TC-009828 (BRDE_TS6_TC9) - Information Byte exactly at its documented maximum length (1 bytes) is accepted

**Test name:** Totals Data Segment: Information Byte exactly at its documented maximum length (1 bytes) is accepted. **What the test does:** step 1 sends `` (?), expected Response Code 5/6/B/D/N/W.

**Status:** `needs_client_input` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 96](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L96) · **Every field against ATL105:** [Result_MD_Folder/TC-009828.md](Result_MD_Folder/TC-009828.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-15 | Information Byte (Totals) is not valid | Test data defect | `A` | [TD-TC-009828.json line 8](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009828.json#L8) → `Totals Data Segment → InformationByte` | A value that meets: 'A' = not valid. |
| C-04 | The test case accepts several Response Codes instead of one | Test case issue to correct | `expected_response.response_code (step 1)` = `null` | test case record [test_cases.jsonl line 96](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L96) → `expected_response.response_code (step 1)` | State the one expected Response Code for this transaction type (from BUYPASS or a reference run). |
| Q-03 | The quote cited for p.386 is not word-for-word in ATL105 | Citation issue | `spec_basis[0]` = `p.386: "Information Byte: AN max 1"` | test case record [test_cases.jsonl line 96](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L96) → `spec_basis[0]` | Quote the text exactly as it appears on the page. |
| I-05 | The device version fields of the Totals Request are generated values | Awaiting client input / run-time value | `4C7QT1BE, 6XSCQHWT, W6T6RW0B` | [TD-TC-009828.json line 5](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009828.json#L5) → `Totals Data Segment` | Use the versions of the certified device that runs the test. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` |  → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |

<details><summary>Test data - actual, step 1: TD-TC-009828.json (click to expand)</summary>

```json
{
  "Totals Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "01",
    "Totals Data Segment": {
      "SegmentType": "105",
      "SegmentLength": "084",
      "InformationByte": "A",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": "990",
      "EmployeeNumber": "",
      "Password": "",
      "TotalsDate": "111111",
      "HardwareVersion": "4C7QT1BE",
      "SoftwareVersion": "6XSCQHWT",
      "FirmwareVersion": "W6T6RW0B",
      "SequenceNumber": "098281",
      "CurrencyCode": "840",
      "GrandTotal": "00000000"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-009828.json (changed lines end with //)</summary>

```jsonc
{
  "Totals Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "01",
    "Totals Data Segment": {  // I-05: Use the versions of the certified device that runs the test.
      "SegmentType": "105",
      "SegmentLength": "084",
      "InformationByte": "A",  // D-15: A value that meets: 'A' = not valid.
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": "990",
      "EmployeeNumber": "",
      "Password": "",
      "TotalsDate": "111111",
      "HardwareVersion": "4C7QT1BE",
      "SoftwareVersion": "6XSCQHWT",
      "FirmwareVersion": "W6T6RW0B",
      "SequenceNumber": "098281",
      "CurrencyCode": "840",
      "GrandTotal": "00000000"
    }
  }
}
```

</details>

<a id="tc-009895"></a>

### TC-009895 (BRDE_TS6_TC77) - Card Type Total Count one below its documented range (00001-99999)

**Test name:** Totals Data Segment: Card Type Total Count one below its documented range (00001-99999). **What the test does:** step 1 sends `` (?), expected Response Code `1`.

**Status:** `needs_client_input` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 163](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L163) · **Every field against ATL105:** [Result_MD_Folder/TC-009895.md](Result_MD_Folder/TC-009895.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Card Label (Totals) is not valid | Test data defect | `` | [TD-TC-009895.json line 5](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009895.json#L5) → `Totals Data Segment → CardLabel` | A value that meets: Required. |
| D-09 | Card Type Total Amount (Totals) is not valid | Test data defect | `` | [TD-TC-009895.json line 5](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009895.json#L5) → `Totals Data Segment → CardTypeTotalAmount` | A value that meets: Required. |
| I-05 | The device version fields of the Totals Request are generated values | Awaiting client input / run-time value | `4C7QT1BE, 6XSCQHWT, W6T6RW0B` | [TD-TC-009895.json line 5](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009895.json#L5) → `Totals Data Segment` | Use the versions of the certified device that runs the test. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` |  → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| S-05 | The totals bucket is sent with a count of 00000 | To confirm with BUYPASS / SME | `00000` | [TD-TC-009895.json line 20](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009895.json#L20) → `Totals Data Segment → CardTypeTotalCount` | Confirm with BUYPASS whether a bucket with a net count of zero is omitted or sent. |
| N-01 | Segment 105 length is counted with the wrong separators and label width | Intended violation of a negative test (correct) | `089` | [TD-TC-009895.json line 7](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009895.json#L7) → `Totals Data Segment → SegmentLength` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `084`). |

<details><summary>Test data - actual, step 1: TD-TC-009895.json (click to expand)</summary>

```json
{
  "Totals Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "01",
    "Totals Data Segment": {
      "SegmentType": "105",
      "SegmentLength": "089",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": "990",
      "EmployeeNumber": "",
      "Password": "",
      "TotalsDate": "111111",
      "HardwareVersion": "4C7QT1BE",
      "SoftwareVersion": "6XSCQHWT",
      "FirmwareVersion": "W6T6RW0B",
      "SequenceNumber": "098951",
      "CurrencyCode": "840",
      "GrandTotal": "00000000",
      "CardTypeTotalCount": "00000"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-009895.json (changed lines end with //)</summary>

```jsonc
{
  "Totals Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "01",
    "Totals Data Segment": {  // I-05: Use the versions of the certified device that runs the test.
      "SegmentType": "105",
      "SegmentLength": "089",  // N-01: different from step None ('084') on purpose - the rule this negative test breaks; keep
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": "990",
      "EmployeeNumber": "",
      "Password": "",
      "TotalsDate": "111111",
      "HardwareVersion": "4C7QT1BE",
      "SoftwareVersion": "6XSCQHWT",
      "FirmwareVersion": "W6T6RW0B",
      "SequenceNumber": "098951",
      "CurrencyCode": "840",
      "GrandTotal": "00000000",
      "CardTypeTotalCount": "00000"  // S-05: Confirm with BUYPASS whether a bucket with a net count of zero is omitted or sent.
    }
  }
}
```

</details>

<a id="tc-010462"></a>

### TC-010462 (BRDE_TS34_TC7) - Required field Terminal Identifier omitted

**Test name:** TransArmor Key Load Request – Message structure: Required field Terminal Identifier omitted. **What the test does:** step 1 sends `` (?), expected Response Code `1`.

**Status:** `ready` · **AI result:** REVIEW - Yes, after the points to confirm are answered · **Test case record:** [test_cases.jsonl line 729](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L729) · **Every field against ATL105:** [Result_MD_Folder/TC-010462.md](Result_MD_Folder/TC-010462.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| Q-03 | The quote cited for p.417 is not word-for-word in ATL105 | Citation issue | `spec_basis[0]` = `p.417: "Terminal Identifier: AN max 22"` | test case record [test_cases.jsonl line 729](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L729) → `spec_basis[0]` | Quote the text exactly as it appears: "The Terminal Identifier must be assigned by and set up at BUYPASS.". |
| C-08 | Same request as TC-010010 (BRDE_TS13_TC23) | To confirm with BUYPASS / SME | `expected 1 vs 1` | TD-TC-010462.json vs TD-TC-010010.json | Check the difference on the device / in the response; optionally use another card. |
| SCOPE | TransArmor Key Load Request: not checked field by field | Not checked - request type outside the validator's trained ATL105 rules | `TransArmor Key Load Request` | TD-TC-010462.json | Check the request against its Chapter 11 layout by hand. |

<details><summary>Test data - actual, step 1: TD-TC-010462.json (click to expand)</summary>

```json
{
  "TransArmor Key Load Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "01",
    "TransArmor Load Data Segment": {
      "SegmentType": "116",
      "SegmentLength": "046",
      "SequenceNumber": "000001",
      "TerminalIdentifier": "",
      "LoadType": "K",
      "HardwareVersion": "G7S0Q4B2",
      "SoftwareVersion": "X06F44JP",
      "FirmwareVersion": "IL34ZCZ7",
      "KeyID": ""
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-010462.json (changed lines end with //)</summary>

```jsonc
{
  "TransArmor Key Load Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "01",
    "TransArmor Load Data Segment": {
      "SegmentType": "116",
      "SegmentLength": "046",
      "SequenceNumber": "000001",
      "TerminalIdentifier": "",
      "LoadType": "K",
      "HardwareVersion": "G7S0Q4B2",
      "SoftwareVersion": "X06F44JP",
      "FirmwareVersion": "IL34ZCZ7",
      "KeyID": ""
    }
  }
}
```

</details>

<a id="tc-009986"></a>

### TC-009986 (BRDE_TS10_TC30) - Variable Information Length one more than the length of Variable Information

**Test name:** Variable Information Data Segment: Variable Information Length one more than the length of Variable Information. **What the test does:** .

**Status:** `blocked_no_test_data` · **AI result:** BLOCKED - Only after the client / run-time values are filled in · **Test case record:** [test_cases.jsonl line 254](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L254) · **Every field against ATL105:** [Result_MD_Folder/TC-009986.md](Result_MD_Folder/TC-009986.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| I-08 | No test data was generated for this host test case | Awaiting client input / run-time value | `test_data_file` = `null` | test case record [test_cases.jsonl line 254](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L254) → `test_data_file` | Generate the test data once the missing input is available. |

<a id="tc-009987"></a>

### TC-009987 (BRDE_TS10_TC19) - Table 032 POS Additional Information Indicator - Initial/Credential on File Indicator (Sub Table 08): code 'X' outside its documented valid codes I/C

**Test name:** Variable Information Data Segment: POS Additional Information Indicator - Initial/Credential on File Indicator (Sub Table 08): code 'X' outside its documented valid codes I/C. **What the test does:** step 1 sends `0020` (POS Purchase/Capture), expected Response Code `1`.

**Status:** `requires_review` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 255](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L255) · **Every field against ATL105:** [Result_MD_Folder/TC-009987.md](Result_MD_Folder/TC-009987.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Table 030 (POS Condition Code) is missing | Test data defect | `tables sent: 005, 032, 031` | [TD-TC-009987.json line 27](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009987.json#L27) → `Variable Information Data Segment` | Add Table 030 (10 digits, values from Appendix Q) for the certified terminal. |
| D-09 | The Credential on File indicators are missing | Test data defect | `tables sent: 005, 032, 031` | [TD-TC-009987.json line 27](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009987.json#L27) → `Variable Information Data Segment` | Add Table 032 sub-table 08 = 'C' (Credential on File); Table 049 sub-table 02 (Transaction Initiation Indicator 'C' or 'M'); Table 056 sub-table 09 (MasterCard MIT/CIT category). |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-009987.json line 9](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009987.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| S-01 | Expiry format for stored credentials is not stated | To confirm with BUYPASS / SME | `1229` | Card Discretionary Block Data (entry mode 10 steps) | Confirm the expiry format for entry mode 10 with BUYPASS. |

<details><summary>Test data - actual, step 1: TD-TC-009987.json (click to expand)</summary>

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
        "TransactionType": "0",
        "CardType": "020"
      },
      "AccountNumber": "5111617801756095",
      "CardDiscretionaryBlockData": "1229",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "099871",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "038",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "101"
        },
        {
          "VariableInformationIndicator": "032",
          "VariableInformationLength": "006",
          "VariableInformation": "08001X"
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

<details open><summary>Test data - expected, step 1: TD-TC-009987.json (changed lines end with //)</summary>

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
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "020"
      },
      "AccountNumber": "5111617801756095",
      "CardDiscretionaryBlockData": "1229",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "099871",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {  // D-09: Add Table 030 (10 digits, values from Appendix Q) for the certified terminal.; D-09: Add Table 032 sub-table 08 = 'C' (Credential on File); Table 049 sub-table 02 (Transaction Initiation Indicator 'C' or 'M'); Table 056 sub-t
      "SegmentType": "111",
      "SegmentLength": "038",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "101"
        },
        {
          "VariableInformationIndicator": "032",
          "VariableInformationLength": "006",
          "VariableInformation": "08001X"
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

## How to demonstrate the defects during the BA discussion

1. **Negative tests that break a second rule besides the one under test** - open [TC-009749](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L17) and read the test name and objective, then open [TD-TC-009749.json line 14](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009749.json#L14) → `Standard Message Data Segment → AccountNumber`: actual `TOTALS REQUEST`; expected: A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule).
2. **Card read from the chip or stripe, but the card data is only an MMYY expiry** - open [TC-009743](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L11) and read the test name and objective, then open [TD-TC-009743.json line 12](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009743.json#L12) → `Standard Message Data Segment → CardDiscretionaryBlockData`: actual `1029`; expected: `CardDiscretionaryBlockData` = the card's Track 2 data after the '=' (expiry YYMM + 3-digit service code + discretionary data) from the client's test card - or a keyed entry mode if only the expiry is known.
3. **The Terminal Identifier is a generated placeholder, yet the test cases are marked ready** - open [TC-009749](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L17) and read the test name and objective, then open [TD-TC-009749.json line 9](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009749.json#L9) → `Standard Message Data Segment → TerminalIdentifier`: actual `JX41894821001`; expected: Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier.
4. **Positive boundary test: the value is not at the documented limit or is not a valid value** - open [TC-009735](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L3) and read the test name and objective, then open [TD-TC-009735.json line 8](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009735.json#L8) → `Standard Message Data Segment → InformationByte`: actual `A`; expected: A value that meets: 1 character: 'A' = not a valid code.
5. **Optional Segment 100 fields filled with invalid values or with values whose conditions do not apply** - open [TC-009765](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L33) and read the test name and objective, then open [TD-TC-009765.json line 18](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009765.json#L18) → `Standard Message Data Segment → FuelPurchaseAmount`: actual Fuel Purchase Amount '00000001' at a general (non-petroleum) merchant; expected: Send conditional fields only when their condition holds.
6. **'Different terminal' negative tests use a terminal BUYPASS does not know** - open [TC-009739](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L7) and read the test name and objective, then open [TD-TC-009739.json line 9](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009739.json#L9) → `Standard Message Data Segment → TerminalIdentifier`: actual `AAAAAAAAAAAAAAAAAAAAAAA`; expected: Use a second real terminal of the same merchant.
7. **EMV chip data is generated, not captured from a card or simulator** - open [TC-009749](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L17) and read the test name and objective, then open [TD-TC-009749.json line 51](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009749.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum`: actual `2012091700000100000102171`; expected: Confirm the checksum of the host's current CA Public Key file before execution.
8. **Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value)** - open [TC-009805](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L73) and read the test name and objective, then open [TD-TC-009805.json line 16](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009805.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData`: actual `159B7473F748D976BBDA563A04B1182C240B`; expected: Client to supply the value; recalculate the segment length when it is filled in.
9. **Totals Request device versions are generated placeholders** - open [TC-009884](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L152) and read the test name and objective, then open [TD-TC-009884.json line 5](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009884.json#L5) → `Totals Data Segment`: actual `4C7QT1BE, 6XSCQHWT, W6T6RW0B`; expected: Use the versions of the certified device that runs the test.
10. **Expected Response Code not stated for a step, or several codes accepted** - open [TC-009828](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L96) and read the test name and objective, then open test case record [test_cases.jsonl line 96](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L96) → `expected_response.response_code (step 1)`: actual `expected_response.response_code (step 1)` = `null`; expected: State the one expected Response Code for this transaction type (from BUYPASS or a reference run).
11. **Other points to confirm** - open [TC-009895](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L163) and read the test name and objective, then open [TD-TC-009895.json line 20](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009895.json#L20) → `Totals Data Segment → CardTypeTotalCount`: actual `00000`; expected: Confirm with BUYPASS whether a bucket with a net count of zero is omitted or sent.
12. **Same request as another test case (difference only on the device / response side)** - open [TC-010462](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L729) and read the test name and objective, then open TD-TC-010462.json vs TD-TC-010010.json: actual `expected 1 vs 1`; expected: Check the difference on the device / in the response; optionally use another card.
13. **No test data generated for a host test case** - open [TC-009986](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L254) and read the test name and objective, then open test case record [test_cases.jsonl line 254](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L254) → `test_data_file`: actual `test_data_file` = `null`; expected: Generate the test data once the missing input is available.
14. **Expiry format for stored credentials (entry mode 10) not stated** - open [TC-009987](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L255) and read the test name and objective, then open Card Discretionary Block Data (entry mode 10 steps): actual `1229`; expected: Confirm the expiry format for entry mode 10 with BUYPASS.
15. **ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context** - open [TC-009749](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L17) and read the test name and objective, then open test case record [test_cases.jsonl line 17](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl#L17) → `spec_basis[0]`: actual `spec_basis[0]` = `p.371: "Card Discretionary Block Data: AN max 51"`; expected: Quote the text exactly as it appears: "Account Number is considered the data before the = character, and Card Discretionary Block Data is considered the data after the = character.".

## Summary for BA

**15 defects in 17 of the 17 test cases; 5 of them are high priority.**

High priority:

- Negative tests that break a second rule besides the one under test - 6 test case(s) (also in 24-11 (42 test cases)).
- Card read from the chip or stripe, but the card data is only an MMYY expiry - 2 test case(s) (also in 24-11 (33 test cases)).
- The Terminal Identifier is a generated placeholder, yet the test cases are marked ready - 15 test case(s) (also in 24-11 (341 test cases)).
- Positive boundary test: the value is not at the documented limit or is not a valid value - 5 test case(s) (also in 24-11 (32 test cases)).
- Optional Segment 100 fields filled with invalid values or with values whose conditions do not apply - 2 test case(s) (also in 24-11 (9 test cases)).

Medium and low priority: 'Different terminal' negative tests use a terminal BUYPASS does not know (1); EMV chip data is generated, not captured from a card or simulator (9); Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value) (3); Totals Request device versions are generated placeholders (4); Expected Response Code not stated for a step, or several codes accepted (1); Other points to confirm (1); Same request as another test case (difference only on the device / response side) (1); No test data generated for a host test case (1); Expiry format for stored credentials (entry mode 10) not stated (1); ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context (11).

The risk is misleading test results and coverage, not a demonstrated host defect: the requests must match the scenario each test claims, and nothing can run before the real client values are supplied.

## ATL105 v2026-5 compendium grounding

The validator quotes the ATL105 specification text of release 2026-5 (above). Every defect kind of this sheet is also linked to the rules of the BUYPASS ATL105 v2026-5 Reference Compendium (847 rules, recorded in `knowledge_base/atl105_knowledge.db`). **Basis** = the compendium rule states the requirement the defect checks; **related** = rules to read with the finding; **outside the compendium** = the requirement is in a chapter the compendium does not cover, so the 2026-5 text quoted above is the only basis. Each rule id below was checked against the knowledge base when this sheet was written.

| Defect id | Defect | Test cases in the run | Compendium basis (v2026-5) | Related rules | Outside the compendium |
|---|---|---:|---|---|---|
| D-09 | A negative test breaks more than the one rule it is meant to break | 29 | - | VARINFO-RULE-044, ELEM-A-RULE-112, CODE-RULE-033, ELEM-A-RULE-016 | - |
| D-13 | Card read from the chip / stripe, but Card Discretionary Block Data holds only an MMYY expiry instead of the Track 2 data after the '=' | 32 | ELEM-A-RULE-010, ELEM-A-RULE-036 | VARINFO-RULE-013, ELEM-A-RULE-012 | - |
| C-03 | Test case marked 'ready' although its Terminal Identifier is a placeholder | 4 | - | ELEM-A-RULE-111, ELEM-A-RULE-112, SEG-RULE-008 | - |
| I-01 | Terminal Identifier is a generated placeholder | 341 | - | ELEM-A-RULE-111, ELEM-A-RULE-112, SEG-RULE-008 | - |
| D-15 | Positive boundary test: the value is not at the documented limit or is not a valid value | 32 | - | - | - |
| D-02 | Optional Segment 100 fields filled with invalid values or with values whose conditions do not apply | 8 | ELEM-A-RULE-026, SEG-RULE-016, SEG-RULE-013, ELEM-A-RULE-054 | ELEM-A-RULE-025, ELEM-A-RULE-066 | - |
| C-07 | 'Different terminal' negative uses a generated terminal that is not set up at BUYPASS | 18 | - | ELEM-A-RULE-112, CODE-RULE-033, VARINFO-RULE-084 | - |
| I-04 | EMV chip data is generated, not from a card / simulator | 225 | - | SEG-RULE-116, ELEM-B-RULE-083 | - |
| I-12 | Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value) | 21 | - | SEG-RULE-073, SEG-RULE-002 | - |
| I-05 | Totals Request device versions are generated placeholders | 86 | - | SEG-RULE-055, SEG-RULE-056 | - |
| C-04 | Expected Response Code not stated for a step, or several codes accepted | 121 | - | ELEM-A-RULE-090, ELEM-A-RULE-091, ELEM-A-RULE-092 | - |
| S-05 | Other points to confirm | 1 | - | - | - |
| C-08 | Same request as another test case (difference only on the device / response side) | 87 | - | - | - |
| I-08 | No test data generated for a host test case | 1 | - | - | - |
| S-01 | Expiry format for stored credentials (entry mode 10) not stated | 2 | - | CODE-RULE-024, VARINFO-RULE-060, ELEM-A-RULE-036, ELEM-A-RULE-016 | - |
| Q-01 | Quote not found in ATL105 or missing (generator note or other text cited as ATL105) | 89 | - | - | - |
| Q-02 | Quote is on a different page than cited | 18 | - | - | - |
| Q-03 | Quote is not word-for-word | 559 | - | - | - |

Basis rules, word for word from the compendium:

- **ELEM-A-RULE-010** (compendium p.79; spec p13-24, p13-31): "Track 2 swipe → data between sentinels split at =: before → Account Number, after → Card Discretionary Block Data; = replaces Field Separator. p13-24, p13-31"
- **ELEM-A-RULE-036** (compendium p.80; spec p13-32): "Manually keyed card → expiration date MMYY in No. 12; a value must be sent for all authorizations even for expired cards. p13-32"
- **ELEM-A-RULE-026** (compendium p.79; spec p13-28): "Approval Number present in a Purchase Request → treated as preauthorized; BUYPASS does not seek authorization. p13-28"
- **SEG-RULE-016** (compendium p.38; spec p12-8): "Seg 100 Local Date and Local Time (F16, Elem 49) -> 10 bytes, local date/time of the preauthorized transaction. (p12-8)"
- **SEG-RULE-013** (compendium p.38; spec p12-7): "Seg 100 PIN transaction using DUKPT -> Encrypted PIN Block Data (F8, Elem 33, max 36) = 16-20 byte KSN + 16-byte PIN block. (p12-7)"
- **ELEM-A-RULE-054** (compendium p.80; spec p13-42): "Encrypted PIN Block Data (33) AN ≤36 = KSN (16–20) + PIN block (16); DUKPT; required for debit/EBT; not for completion; FS inserted if absent. p13-42"

### v2026-5 rule changes that touch this run

Segments sent by the run's requests: 100 (267), 101 (1), 105 (84), 106 (1), 109 (64), 110 (8), 111 (271), 112 (1), 116 (42), 117 (1), 118 (73), 119 (108), 120 (1), 130 (226), 131 (1), 132 (50), 133 (1). Appendix I tables sent in Segment 111: 005 (272), 030 (225), 031 (272), 032 (1), 049 (1).

15 rule(s) of these segments / tables are new or updated in v2026-5 - the AI review checks each one against the test data ([ATL105_AI_Review_Worklist.md](ATL105_AI_Review_Worklist.md), part A):

- **CODE-RULE-063** (compendium p.293; spec pAF-1, pI-88) [new in v2026-5]: "Incremental Auth (App AF): Seg 111 Table 082 Incremental Auth Data (Terminal Transaction Number, unique per terminal for each open IA) should be on all IA transaction types; mandatory for Discover; optional but strongly recommended for Visa/MC/Amex (with Table 063). (new v2026-5) pAF-1, pI-88" - about segment 111
- **ELEM-B-RULE-140** (compendium p.215; spec p13-159) [new in v2026-5]: "Non-Fuel products in DS 102 (especially MasterCard Enhanced Fleet EMV) 243 identifies the Non-Fuel product measurement code; repeated for up to 10 Non-Fuel products; carried in Variable Information Data Segment (DS 111) Table ID 78, sub-table ID 14 (new v2026-5) p13-159" - about segment 111
- **SEG-RULE-230** (compendium p.44; spec p12-30) [new in v2026-5]: "Seg 112 -> may carry Transaction Link Action Indicator information. (p12-30) (new v2026-5)" - about segment 112
- **SEG-RULE-231** (compendium p.44; spec p12-30) [new in v2026-5]: "Seg 112 -> may carry Merchant Tran ID Indicator information. (p12-30) (new v2026-5)" - about segment 112
- **SEG-RULE-232** (compendium p.44; spec p12-30) [new in v2026-5]: "Seg 112 -> may carry Applied Special Service Indicator information. (p12-30) (new v2026-5)" - about segment 112
- **SEG-RULE-233** (compendium p.44; spec p12-30) [new in v2026-5]: "Seg 112 -> may carry Voyager Restriction Code Indicator information. (p12-30) (new v2026-5)" - about segment 112
- **SEG-RULE-234** (compendium p.44; spec p12-30) [new in v2026-5]: "Seg 112 -> may carry Visa Category Code information. (p12-30) (new v2026-5)" - about segment 112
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
Run key `mastercard_Credit_27_11_24:data_element_validation:20261127-171107-62a3bc` - 20 result(s) recorded by the AI / SME review between 2026-11-27T17:16 and 2026-11-27T17:16: NEEDS_SME 12 · CONFIRMED 5 · REJECTED 3. Every rule id and quote was checked against the ATL105 v2026-5 compendium when it was recorded (`add-finding` refuses anything else); corrected results are replaced by their correction.

| # | Result id | Verdict | Test case | Defect id | Field | Observed | Expected | Compendium basis | Confidence | Rationale | By |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | `4e49ce5b` | **NEEDS_SME** | TC-009968 | NONE | Segment 112 -> Transaction Link Action Indicator | `Request's Variable Information segment deliberately has SegmentType=112` | Review this optional response content in an actual Additional Information response | SEG-RULE-230 | medium | Worklist DE A13: Opened TD-TC-009968.json, its sidecar and the negative objective: change fixed Segment Type 111. The value 112 is an intended violation, not evidence of a valid response carrying this optional indicator; this rule cannot decide response conformance. | copilot |
| 2 | `aeed9236` | **NEEDS_SME** | TC-009968 | NONE | Segment 112 -> Merchant Tran ID Indicator | `Request's Variable Information segment deliberately has SegmentType=112` | Review this optional response content in an actual Additional Information response | SEG-RULE-231 | medium | Worklist DE A14: Opened TD-TC-009968.json, its sidecar and the negative objective: change fixed Segment Type 111. The value 112 is an intended violation, not evidence of a valid response carrying this optional indicator; this rule cannot decide response conformance. | copilot |
| 3 | `79bdedff` | **NEEDS_SME** | TC-009968 | NONE | Segment 112 -> Applied Special Service Indicator | `Request's Variable Information segment deliberately has SegmentType=112` | Review this optional response content in an actual Additional Information response | SEG-RULE-232 | medium | Worklist DE A15: Opened TD-TC-009968.json, its sidecar and the negative objective: change fixed Segment Type 111. The value 112 is an intended violation, not evidence of a valid response carrying this optional indicator; this rule cannot decide response conformance. | copilot |
| 4 | `7a9e0f0e` | **NEEDS_SME** | TC-009968 | NONE | Segment 112 -> Voyager Restriction Code Indicator | `Request's Variable Information segment deliberately has SegmentType=112` | Review this optional response content in an actual Additional Information response | SEG-RULE-233 | medium | Worklist DE A16: Opened TD-TC-009968.json, its sidecar and the negative objective: change fixed Segment Type 111. The value 112 is an intended violation, not evidence of a valid response carrying this optional indicator; this rule cannot decide response conformance. | copilot |
| 5 | `a19ee3f2` | **NEEDS_SME** | TC-009968 | NONE | Segment 112 -> Visa Category Code | `Request's Variable Information segment deliberately has SegmentType=112` | Review this optional response content in an actual Additional Information response | SEG-RULE-234 | medium | Worklist DE A17: Opened TD-TC-009968.json, its sidecar and the negative objective: change fixed Segment Type 111. The value 112 is an intended violation, not evidence of a valid response carrying this optional indicator; this rule cannot decide response conformance. | copilot |
| 6 | `1209e469` | **NEEDS_SME** | TC-009988 | NONE | Request I-049/25; response K-044 | `MasterCard request; I-049=021X; no captured response` | Apply Table 044's stated brand and request-gating conditions | ADDINFO-RULE-060 | medium | Worklist DE A18: Opened TD-TC-009988.json and its sidecar. Its intended negative is I-049/02=X, not this gate. No actual response exists to check conditional returned data; no Voyager or Visa requirement is inferred for MasterCard. | copilot |
| 7 | `e208f4dc` | **NEEDS_SME** | TC-009988 | NONE | Request I-049/28; response K-046 | `MasterCard request; I-049=021X; no captured response` | Apply Table 046's stated brand and request-gating conditions | ADDINFO-RULE-062 | medium | Worklist DE A19: Opened TD-TC-009988.json and its sidecar. Its intended negative is I-049/02=X, not this gate. No actual response exists to check conditional returned data; no Voyager or Visa requirement is inferred for MasterCard. | copilot |
| 8 | `fc32b5f2` | **NEEDS_SME** | TC-009988 | NONE | Request I-049/30; response K-047 | `MasterCard request; I-049=021X; no captured response` | Apply Table 047's stated brand and request-gating conditions | ADDINFO-RULE-063 | medium | Worklist DE A20: Opened TD-TC-009988.json and its sidecar. Its intended negative is I-049/02=X, not this gate. No actual response exists to check conditional returned data; no Voyager or Visa requirement is inferred for MasterCard. | copilot |
| 9 | `d43fed3f` | **CONFIRMED** | TC-009749 | D-09 (FIELD_2) | Segment 100 -> AccountNumber | `TOTALS REQUEST` | Valid account data for an EMV Purchase/Capture | - | high | Worklist DE C1: Opened the request, sidecar and objective. The sole intended violation is oversized Card Discretionary Block Data, but the financial request also replaces Account Number with TOTALS REQUEST; this unrelated field mutation prevents isolating the target defect. | copilot |
| 10 | `5911b07f` | **NEEDS_SME** | TC-009743 | D-13 (FIELD_12) | Segment 100 -> CardDiscretionaryBlockData | `1029; Table 005=051` | Verify EMV card-data content using a direct EMV rule/source card | ELEM-A-RULE-010, ELEM-A-RULE-036 | medium | Worklist DE C2: Opened the request, sidecar and Prompt Code overlength objective. The cited basis is for swiped track parsing and manually keyed expiry, not a direct EMV content rule; do not infer a mandatory EMV layout from those conditional rules. | copilot |
| 11 | `323fef0b` | **REJECTED** | TC-009739 | C-03 (READY_WITH_PLACEHOLDER) | Test readiness / TerminalIdentifier | `ready; 23 A characters` | Preserve the deliberate overlength Terminal Identifier test | - | high | Worklist DE C3: Opened the definition, request and sidecar: the target is Terminal Identifier one byte over 22. This is an intentional malformed value, not a generated valid terminal needing registration; the earlier C-03 filter also says not to raise placeholder-only readiness as a defect. | copilot |
| 12 | `ea937eb2` | **CONFIRMED** | TC-009735 | D-15 (FIELD_44) | Segment 100 -> InformationByte | `A` | A documented Information Byte value (?, 0 or 1) | ELEM-A-RULE-063 | high | Worklist DE C4: Opened the positive boundary definition, request and sidecar. One-byte length does not make A a documented value; the rule's allowed codes directly exclude A. | copilot |
| 13 | `6d1f8d2a` | **NEEDS_SME** | TC-009765 | D-02 (X_OPTIONAL_FIELD_CONDITION) | Segment 100 -> FuelPurchaseAmount | `00000001 at M01` | Direct basis for the claimed non-petroleum prohibition | ELEM-A-RULE-026, SEG-RULE-016, SEG-RULE-013, ELEM-A-RULE-054 | medium | Worklist DE C5: Opened the request and its sidecar. The worklist's basis rules address approval, date/time and PIN data, not prohibition of fuel data for this merchant; Element 41 describes fuel sales without establishing M01's merchant eligibility. Its independent overlength D-15 finding remains un | copilot |
| 14 | `63804c93` | **REJECTED** | TC-009739 | C-07 (X_NEG_RANDOM_TERMINAL) | Segment 100 -> TerminalIdentifier | `AAAAAAAAAAAAAAAAAAAAAAA` | Keep the intentional 23-character length violation | - | high | Worklist DE C6: Opened the negative objective, request and sidecar. This is a one-field length-negative, not a different-terminal follow-on; reporting its deliberately malformed identifier as an unregistered environment terminal misidentifies the target. Respect the earlier C-07 filter. | copilot |
| 15 | `83bead20` | **NEEDS_SME** | TC-009828 | C-04 (EXPECTED_RESPONSE_OPEN) | Expected Response Code | `acceptable_values=[5,6,B,D,N,W]; HOST_STATE_DEPENDENT` | Define host pending-data state before selecting a single totals response code | - | medium | Worklist DE C7: Opened the test definition, request and sidecar. The oracle explicitly records host-state dependence; several codes alone do not establish an incorrect oracle without its host precondition. Keep this as an unresolved execution setup point. | copilot |
| 16 | `13df4297` | **REJECTED** | TC-009895 | S-05 (TOTALS_ZERO_BUCKET) | Segment 105 -> CardTypeTotalCount | `00000` | Preserve the deliberate below-minimum negative test | - | high | Worklist DE C8: Opened the definition, request and sidecar. The objective is exactly one below documented range 00001-99999; zero is intentional, not a new SME defect. This rejection covers only the zero-count finding; other missing bucket fields remain unreviewed. | copilot |
| 17 | `4df33ef5` | **CONFIRMED** | TC-010462 | C-08 (X_SAME_REQUEST) | Request identity compared with TC-010010 | `Identical TransArmor requests; both expect 1` | Clarify duplicate empty-versus-omitted test design | - | high | Worklist DE C9: Opened both test definitions, requests and sidecars. Omitted and empty Terminal Identifier objectives both deliver an empty string with the same remaining fields and response; the duplicate-request observation is correct, but is not a host-data defect. | copilot |
| 18 | `ac6ca1e0` | **NEEDS_SME** | TC-009987 | S-01 (COF_EXPIRY_FORMAT) | Segment 100 -> CardDiscretionaryBlockData | `1229; Table 005=101` | Clarify stored-credential expiry representation | ELEM-A-RULE-036 | medium | Worklist DE C10: Opened the negative Table 032/08=X test, request and sidecar. The keyed-card MMYY rule does not specify expiry formatting for entry mode 10; the intended indicator violation does not resolve that question. | copilot |
| 19 | `001e22f4` | **CONFIRMED** | TC-009743 | I-12 (KB_DECLARED_STAND_IN) | Segment 100 -> AccountNumber | `5151415036705883` | Replace with the client value declared by the matching sidecar | - | high | Worklist DE E1: Opened the named request and its test_data_meta sidecar; valueSubstitutions declares this exact wireKey and sentValue as awaiting_client_value. The comparison-only finding is awaiting input, not a test-data defect; unrelated format/content findings are not rejected. | copilot |
| 20 | `2c175426` | **CONFIRMED** | TC-009753 | I-12 (KB_DECLARED_STAND_IN) | Segment 100 -> EncryptedPINBlockData | `467566D54447EBA3125B306FC2C5012C83EB` | Replace with the client value declared by the matching sidecar | - | high | Worklist DE E2: Opened the named request and its test_data_meta sidecar; valueSubstitutions declares this exact wireKey and sentValue as awaiting_client_value. The comparison-only finding is awaiting input, not a test-data defect; unrelated format/content findings are not rejected. | copilot |

Quoted compendium text (word for word, with the source it was verified in):

- **SEG-RULE-230** (compendium p.44; spec p12-30) [result 1]: "Seg 112 -> may carry Transaction Link Action Indicator information. (p12-30) (new v2026-5)"
- **SEG-RULE-231** (compendium p.44; spec p12-30) [result 2]: "Seg 112 -> may carry Merchant Tran ID Indicator information. (p12-30) (new v2026-5)"
- **SEG-RULE-232** (compendium p.44; spec p12-30) [result 3]: "Seg 112 -> may carry Applied Special Service Indicator information. (p12-30) (new v2026-5)"
- **SEG-RULE-233** (compendium p.44; spec p12-30) [result 4]: "Seg 112 -> may carry Voyager Restriction Code Indicator information. (p12-30) (new v2026-5)"
- **SEG-RULE-234** (compendium p.44; spec p12-30) [result 5]: "Seg 112 -> may carry Visa Category Code information. (p12-30) (new v2026-5)"
- **ADDINFO-RULE-060** (compendium p.265; spec pK-33) [result 6]: "Table 044 Merchant Tran ID echoed only if I-049/25 = Y; ≤95; Moneris ≤15 (new v2026-5) pK-33"
- **ADDINFO-RULE-062** (compendium p.265; spec pK-33) [result 7]: "Table 046 Voyager Restriction Code (length 001, N1) returned only if I-049/28 = Y (new v2026-5) pK-33"
- **ADDINFO-RULE-063** (compendium p.265; spec pK-33–pK-34) [result 8]: "Table 047 Visa Category Code returned only for card type Visa with I-049/30 in request; length 001; value ∈ {1 Issuer never approves, 2 cannot approve at this time, 3 data quality/revalidate} (new v2026-5) pK-33–pK-34"
- **ELEM-A-RULE-010** (compendium p.79; spec p13-24, p13-31) [result 10]: "Track 2 swipe → data between sentinels split at =: before → Account Number, after → Card Discretionary Block Data; = replaces Field Separator. p13-24, p13-31"
- **ELEM-A-RULE-063** (compendium p.80; spec p13-46) [result 12]: "Information Byte (44) ∈ {? download, 0 single-message, 1 multimessage (line remains open)}. p13-46"
- **ELEM-A-RULE-026** (compendium p.79; spec p13-28) [result 13]: "Approval Number present in a Purchase Request → treated as preauthorized; BUYPASS does not seek authorization. p13-28"
- **ELEM-A-RULE-036** (compendium p.80; spec p13-32) [result 18]: "Manually keyed card → expiration date MMYY in No. 12; a value must be sent for all authorizations even for expired cards. p13-32"
<!-- ATL105-KB:AI-REVIEW:END -->

<a id="appendix"></a>

## Appendix - run files checked, documents and how this sheet was produced

The run's `MANIFEST.json` lists 1,637 files with their SHA-256; 1,637 of them are in the folder. Files these test cases use:

| File | SHA-256 | Same as MANIFEST.json |
|---|---|---|
| [test_cases/test_cases.jsonl](../../mastercard_Credit_27_11_24/data_element_validation/test_cases/test_cases.jsonl) | `96bf1df3c0e49dcb…` | yes |
| [test_data/TD-TC-009749.json](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009749.json) | `d0a363c6c0fa65b7…` | yes |
| [test_data/TD-TC-009805.json](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009805.json) | `8f8c08e9660de663…` | yes |
| [test_data/TD-TC-009884.json](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009884.json) | `b2d1cc6804825ab2…` | yes |
| [test_data/TD-TC-009890.json](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009890.json) | `839465a28a529c08…` | yes |
| [test_data/TD-TC-009743.json](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009743.json) | `3a3fa22d0c09bcff…` | yes |
| [test_data/TD-TC-009969.json](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009969.json) | `10ed9b07f5394afb…` | yes |
| [test_data/TD-TC-009735.json](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009735.json) | `76e79967df397fd4…` | yes |
| [test_data/TD-TC-009740.json](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009740.json) | `a5d51665c45b2369…` | yes |
| [test_data/TD-TC-009765.json](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009765.json) | `a9d11e6f6ddafa3b…` | yes |
| [test_data/TD-TC-009771.json](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009771.json) | `83214648aa9fef36…` | yes |
| [test_data/TD-TC-010361.json](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-010361.json) | `09c8bf082d675d13…` | yes |
| [test_data/TD-TC-009739.json](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009739.json) | `4ab327c78bae61ed…` | yes |
| [test_data/TD-TC-009828.json](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009828.json) | `c9a0ed6dca1920e0…` | yes |
| [test_data/TD-TC-009895.json](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009895.json) | `c23172677b37d515…` | yes |
| [test_data/TD-TC-010462.json](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-010462.json) | `2a4e73262b3453dc…` | yes |
| [test_data/TD-TC-009987.json](../../mastercard_Credit_27_11_24/data_element_validation/test_data/TD-TC-009987.json) | `ccf374a2bcd7df01…` | yes |

The other 788 test data files of the run were read as well, for the checks across test cases (Sequence Number per terminal, identical requests).

| Document | What it is |
|---|---|
| [Result_MD_Folder/ATL105-TD-Validation-Summary.md](Result_MD_Folder/ATL105-TD-Validation-Summary.md) | Summary: every finding with the ATL105 section, PDF page, printed page and exact text, how to check it by hand and the fix |
| [Result_MD_Folder/TC-009749.md](Result_MD_Folder/TC-009749.md) | BRDE_TS1_TC17: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-009805.md](Result_MD_Folder/TC-009805.md) | BRDE_TS1_TC93: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-009884.md](Result_MD_Folder/TC-009884.md) | BRDE_TS6_TC15: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-009890.md](Result_MD_Folder/TC-009890.md) | BRDE_TS6_TC17: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-009743.md](Result_MD_Folder/TC-009743.md) | BRDE_TS1_TC25: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-009969.md](Result_MD_Folder/TC-009969.md) | BRDE_TS10_TC1: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-009735.md](Result_MD_Folder/TC-009735.md) | BRDE_TS1_TC7: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-009740.md](Result_MD_Folder/TC-009740.md) | BRDE_TS1_TC14: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-009765.md](Result_MD_Folder/TC-009765.md) | BRDE_TS1_TC74: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-009771.md](Result_MD_Folder/TC-009771.md) | BRDE_TS1_TC75: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-010361.md](Result_MD_Folder/TC-010361.md) | BRDE_TS30_TC1: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-009739.md](Result_MD_Folder/TC-009739.md) | BRDE_TS1_TC29: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-009828.md](Result_MD_Folder/TC-009828.md) | BRDE_TS6_TC9: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-009895.md](Result_MD_Folder/TC-009895.md) | BRDE_TS6_TC77: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-010462.md](Result_MD_Folder/TC-010462.md) | BRDE_TS34_TC7: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-009986.md](Result_MD_Folder/TC-009986.md) | BRDE_TS10_TC30: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-009987.md](Result_MD_Folder/TC-009987.md) | BRDE_TS10_TC19: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Manual Validation/TC-009749-Manual-Validation.md](Manual%20Validation/TC-009749-Manual-Validation.md) | BRDE_TS1_TC17: step-by-step manual validation guide with the ATL105 extracts |
| [Manual Validation/TC-009805-Manual-Validation.md](Manual%20Validation/TC-009805-Manual-Validation.md) | BRDE_TS1_TC93: step-by-step manual validation guide with the ATL105 extracts |

Produced with (from `core-auth-ai-validation-framework/regression-artifact-validator`): `python knowledge_base/atl105_kb.py validate-run --run mastercard_Credit_27_11_24 --out mc2711_review2 --compare-to run_set_24_11_mastercard:main:20261125-183353-e77f1d`. The validator ran on all 805 test cases of the run; this sheet covers the test cases above.

