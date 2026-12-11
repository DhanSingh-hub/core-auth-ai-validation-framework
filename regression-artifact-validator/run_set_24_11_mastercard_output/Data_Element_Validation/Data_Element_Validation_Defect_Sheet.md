# Run 24-11, data element validation part: defect sheet for the BA review

> <!-- ATL105-KB:EASY-READ --> **Easier to read:** [Data_Element_Validation_Defect_Sheet_Easy_Read.md](Data_Element_Validation_Defect_Sheet_Easy_Read.md) lists only the defects, each with one example test case - test data, where the issue is, actual and expected value, what is wrong, and the ATL105 2026-3 PDF page to check it by hand. This sheet keeps the full technical detail.

## Purpose and scope

Data element validation part of the run set `run_set_24_11_mastercard`. The sheet shows every defect the validator finds in this part, with all affected test cases, and the actual and expected test data of representative test cases.

| Item | Value |
|---|---|
| Run | [data_element_validation](../../run_set_24_11_mastercard/data_element_validation/) - MasterCard Credit run of 24 Nov 2026, build `mastercard-credit-generated-22a9bc2f26` (only this run was used; its files were checked against the run's own MANIFEST.json - see the appendix) |
| Specification | BUYPASS Platform ATL105 Message Format Specifications, release 2026-5 (November 06, 2026) - the attached `BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 (1).pdf` |
| Test cases | [TC-000990](#tc-000990), [TC-001046](#tc-001046), [TC-001125](#tc-001125), [TC-000984](#tc-000984), [TC-001210](#tc-001210), [TC-000976](#tc-000976), [TC-000981](#tc-000981), [TC-001006](#tc-001006), [TC-001012](#tc-001012), [TC-001602](#tc-001602), [TC-000980](#tc-000980), [TC-001069](#tc-001069), [TC-001136](#tc-001136), [TC-001703](#tc-001703), [TC-001227](#tc-001227), [TC-001228](#tc-001228) |
| AI result | FAIL 13 · BLOCKED 2 · REVIEW 1 |
| Readiness | 11 `needs_client_input`, 2 `ready`, 1 `blocked_verification`, 1 `blocked_no_test_data`, 1 `requires_review` |

- **TC** = test case: what the test says it will exercise (`test_cases.jsonl`, one test case per line).
- **TD** = test data: the request prepared for transmission to the host (`test_data/TD-TC-....json`).
- **DS** = data segment (Segment 100, 111, ...); **on the wire** = actually included in the transmitted request.
- **Element** = ATL105 data element (Chapter 13); **Table** = Variable Information table in Segment 111 (Appendix I).
- **FAIL** = must be fixed; **BLOCKED** = cannot run until a client or run-time value is supplied; **REVIEW** = to correct or to confirm with BUYPASS.

These are composition defects in the delivered test cases and test data, found by reading them against ATL105 - not observed production failures. No host transactions were executed for this review.

## What changed since the 20-11 run

The same validator (same ATL105 rules) was run on the 20-11 run (`Dhan_Singh_run_set_20-11`, 1,030 test cases, 1,014 test data files: FAIL 489 · BLOCKED 98 · REVIEW 443) and on this run (813 test cases, 812 test data files: FAIL 111 · BLOCKED 256 · REVIEW 442 · NOT CHECKED 4), so the counts below can be compared. Both runs are recorded in the ATL105 knowledge base (run keys `Dhan_Singh_run_set_20-11:data_element_validation:20261125-170307` and `run_set_24_11_mastercard:data_element_validation:20261125-183353-e77f1d`). A regenerated run changes test case ids, names and scenario numbers, so the defects are compared by kind.

### Every defect kind - 20-11 run against this run (test cases with the finding)

| Id | Defect | Kind | 20-11 (1,030 TCs) | this run (813 TCs) | Change |
|---|---|---|---:|---:|---|
| D-02 | Optional Segment 100 fields filled with invalid values or with values whose conditions do not apply | Test data defect | 8 | 9 | more |
| D-09 | A negative test breaks more than the one rule it is meant to break | Test data defect | 40 | 42 | more |
| D-13 | Card read from the chip / stripe, but Card Discretionary Block Data holds only an MMYY expiry instead of the Track 2 data after the '=' | Test data defect | 457 | 33 | fewer |
| D-15 | Positive boundary test: the value is not at the documented limit or is not a valid value | Test data defect | 33 | 32 | fewer |
| C-01 | Same request as another test case but a different expected result | Test case defect | 4 | 0 | **fixed** |
| C-03 | Test case marked 'ready' although its Terminal Identifier is a placeholder | Test case issue to correct | 318 | 4 | fewer |
| C-04 | Expected Response Code not stated for a step, or several codes accepted | Test case issue to correct | 128 | 128 | same |
| Q-01 | Quote not found in ATL105 or missing (generator note or other text cited as ATL105) | Citation issue | 1,027 | 805 | fewer |
| Q-02 | Quote is on a different page than cited | Citation issue | 10 | 10 | same |
| I-01 | Terminal Identifier is a generated placeholder | Awaiting client input / run-time value | 546 | 341 | fewer |
| I-02 | Value filled in at run time from the previous response (expected for follow-on steps) | Awaiting client input / run-time value | 19 | 0 | **fixed** |
| I-04 | EMV chip data is generated, not from a card / simulator | Awaiting client input / run-time value | 391 | 225 | fewer |
| I-05 | Totals Request device versions are generated placeholders | Awaiting client input / run-time value | 86 | 86 | same |
| I-06 | Optional segment content is synthesized - real client data needed before an approval can be expected | Awaiting client input / run-time value | 4 | 0 | **fixed** |
| I-08 | No test data generated for a host test case | Awaiting client input / run-time value | 16 | 1 | fewer |
| I-09 | Segment 100 value awaited from the client (<AWAITING:...>) | Awaiting client input / run-time value | 21 | 0 | **fixed** |
| I-12 | Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value) | Awaiting client input / run-time value | 0 | 21 | **new** |
| C-07 | 'Different terminal' negative uses a generated terminal that is not set up at BUYPASS | To confirm with BUYPASS / SME | 18 | 18 | same |
| C-08 | Same request as another test case (difference only on the device / response side) | To confirm with BUYPASS / SME | 94 | 94 | same |
| S-01 | Expiry format for stored credentials (entry mode 10) not stated | To confirm with BUYPASS / SME | 2 | 2 | same |
| S-03 | Segment length: ATL105 Field Separator rule of the segment is unclear | To confirm with BUYPASS / SME | 2 | 0 | **fixed** |
| S-04 | Network Token Input Indicator 'Y' while Element 2 carries a clear card number | To confirm with BUYPASS / SME | 2 | 0 | **fixed** |
| S-05 | Other points to confirm | To confirm with BUYPASS / SME | 1 | 1 | same |

New in this run: **I-12**. Gone: C-01, I-02, I-06, I-09, S-03, S-04.

### Declared stand-in values

This run declares its run-time links and client values in `test_data_meta/<file>.meta.json` (`valueSubstitutions`), as its DELIVERY_CONTRACT.md describes: the test data carries a format-valid stand-in and the sidecar names what replaces it. 21 findings of checks that only compare the declared stand-in with the test case's placeholder (or with the original step) are reported as I-11 (run-time link) or I-12 (client value) - awaiting values, not defects (decision recorded in the knowledge base); each keeps the validator's own text. 5 findings on declared fields are kept as they are, because their check (format, presence, structure or test design) does not depend on the substituted value. The AI review checks one example of each kind ([ATL105_AI_Review_Worklist.md](ATL105_AI_Review_Worklist.md), part E).

| Validator finding | Rule | Declared as | Reported as | Findings |
|---|---|---|---|---:|
| D-09 | `X_TD_DIFFERS_FROM_TC` | awaiting_client_value | I-12 | 18 |
| D-06 | `X_TD_DIFFERS_FROM_TC` | awaiting_client_value | I-12 | 3 |
| D-02 | `X_PIN_BLOCK_FORMAT` | awaiting_client_value | D-02 (kept) | 3 |
| D-09 | `X_PIN_BLOCK_FORMAT` | awaiting_client_value | D-09 (kept) | 2 |

### Not checked field by field

453 of the 813 test cases of this part send request types the validator has no trained ATL105 rules for: Totals with Proprietary Data Load Request (110), Proprietary Data Load Request (76), Electronic Mail Request (67), CA Public Key File Load Request (54), TransArmor Key Load Request (45), Moneris Key Load Request (28), Software Load Request (26), Table Load Request (26), Date and Time Load Request (9), Phone Load Request (9), Communications Test Request (3). For these only the test case level was checked (status, expected response, citations, identical requests); their test data must be reviewed against their Chapter 11 / 12 layouts by hand.

## Defects in this sheet

**In the run** = test cases of the whole run (813) with the defect; **shown** = test cases of this sheet. Each defect section lists every affected test case of the run.

| Defect | In the run | Shown | Kind | Defect id | Priority |
|---|---:|---:|---|---|---|
| [1. Negative tests that break a second rule besides the one under test](#d1) | 42 | 5 | Test data defect | D-09 (also in 20-11 (40 test cases)) | High |
| [2. Card read from the chip or stripe, but the card data is only an MMYY expiry](#d2) | 33 | 2 | Test data defect | D-13 (also in 20-11 (457 test cases)) | High |
| [3. The Terminal Identifier is a generated placeholder, yet the test cases are marked ready](#d3) | 341 | 14 | Awaiting client input / run-time value, Test case issue to correct | I-01, C-03 (also in 20-11 (546 test cases)) | High |
| [4. Positive boundary test: the value is not at the documented limit or is not a valid value](#d4) | 32 | 5 | Test data defect | D-15 (also in 20-11 (33 test cases)) | High |
| [5. Optional Segment 100 fields filled with invalid values or with values whose conditions do not apply](#d5) | 9 | 2 | Test data defect | D-02 (also in 20-11 (8 test cases)) | High |
| [6. 'Different terminal' negative tests use a terminal BUYPASS does not know](#d6) | 18 | 1 | To confirm with BUYPASS / SME | C-07 (also in 20-11 (18 test cases)) | Medium |
| [7. EMV chip data is generated, not captured from a card or simulator](#d7) | 225 | 9 | Awaiting client input / run-time value | I-04 (also in 20-11 (391 test cases)) | Medium |
| [8. Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value)](#d8) | 21 | 3 | Awaiting client input / run-time value | I-12 (new in this run (0 test cases in 20-11)) | Medium |
| [9. Totals Request device versions are generated placeholders](#d9) | 86 | 3 | Awaiting client input / run-time value | I-05 (also in 20-11 (86 test cases)) | Medium |
| [10. Expected Response Code not stated for a step, or several codes accepted](#d10) | 128 | 1 | Test case issue to correct | C-04 (also in 20-11 (128 test cases)) | Medium |
| [11. Other points to confirm](#d11) | 1 | 1 | To confirm with BUYPASS / SME | S-05 (also in 20-11 (1 test cases)) | Medium |
| [12. Same request as another test case (difference only on the device / response side)](#d12) | 94 | 1 | To confirm with BUYPASS / SME | C-08 (also in 20-11 (94 test cases)) | Medium |
| [13. No test data generated for a host test case](#d13) | 1 | 1 | Awaiting client input / run-time value | I-08 (also in 20-11 (16 test cases)) | Medium |
| [14. Expiry format for stored credentials (entry mode 10) not stated](#d14) | 2 | 1 | To confirm with BUYPASS / SME | S-01 (also in 20-11 (2 test cases)) | Medium |
| [15. ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context](#d15) | 805 | 15 | Citation issue | Q-01 (also in 20-11 (1,027 test cases)) | Low |

<a id="d1"></a>

## Defect 1: Negative tests that break a second rule besides the one under test

**Priority:** High · **Kind:** Test data defect · **Test cases:** 5 shown (42 in the run) · **Defect id:** D-09 (also in 20-11 (40 test cases))

<details><summary>All 42 test cases of the run with this defect (click to expand)</summary>

[TC-000990](#tc-000990), [TC-000992](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L19), [TC-001046](#tc-001046), [TC-001047](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L74), [TC-001048](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L75), [TC-001125](#tc-001125), [TC-001127](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L154), [TC-001129](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L156), [TC-001130](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L157), [TC-001131](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L158), [TC-001133](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L160), [TC-001135](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L162), [TC-001136](#tc-001136), [TC-001139](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L166), [TC-001141](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L168), [TC-001143](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L170), [TC-001222](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L249), [TC-001223](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L250), [TC-001224](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L251), [TC-001228](#tc-001228), [TC-001229](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L256), [TC-001434](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L461), [TC-001436](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L463), [TC-001437](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L464), [TC-001438](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L465), [TC-001464](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L491), [TC-001465](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L492), [TC-001466](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L493), [TC-001604](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L631), [TC-001605](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L632), [TC-001609](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L636), [TC-001614](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L641), [TC-001619](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L646), [TC-001624](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L651), [TC-001629](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L656), [TC-001634](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L661), [TC-001645](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L672), [TC-001653](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L680), [TC-001675](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L702), [TC-001676](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L703), [TC-001677](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L704), [TC-001692](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L719)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-000990](#tc-000990) ([definition](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L17)) | `needs_client_input` | Standard Message Data Segment: Card Discretionary Block Data one byte over its documented maximum length (51) | Card Discretionary Block Data one byte over its documented maximum length (51) | [TD-TC-000990.json](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-000990.json) |
| [TC-001046](#tc-001046) ([definition](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L73)) | `needs_client_input` | Standard Message Data Segment: Segment Length one more than its rendered bytes | Segment 100 Segment Length one more than its rendered bytes | [TD-TC-001046.json](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001046.json) |
| [TC-001125](#tc-001125) ([definition](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L152)) | `needs_client_input` | Totals Data Segment: Card Label one byte over its documented maximum length (4) | Card Label one byte over its documented maximum length (4) | [TD-TC-001125.json](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001125.json) |
| [TC-001136](#tc-001136) ([definition](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L163)) | `needs_client_input` | Totals Data Segment: Card Type Total Count one below its documented range (00001-99999) | Card Type Total Count one below its documented range (00001-99999) | [TD-TC-001136.json](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001136.json) |
| [TC-001228](#tc-001228) ([definition](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L255)) | `requires_review` | Variable Information Data Segment: POS Additional Information Indicator - Initial/Credential on File Indicator (Sub Table 08): code 'X' outside its documented valid codes I/C | Table 032 POS Additional Information Indicator - Initial/Credential on File Indicator (Sub Table 08): code 'X' outside its documented valid codes I/C | [TD-TC-001228.json](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001228.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-000990 | 1 | [TD-TC-000990.json line 14](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-000990.json#L14) → `Standard Message Data Segment → AccountNumber` | `TOTALS REQUEST` | Account Number is not valid |
| TC-001046 | 1 | [TD-TC-001046.json line 23](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001046.json#L23) → `Standard Message Data Segment → ApprovalNumber` | `0CI2N6` | Approval Number is not valid |
| TC-001046 | 1 | [TD-TC-001046.json line 16](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001046.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | `OMU7ITM0WA8N113EGJN5BMT4LMB99V8V18GQ` | Encrypted PIN Block Data is not a DUKPT KSN + PIN block |
| TC-001125 | 1 | [TD-TC-001125.json line 5](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001125.json#L5) → `Totals Data Segment → CardTypeTotalCount` | `` | Card Type Total Count (Totals) is not valid |
| TC-001125 | 1 | [TD-TC-001125.json line 5](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001125.json#L5) → `Totals Data Segment → CardTypeTotalAmount` | `` | Card Type Total Amount (Totals) is not valid |
| TC-001136 | 1 | [TD-TC-001136.json line 5](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001136.json#L5) → `Totals Data Segment → CardLabel` | `` | Card Label (Totals) is not valid |
| TC-001136 | 1 | [TD-TC-001136.json line 5](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001136.json#L5) → `Totals Data Segment → CardTypeTotalAmount` | `` | Card Type Total Amount (Totals) is not valid |
| TC-001228 | 1 | [TD-TC-001228.json line 27](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001228.json#L27) → `Variable Information Data Segment` | `tables sent: 005, 032, 031` | Table 030 (POS Condition Code) is missing |
| TC-001228 | 1 | [TD-TC-001228.json line 27](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001228.json#L27) → `Variable Information Data Segment` | `tables sent: 005, 032, 031` | The Credential on File indicators are missing |

### Expected behavior

- A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule).
- A value that meets: Not sent on a purchase.
- A real DUKPT KSN + PIN block, or leave it empty for credit.
- A value that meets: Required.
- Add Table 030 (10 digits, values from Appendix Q) for the certified terminal.
- Add Table 032 sub-table 08 = 'C' (Credential on File); Table 049 sub-table 02 (Transaction Initiation Indicator 'C' or 'M'); Table 056 sub-table 09 (MasterCard MIT/CIT category).

### Why this is a defect

- 'TOTALS REQUEST' fails the card-number check digit (Luhn).
- '0CI2N6' is sent on a purchase, which makes it preauthorized, so BUYPASS does not go out for authorization.
- Note: test_data_meta/TD-TC-001046.meta.json declares EncryptedPINBlockData as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). Element 33 carries a 16- to 20-byte Key Serial Number plus a 16-byte PIN block (32-36 characters); 'OMU7ITM0WA8N113EGJN5BMT4LMB99V8V18GQ' has 36 characters.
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
- Element 33 Encrypted PIN Block Data (Chapter 13), PDF p.382 (printed 13-42): "For DUKPT PIN encryption, this is a 16- to 20-byte Key Serial Number (KSN) plus a 16-byte PIN block." ([ATL105 text line 22212](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L22212))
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

**Test data excerpt - [TC-000990](#tc-000990), step 1, `TD-TC-000990.json` (selected fields, actual then expected):**

```jsonc
// actual - line 14
"AccountNumber": "TOTALS REQUEST",
// expected
"AccountNumber": "TOTALS REQUEST",  // D-09: A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule).
```

<a id="d2"></a>

## Defect 2: Card read from the chip or stripe, but the card data is only an MMYY expiry

**Priority:** High · **Kind:** Test data defect · **Test cases:** 2 shown (33 in the run) · **Defect id:** D-13 (also in 20-11 (457 test cases))

<details><summary>All 33 test cases of the run with this defect (click to expand)</summary>

[TC-000984](#tc-000984), [TC-000985](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L12), [TC-000986](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L13), [TC-000987](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L14), [TC-000989](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L16), [TC-001055](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L82), [TC-001056](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L83), [TC-001057](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L84), [TC-001058](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L85), [TC-001059](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L86), [TC-001060](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L87), [TC-001210](#tc-001210), [TC-001211](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L238), [TC-001212](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L239), [TC-001213](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L240), [TC-001214](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L241), [TC-001224](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L251), [TC-001597](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L624), [TC-001598](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L625), [TC-001619](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L646), [TC-001620](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L647), [TC-001621](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L648), [TC-001624](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L651), [TC-001625](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L652), [TC-001626](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L653), [TC-001641](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L668), [TC-001642](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L669), [TC-001663](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L690), [TC-001664](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L691), [TC-001665](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L692), [TC-001666](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L693), [TC-001667](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L694), [TC-001668](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L695)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-000984](#tc-000984) ([definition](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L11)) | `needs_client_input` | Standard Message Data Segment: Prompt Code one byte over its documented maximum length (4) | Prompt Code one byte over its documented maximum length (4) | [TD-TC-000984.json](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-000984.json) |
| [TC-001210](#tc-001210) ([definition](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L237)) | `needs_client_input` | Variable Information Data Segment: Variable Information Indicator one byte over its documented maximum length (3) | Variable Information Indicator one byte over its documented maximum length (3) | [TD-TC-001210.json](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001210.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-000984 | 1 | [TD-TC-000984.json line 12](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-000984.json#L12) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `1029` | Card Discretionary Block Data is not valid |
| TC-001210 | 1 | [TD-TC-001210.json line 15](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001210.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `0331` | Card Discretionary Block Data is not valid |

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

**Test data excerpt - [TC-000984](#tc-000984), step 1, `TD-TC-000984.json` (selected fields, actual then expected):**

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

**Priority:** High · **Kind:** Awaiting client input / run-time value, Test case issue to correct · **Test cases:** 14 shown (341 in the run) · **Defect id:** C-03, I-01 (also in 20-11 (546 test cases))

<details><summary>All 341 test cases of the run with this defect (click to expand)</summary>

[TC-000974](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L1), [TC-000975](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L2), [TC-000976](#tc-000976), [TC-000977](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L4), [TC-000978](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L5), [TC-000979](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L6), [TC-000980](#tc-000980), [TC-000981](#tc-000981), [TC-000982](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L9), [TC-000984](#tc-000984), [TC-000985](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L12), [TC-000986](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L13), [TC-000987](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L14), [TC-000988](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L15), [TC-000989](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L16), [TC-000990](#tc-000990), [TC-000991](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L18), [TC-000992](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L19), [TC-000993](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L20), [TC-000994](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L21), [TC-000995](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L22), [TC-000996](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L23), [TC-000997](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L24), [TC-000998](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L25), [TC-000999](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L26), [TC-001000](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L27), [TC-001001](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L28), [TC-001002](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L29), [TC-001003](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L30), [TC-001004](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L31), [TC-001005](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L32), [TC-001006](#tc-001006), [TC-001007](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L34), [TC-001008](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L35), [TC-001009](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L36), [TC-001010](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L37), [TC-001011](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L38), [TC-001012](#tc-001012), [TC-001013](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L40), [TC-001014](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L41), [TC-001015](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L42), [TC-001016](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L43), [TC-001017](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L44), [TC-001018](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L45), [TC-001019](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L46), [TC-001020](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L47), [TC-001021](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L48), [TC-001022](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L49), [TC-001023](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L50), [TC-001024](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L51), [TC-001025](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L52), [TC-001026](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L53), [TC-001027](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L54), [TC-001028](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L55), [TC-001029](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L56), [TC-001030](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L57), [TC-001031](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L58), [TC-001032](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L59), [TC-001033](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L60), [TC-001034](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L61), [TC-001035](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L62), [TC-001036](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L63), [TC-001037](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L64), [TC-001038](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L65), [TC-001039](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L66), [TC-001040](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L67), [TC-001041](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L68), [TC-001042](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L69), [TC-001043](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L70), [TC-001044](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L71), [TC-001045](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L72), [TC-001046](#tc-001046), [TC-001047](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L74), [TC-001048](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L75), [TC-001049](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L76), [TC-001050](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L77), [TC-001051](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L78), [TC-001055](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L82), [TC-001056](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L83), [TC-001057](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L84), [TC-001058](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L85), [TC-001059](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L86), [TC-001060](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L87), [TC-001061](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L88), [TC-001062](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L89), [TC-001063](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L90), [TC-001064](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L91), [TC-001065](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L92), [TC-001066](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L93), [TC-001067](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L94), [TC-001068](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L95), [TC-001069](#tc-001069), [TC-001070](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L97), [TC-001071](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L98), [TC-001072](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L99), [TC-001073](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L100), [TC-001074](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L101), [TC-001075](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L102), [TC-001077](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L104), [TC-001078](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L105), [TC-001079](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L106), [TC-001080](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L107), [TC-001081](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L108), [TC-001082](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L109), [TC-001083](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L110), [TC-001084](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L111), [TC-001085](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L112), [TC-001086](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L113), [TC-001087](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L114), [TC-001088](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L115), [TC-001089](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L116), [TC-001090](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L117), [TC-001091](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L118), [TC-001092](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L119), [TC-001093](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L120), [TC-001094](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L121), [TC-001095](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L122), [TC-001096](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L123), [TC-001097](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L124), [TC-001098](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L125), [TC-001099](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L126), [TC-001100](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L127), [TC-001101](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L128), [TC-001102](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L129), [TC-001103](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L130), [TC-001104](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L131), [TC-001105](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L132), [TC-001106](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L133), [TC-001107](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L134), [TC-001108](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L135), [TC-001109](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L136), [TC-001110](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L137), [TC-001111](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L138), [TC-001112](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L139), [TC-001113](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L140), [TC-001114](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L141), [TC-001115](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L142), [TC-001116](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L143), [TC-001117](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L144), [TC-001118](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L145), [TC-001119](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L146), [TC-001120](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L147), [TC-001121](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L148), [TC-001122](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L149), [TC-001123](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L150), [TC-001124](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L151), [TC-001125](#tc-001125), [TC-001126](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L153), [TC-001127](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L154), [TC-001128](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L155), [TC-001129](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L156), [TC-001130](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L157), [TC-001131](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L158), [TC-001132](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L159), [TC-001133](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L160), [TC-001134](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L161), [TC-001135](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L162), [TC-001136](#tc-001136), [TC-001137](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L164), [TC-001138](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L165), [TC-001139](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L166), [TC-001140](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L167), [TC-001141](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L168), [TC-001142](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L169), [TC-001143](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L170), [TC-001144](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L171), [TC-001145](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L172), [TC-001146](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L173), [TC-001147](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L174), [TC-001209](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L236), [TC-001210](#tc-001210), [TC-001211](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L238), [TC-001212](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L239), [TC-001213](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L240), [TC-001214](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L241), [TC-001215](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L242), [TC-001216](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L243), [TC-001217](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L244), [TC-001218](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L245), [TC-001219](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L246), [TC-001220](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L247), [TC-001221](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L248), [TC-001222](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L249), [TC-001223](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L250), [TC-001224](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L251), [TC-001225](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L252), [TC-001226](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L253), [TC-001228](#tc-001228), [TC-001229](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L256), [TC-001230](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L257), [TC-001231](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L258), [TC-001232](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L259), [TC-001233](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L260), [TC-001234](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L261), [TC-001235](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L262), [TC-001236](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L263), [TC-001237](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L264), [TC-001238](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L265), [TC-001424](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L451), [TC-001425](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L452), [TC-001426](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L453), [TC-001427](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L454), [TC-001428](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L455), [TC-001429](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L456), [TC-001430](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L457), [TC-001431](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L458), [TC-001432](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L459), [TC-001433](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L460), [TC-001434](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L461), [TC-001435](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L462), [TC-001436](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L463), [TC-001437](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L464), [TC-001438](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L465), [TC-001439](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L466), [TC-001440](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L467), [TC-001441](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L468), [TC-001442](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L469), [TC-001443](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L470), [TC-001444](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L471), [TC-001445](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L472), [TC-001446](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L473), [TC-001447](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L474), [TC-001448](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L475), [TC-001449](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L476), [TC-001450](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L477), [TC-001451](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L478), [TC-001452](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L479), [TC-001453](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L480), [TC-001454](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L481), [TC-001455](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L482), [TC-001456](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L483), [TC-001457](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L484), [TC-001458](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L485), [TC-001459](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L486), [TC-001460](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L487), [TC-001461](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L488), [TC-001462](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L489), [TC-001463](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L490), [TC-001464](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L491), [TC-001465](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L492), [TC-001466](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L493), [TC-001467](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L494), [TC-001468](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L495), [TC-001469](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L496), [TC-001470](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L497), [TC-001471](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L498), [TC-001472](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L499), [TC-001473](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L500), [TC-001474](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L501), [TC-001475](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L502) and 91 more - every one is in [Defects_in_the_run.csv](Defects_in_the_run.csv)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-000990](#tc-000990) ([definition](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L17)) | `needs_client_input` | Standard Message Data Segment: Card Discretionary Block Data one byte over its documented maximum length (51) | Card Discretionary Block Data one byte over its documented maximum length (51) | [TD-TC-000990.json](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-000990.json) |
| [TC-001046](#tc-001046) ([definition](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L73)) | `needs_client_input` | Standard Message Data Segment: Segment Length one more than its rendered bytes | Segment 100 Segment Length one more than its rendered bytes | [TD-TC-001046.json](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001046.json) |
| [TC-001125](#tc-001125) ([definition](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L152)) | `needs_client_input` | Totals Data Segment: Card Label one byte over its documented maximum length (4) | Card Label one byte over its documented maximum length (4) | [TD-TC-001125.json](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001125.json) |
| [TC-000984](#tc-000984) ([definition](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L11)) | `needs_client_input` | Standard Message Data Segment: Prompt Code one byte over its documented maximum length (4) | Prompt Code one byte over its documented maximum length (4) | [TD-TC-000984.json](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-000984.json) |
| [TC-001210](#tc-001210) ([definition](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L237)) | `needs_client_input` | Variable Information Data Segment: Variable Information Indicator one byte over its documented maximum length (3) | Variable Information Indicator one byte over its documented maximum length (3) | [TD-TC-001210.json](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001210.json) |
| [TC-000976](#tc-000976) ([definition](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L3)) | `needs_client_input` | Standard Message Data Segment: Information Byte exactly at its documented maximum length (1 bytes) is accepted | Information Byte exactly at its documented maximum length (1 bytes) is accepted | [TD-TC-000976.json](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-000976.json) |
| [TC-000981](#tc-000981) ([definition](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L8)) | `needs_client_input` | Standard Message Data Segment: Terminal Identifier exactly at its documented maximum length (22 bytes) is accepted | Terminal Identifier exactly at its documented maximum length (22 bytes) is accepted | [TD-TC-000981.json](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-000981.json) |
| [TC-001006](#tc-001006) ([definition](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L33)) | `needs_client_input` | Standard Message Data Segment: Fuel Purchase Amount exactly at its documented range minimum (1-99999999) is accepted | Fuel Purchase Amount exactly at its documented range minimum (1-99999999) is accepted | [TD-TC-001006.json](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001006.json) |
| [TC-001012](#tc-001012) ([definition](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L39)) | `blocked_verification` | Standard Message Data Segment: Nonfuel Amount exactly at its documented range minimum (1-99999999) is accepted | Nonfuel Amount exactly at its documented range minimum (1-99999999) is accepted | [TD-TC-001012.json](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001012.json) |
| [TC-001602](#tc-001602) ([definition](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L629)) | `needs_client_input` | Financial Transaction Request – Message structure: Maximal field-inclusion profile request is accepted | Maximal field-inclusion profile request is accepted | [TD-TC-001602.json](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001602.json) |
| [TC-000980](#tc-000980) ([definition](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L7)) | `ready` | Standard Message Data Segment: Terminal Identifier one byte over its documented maximum length (22) | Terminal Identifier one byte over its documented maximum length (22) | [TD-TC-000980.json](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-000980.json) |
| [TC-001069](#tc-001069) ([definition](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L96)) | `needs_client_input` | Totals Data Segment: Information Byte exactly at its documented maximum length (1 bytes) is accepted | Information Byte exactly at its documented maximum length (1 bytes) is accepted | [TD-TC-001069.json](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001069.json) |
| + 2 more: [TC-001136](#tc-001136), [TC-001228](#tc-001228) | | | | |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-000990 | - | [TD-TC-000990.json line 9](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-000990.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-001046 | - | [TD-TC-001046.json line 9](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001046.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-001125 | - |  → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-000984 | - | [TD-TC-000984.json line 9](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-000984.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-001210 | - | [TD-TC-001210.json line 9](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001210.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-000976 | - | [TD-TC-000976.json line 9](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-000976.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-000981 | - | [TD-TC-000981.json line 9](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-000981.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-001006 | - | [TD-TC-001006.json line 9](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001006.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-001012 | - | [TD-TC-001012.json line 9](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001012.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-001602 | - | [TD-TC-001602.json line 9](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001602.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-000980 | - | [TD-TC-000980.json line 9](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-000980.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `AAAAAAAAAAAAAAAAAAAAAAA` | The Terminal Identifier is a placeholder |
| TC-000980 | - | test case record [test_cases.jsonl line 7](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L7) → `status` | `status` = `ready` | Marked 'ready' although the terminal is a placeholder |
| TC-001069 | - |  → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-001136 | - |  → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-001228 | - | [TD-TC-001228.json line 9](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001228.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |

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

**Test data excerpt - [TC-000990](#tc-000990), step 1, `TD-TC-000990.json` (selected fields, actual then expected):**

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

**Priority:** High · **Kind:** Test data defect · **Test cases:** 5 shown (32 in the run) · **Defect id:** D-15 (also in 20-11 (33 test cases))

<details><summary>All 32 test cases of the run with this defect (click to expand)</summary>

[TC-000976](#tc-000976), [TC-000981](#tc-000981), [TC-000988](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L15), [TC-000991](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L18), [TC-000997](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L24), [TC-001003](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L30), [TC-001006](#tc-001006), [TC-001007](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L34), [TC-001009](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L36), [TC-001012](#tc-001012), [TC-001014](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L41), [TC-001018](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L45), [TC-001019](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L46), [TC-001021](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L48), [TC-001069](#tc-001069), [TC-001074](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L101), [TC-001086](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L113), [TC-001155](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L182), [TC-001198](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L225), [TC-001220](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L247), [TC-001221](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L248), [TC-001249](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L276), [TC-001288](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L315), [TC-001340](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L367), [TC-001408](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L435), [TC-001444](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L471), [TC-001489](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L516), [TC-001523](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L550), [TC-001529](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L556), [TC-001551](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L578), [TC-001557](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L584), [TC-001577](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L604)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-000976](#tc-000976) ([definition](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L3)) | `needs_client_input` | Standard Message Data Segment: Information Byte exactly at its documented maximum length (1 bytes) is accepted | Information Byte exactly at its documented maximum length (1 bytes) is accepted | [TD-TC-000976.json](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-000976.json) |
| [TC-000981](#tc-000981) ([definition](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L8)) | `needs_client_input` | Standard Message Data Segment: Terminal Identifier exactly at its documented maximum length (22 bytes) is accepted | Terminal Identifier exactly at its documented maximum length (22 bytes) is accepted | [TD-TC-000981.json](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-000981.json) |
| [TC-001006](#tc-001006) ([definition](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L33)) | `needs_client_input` | Standard Message Data Segment: Fuel Purchase Amount exactly at its documented range minimum (1-99999999) is accepted | Fuel Purchase Amount exactly at its documented range minimum (1-99999999) is accepted | [TD-TC-001006.json](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001006.json) |
| [TC-001012](#tc-001012) ([definition](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L39)) | `blocked_verification` | Standard Message Data Segment: Nonfuel Amount exactly at its documented range minimum (1-99999999) is accepted | Nonfuel Amount exactly at its documented range minimum (1-99999999) is accepted | [TD-TC-001012.json](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001012.json) |
| [TC-001069](#tc-001069) ([definition](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L96)) | `needs_client_input` | Totals Data Segment: Information Byte exactly at its documented maximum length (1 bytes) is accepted | Information Byte exactly at its documented maximum length (1 bytes) is accepted | [TD-TC-001069.json](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001069.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-000976 | 1 | [TD-TC-000976.json line 8](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-000976.json#L8) → `Standard Message Data Segment → InformationByte` | `A` | Information Byte is not valid |
| TC-000981 | 1 | [TD-TC-000981.json line 9](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-000981.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | Terminal Identifier is not at its documented maximum length |
| TC-001006 | 1 | [TD-TC-001006.json line 18](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001006.json#L18) → `Standard Message Data Segment → FuelPurchaseAmount` | `00000001` | Fuel Purchase Amount is not valid |
| TC-001012 | 1 | [TD-TC-001012.json line 19](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001012.json#L19) → `Standard Message Data Segment → NonfuelAmount` | `00000001` | Nonfuel Amount is not valid |
| TC-001012 | 1 | test case record [test_cases.jsonl line 39](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L39) → `rule_checks LEG-NONFUEL-AMOUNT-MAX-LENGTH (step 1)` | `rule_checks LEG-NONFUEL-AMOUNT-MAX-LENGTH (step 1)` = `null` | Test data does not meet the test case's own rule check LEG-NONFUEL-AMOUNT-MAX-LENGTH |
| TC-001069 | 1 | [TD-TC-001069.json line 8](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001069.json#L8) → `Totals Data Segment → InformationByte` | `A` | Information Byte (Totals) is not valid |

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

**Test data excerpt - [TC-000976](#tc-000976), step 1, `TD-TC-000976.json` (selected fields, actual then expected):**

```jsonc
// actual - line 8
"InformationByte": "A",
// expected
"InformationByte": "A",  // D-15: A value that meets: 1 character: 'A' = not a valid code.
```

<a id="d5"></a>

## Defect 5: Optional Segment 100 fields filled with invalid values or with values whose conditions do not apply

**Priority:** High · **Kind:** Test data defect · **Test cases:** 2 shown (9 in the run) · **Defect id:** D-02 (also in 20-11 (8 test cases))

<details><summary>All 9 test cases of the run with this defect (click to expand)</summary>

[TC-000994](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L21), [TC-001000](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L27), [TC-001001](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L28), [TC-001006](#tc-001006), [TC-001007](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L34), [TC-001035](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L62), [TC-001039](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L66), [TC-001602](#tc-001602), [TC-001651](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L678)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-001006](#tc-001006) ([definition](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L33)) | `needs_client_input` | Standard Message Data Segment: Fuel Purchase Amount exactly at its documented range minimum (1-99999999) is accepted | Fuel Purchase Amount exactly at its documented range minimum (1-99999999) is accepted | [TD-TC-001006.json](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001006.json) |
| [TC-001602](#tc-001602) ([definition](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L629)) | `needs_client_input` | Financial Transaction Request – Message structure: Maximal field-inclusion profile request is accepted | Maximal field-inclusion profile request is accepted | [TD-TC-001602.json](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001602.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-001006 | 1 | [TD-TC-001006.json line 18](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001006.json#L18) → `Standard Message Data Segment → FuelPurchaseAmount` | Fuel Purchase Amount '00000001' at a general (non-petroleum) merchant | Conditional fields sent although their condition does not apply |
| TC-001602 | 1 | [TD-TC-001602.json line 16](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001602.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | `HI44P8SGB1X360YZYMLBITJ7YWRDJTXLJ3XV` | Encrypted PIN Block Data is not a DUKPT KSN + PIN block |
| TC-001602 | 1 | [TD-TC-001602.json line 24](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001602.json#L24), [TD-TC-001602.json line 17](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001602.json#L17), [TD-TC-001602.json line 18](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001602.json#L18) → `Standard Message Data Segment → LocalDateandLocalTime, PumpLaneNumber, FuelPurchaseAmount` | Local Date and Local Time '0615251430' (Element 49 identifies the date/time of a preauthorized transaction; this step is not one); Pump/Lane Number '1' at a general (non-petroleum) merchant; Fuel Purchase Amount '1' at a general (non-petroleum) merchant | Conditional fields sent although their condition does not apply |

### Expected behavior

- Send conditional fields only when their condition holds.
- A real DUKPT KSN + PIN block, or leave it empty for credit.

### Why this is a defect

- Fuel Purchase Amount '00000001' at a general (non-petroleum) merchant.
- Note: test_data_meta/TD-TC-001602.meta.json declares EncryptedPINBlockData as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). Element 33 carries a 16- to 20-byte Key Serial Number plus a 16-byte PIN block (32-36 characters); 'HI44P8SGB1X360YZYMLBITJ7YWRDJTXLJ3XV' has 36 characters.
- Local Date and Local Time '0615251430' (Element 49 identifies the date/time of a preauthorized transaction; this step is not one); Pump/Lane Number '1' at a general (non-petroleum) merchant; Fuel Purchase Amount '1' at a general (non-petroleum) merchant.

### Acceptance criteria

- Send only the conditional fields whose condition holds: no Approval Number / Local Date and Time on a new authorization, a real DUKPT KSN + PIN block (32-36 characters) or nothing in Element 33, no fuel or pump data outside petroleum.

**Specification reference (ATL105, word for word):**

- Section 12.1 Standard Message Data Segment, PDF p.225 (printed 12-8): "Identifies the local date and local time of the preauthorized transaction." ([ATL105 text line 12991](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L12991))
- Element 33 Encrypted PIN Block Data (Chapter 13), PDF p.382 (printed 13-42): "For DUKPT PIN encryption, this is a 16- to 20-byte Key Serial Number (KSN) plus a 16-byte PIN block." ([ATL105 text line 22212](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L22212))

**Test data excerpt - [TC-001006](#tc-001006), step 1, `TD-TC-001006.json` (selected fields, actual then expected):**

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

**Priority:** Medium · **Kind:** To confirm with BUYPASS / SME · **Test cases:** 1 shown (18 in the run) · **Defect id:** C-07 (also in 20-11 (18 test cases))

<details><summary>All 18 test cases of the run with this defect (click to expand)</summary>

[TC-000980](#tc-000980), [TC-000982](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L9), [TC-000983](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L10), [TC-001052](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L79), [TC-001053](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L80), [TC-001054](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L81), [TC-001596](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L623), [TC-001604](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L631), [TC-001614](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L641), [TC-001615](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L642), [TC-001616](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L643), [TC-001617](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L644), [TC-001618](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L645), [TC-001640](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L667), [TC-001653](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L680), [TC-001660](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L687), [TC-001661](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L688), [TC-001662](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L689)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-000980](#tc-000980) ([definition](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L7)) | `ready` | Standard Message Data Segment: Terminal Identifier one byte over its documented maximum length (22) | Terminal Identifier one byte over its documented maximum length (22) | [TD-TC-000980.json](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-000980.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-000980 | 1 | [TD-TC-000980.json line 9](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-000980.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `AAAAAAAAAAAAAAAAAAAAAAA` | The 'different terminal' is a generated value not set up at BUYPASS |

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

**Test data excerpt - [TC-000980](#tc-000980), step 1, `TD-TC-000980.json` (selected fields, actual then expected):**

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

**Priority:** Medium · **Kind:** Awaiting client input / run-time value · **Test cases:** 9 shown (225 in the run) · **Defect id:** I-04 (also in 20-11 (391 test cases))

<details><summary>All 225 test cases of the run with this defect (click to expand)</summary>

[TC-000974](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L1), [TC-000975](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L2), [TC-000976](#tc-000976), [TC-000977](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L4), [TC-000978](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L5), [TC-000979](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L6), [TC-000980](#tc-000980), [TC-000981](#tc-000981), [TC-000982](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L9), [TC-000983](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L10), [TC-000984](#tc-000984), [TC-000985](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L12), [TC-000986](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L13), [TC-000987](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L14), [TC-000988](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L15), [TC-000989](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L16), [TC-000990](#tc-000990), [TC-000991](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L18), [TC-000992](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L19), [TC-000993](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L20), [TC-000994](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L21), [TC-000995](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L22), [TC-000996](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L23), [TC-000997](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L24), [TC-000998](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L25), [TC-000999](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L26), [TC-001000](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L27), [TC-001001](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L28), [TC-001002](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L29), [TC-001003](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L30), [TC-001004](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L31), [TC-001005](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L32), [TC-001006](#tc-001006), [TC-001007](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L34), [TC-001008](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L35), [TC-001009](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L36), [TC-001010](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L37), [TC-001011](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L38), [TC-001012](#tc-001012), [TC-001013](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L40), [TC-001014](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L41), [TC-001015](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L42), [TC-001016](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L43), [TC-001017](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L44), [TC-001018](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L45), [TC-001019](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L46), [TC-001020](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L47), [TC-001021](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L48), [TC-001022](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L49), [TC-001023](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L50), [TC-001024](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L51), [TC-001025](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L52), [TC-001026](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L53), [TC-001027](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L54), [TC-001028](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L55), [TC-001029](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L56), [TC-001030](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L57), [TC-001031](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L58), [TC-001032](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L59), [TC-001033](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L60), [TC-001034](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L61), [TC-001035](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L62), [TC-001036](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L63), [TC-001037](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L64), [TC-001038](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L65), [TC-001039](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L66), [TC-001040](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L67), [TC-001041](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L68), [TC-001042](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L69), [TC-001043](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L70), [TC-001044](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L71), [TC-001045](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L72), [TC-001046](#tc-001046), [TC-001047](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L74), [TC-001049](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L76), [TC-001050](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L77), [TC-001051](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L78), [TC-001052](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L79), [TC-001053](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L80), [TC-001054](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L81), [TC-001055](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L82), [TC-001056](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L83), [TC-001057](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L84), [TC-001058](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L85), [TC-001059](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L86), [TC-001060](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L87), [TC-001061](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L88), [TC-001062](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L89), [TC-001063](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L90), [TC-001064](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L91), [TC-001065](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L92), [TC-001066](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L93), [TC-001209](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L236), [TC-001210](#tc-001210), [TC-001211](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L238), [TC-001212](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L239), [TC-001213](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L240), [TC-001214](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L241), [TC-001215](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L242), [TC-001216](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L243), [TC-001217](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L244), [TC-001218](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L245), [TC-001219](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L246), [TC-001220](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L247), [TC-001221](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L248), [TC-001222](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L249), [TC-001223](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L250), [TC-001224](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L251), [TC-001225](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L252), [TC-001226](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L253), [TC-001230](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L257), [TC-001231](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L258), [TC-001232](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L259), [TC-001233](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L260), [TC-001234](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L261), [TC-001235](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L262), [TC-001236](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L263), [TC-001237](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L264), [TC-001238](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L265), [TC-001424](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L451), [TC-001425](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L452), [TC-001426](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L453), [TC-001427](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L454), [TC-001428](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L455), [TC-001429](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L456), [TC-001430](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L457), [TC-001431](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L458), [TC-001432](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L459), [TC-001433](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L460), [TC-001434](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L461), [TC-001435](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L462), [TC-001436](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L463), [TC-001437](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L464), [TC-001438](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L465), [TC-001439](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L466), [TC-001440](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L467), [TC-001441](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L468), [TC-001442](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L469), [TC-001443](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L470), [TC-001444](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L471), [TC-001445](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L472), [TC-001446](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L473), [TC-001447](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L474), [TC-001448](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L475), [TC-001449](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L476), [TC-001450](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L477), [TC-001451](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L478), [TC-001452](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L479), [TC-001453](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L480), [TC-001454](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L481), [TC-001455](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L482), [TC-001456](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L483), [TC-001457](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L484), [TC-001458](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L485), [TC-001459](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L486), [TC-001460](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L487), [TC-001461](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L488), [TC-001462](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L489), [TC-001463](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L490), [TC-001464](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L491), [TC-001465](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L492), [TC-001466](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L493), [TC-001467](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L494), [TC-001468](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L495), [TC-001469](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L496), [TC-001470](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L497), [TC-001471](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L498), [TC-001472](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L499), [TC-001473](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L500), [TC-001474](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L501), [TC-001475](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L502), [TC-001476](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L503), [TC-001477](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L504), [TC-001478](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L505), [TC-001605](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L632), [TC-001639](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L666), [TC-001640](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L667), [TC-001641](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L668), [TC-001642](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L669), [TC-001643](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L670), [TC-001644](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L671), [TC-001645](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L672), [TC-001646](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L673), [TC-001647](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L674), [TC-001648](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L675), [TC-001649](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L676), [TC-001650](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L677), [TC-001651](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L678), [TC-001652](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L679), [TC-001654](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L681), [TC-001655](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L682), [TC-001656](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L683), [TC-001657](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L684), [TC-001658](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L685), [TC-001659](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L686), [TC-001660](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L687), [TC-001661](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L688), [TC-001662](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L689), [TC-001663](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L690), [TC-001664](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L691), [TC-001665](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L692), [TC-001666](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L693), [TC-001667](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L694), [TC-001668](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L695), [TC-001669](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L696), [TC-001670](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L697), [TC-001671](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L698), [TC-001672](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L699), [TC-001673](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L700), [TC-001674](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L701), [TC-001675](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L702), [TC-001676](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L703), [TC-001677](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L704), [TC-001678](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L705), [TC-001679](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L706), [TC-001680](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L707), [TC-001681](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L708), [TC-001682](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L709), [TC-001683](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L710), [TC-001684](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L711), [TC-001685](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L712), [TC-001686](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L713), [TC-001687](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L714), [TC-001688](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L715), [TC-001689](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L716)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-000990](#tc-000990) ([definition](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L17)) | `needs_client_input` | Standard Message Data Segment: Card Discretionary Block Data one byte over its documented maximum length (51) | Card Discretionary Block Data one byte over its documented maximum length (51) | [TD-TC-000990.json](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-000990.json) |
| [TC-001046](#tc-001046) ([definition](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L73)) | `needs_client_input` | Standard Message Data Segment: Segment Length one more than its rendered bytes | Segment 100 Segment Length one more than its rendered bytes | [TD-TC-001046.json](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001046.json) |
| [TC-000984](#tc-000984) ([definition](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L11)) | `needs_client_input` | Standard Message Data Segment: Prompt Code one byte over its documented maximum length (4) | Prompt Code one byte over its documented maximum length (4) | [TD-TC-000984.json](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-000984.json) |
| [TC-001210](#tc-001210) ([definition](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L237)) | `needs_client_input` | Variable Information Data Segment: Variable Information Indicator one byte over its documented maximum length (3) | Variable Information Indicator one byte over its documented maximum length (3) | [TD-TC-001210.json](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001210.json) |
| [TC-000976](#tc-000976) ([definition](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L3)) | `needs_client_input` | Standard Message Data Segment: Information Byte exactly at its documented maximum length (1 bytes) is accepted | Information Byte exactly at its documented maximum length (1 bytes) is accepted | [TD-TC-000976.json](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-000976.json) |
| [TC-000981](#tc-000981) ([definition](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L8)) | `needs_client_input` | Standard Message Data Segment: Terminal Identifier exactly at its documented maximum length (22 bytes) is accepted | Terminal Identifier exactly at its documented maximum length (22 bytes) is accepted | [TD-TC-000981.json](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-000981.json) |
| [TC-001006](#tc-001006) ([definition](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L33)) | `needs_client_input` | Standard Message Data Segment: Fuel Purchase Amount exactly at its documented range minimum (1-99999999) is accepted | Fuel Purchase Amount exactly at its documented range minimum (1-99999999) is accepted | [TD-TC-001006.json](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001006.json) |
| [TC-001012](#tc-001012) ([definition](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L39)) | `blocked_verification` | Standard Message Data Segment: Nonfuel Amount exactly at its documented range minimum (1-99999999) is accepted | Nonfuel Amount exactly at its documented range minimum (1-99999999) is accepted | [TD-TC-001012.json](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001012.json) |
| [TC-000980](#tc-000980) ([definition](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L7)) | `ready` | Standard Message Data Segment: Terminal Identifier one byte over its documented maximum length (22) | Terminal Identifier one byte over its documented maximum length (22) | [TD-TC-000980.json](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-000980.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-000990 | - | [TD-TC-000990.json line 51](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-000990.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-000990 | - | [TD-TC-000990.json line 54](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-000990.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=9BDD6CCFC3C2EE60, 9F36=1AD3, 9F37=F57376F6, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-001046 | - | [TD-TC-001046.json line 51](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001046.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-001046 | - | [TD-TC-001046.json line 54](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001046.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=6F1D5B4CA7CC2180, 9F36=9DED, 9F37=BC8BBA14, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-000984 | - | [TD-TC-000984.json line 48](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-000984.json#L48) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-000984 | - | [TD-TC-000984.json line 51](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-000984.json#L51) → `EMV Request Data Segment → EMVChipData` | `9F26=51852C6869DB235B, 9F36=F4BC, 9F37=DB45900C, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-001210 | - | [TD-TC-001210.json line 56](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001210.json#L56) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-001210 | - | [TD-TC-001210.json line 59](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001210.json#L59) → `EMV Request Data Segment → EMVChipData` | `9F26=981248349FA4D156, 9F36=4790, 9F37=C9A0D978, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-000976 | - | [TD-TC-000976.json line 51](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-000976.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-000976 | - | [TD-TC-000976.json line 54](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-000976.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=10E40F248A144726, 9F36=474D, 9F37=32180A66, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-000981 | - | [TD-TC-000981.json line 51](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-000981.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-000981 | - | [TD-TC-000981.json line 54](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-000981.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=077BCB0AACD5A10C, 9F36=1A07, 9F37=291CF6D3, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-001006 | - | [TD-TC-001006.json line 51](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001006.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-001006 | - | [TD-TC-001006.json line 54](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001006.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=D2DA1E1BF0755E0D, 9F36=4A53, 9F37=197ABC64, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-001012 | - | [TD-TC-001012.json line 51](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001012.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-001012 | - | [TD-TC-001012.json line 54](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001012.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=D32061BEEC05FFB2, 9F36=41D2, 9F37=2CFA7590, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-000980 | - | [TD-TC-000980.json line 51](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-000980.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-000980 | - | [TD-TC-000980.json line 54](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-000980.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=42B3EFDEDF06EDD1, 9F36=4BB2, 9F37=EA771E6A, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |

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

**Priority:** Medium · **Kind:** Awaiting client input / run-time value · **Test cases:** 3 shown (21 in the run) · **Defect id:** I-12 (new in this run (0 test cases in 20-11))

<details><summary>All 21 test cases of the run with this defect (click to expand)</summary>

[TC-000984](#tc-000984), [TC-000985](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L12), [TC-000986](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L13), [TC-000994](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L21), [TC-001046](#tc-001046), [TC-001047](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L74), [TC-001055](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L82), [TC-001056](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L83), [TC-001057](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L84), [TC-001597](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L624), [TC-001602](#tc-001602), [TC-001619](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L646), [TC-001620](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L647), [TC-001621](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L648), [TC-001622](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L649), [TC-001623](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L650), [TC-001641](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L668), [TC-001651](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L678), [TC-001663](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L690), [TC-001664](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L691), [TC-001665](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L692)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-001046](#tc-001046) ([definition](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L73)) | `needs_client_input` | Standard Message Data Segment: Segment Length one more than its rendered bytes | Segment 100 Segment Length one more than its rendered bytes | [TD-TC-001046.json](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001046.json) |
| [TC-000984](#tc-000984) ([definition](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L11)) | `needs_client_input` | Standard Message Data Segment: Prompt Code one byte over its documented maximum length (4) | Prompt Code one byte over its documented maximum length (4) | [TD-TC-000984.json](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-000984.json) |
| [TC-001602](#tc-001602) ([definition](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L629)) | `needs_client_input` | Financial Transaction Request – Message structure: Maximal field-inclusion profile request is accepted | Maximal field-inclusion profile request is accepted | [TD-TC-001602.json](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001602.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-001046 | 1 | [TD-TC-001046.json line 16](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001046.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | `OMU7ITM0WA8N113EGJN5BMT4LMB99V8V18GQ` | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data |
| TC-000984 | 1 | [TD-TC-000984.json line 11](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-000984.json#L11) → `Standard Message Data Segment → AccountNumber` | `5151415036705883` | Declared stand-in (awaiting_client_value): Account Number |
| TC-001602 | 1 | [TD-TC-001602.json line 16](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001602.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | `HI44P8SGB1X360YZYMLBITJ7YWRDJTXLJ3XV` | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data |

### Expected behavior

- Client to supply the value; recalculate the segment length when it is filled in.

### Why it matters

- Declared stand-in: test_data_meta/TD-TC-001046.meta.json lists EncryptedPINBlockData = 'OMU7ITM0WA8N113EGJN5BMT4LMB99V8V18GQ' as awaiting_client_value (replaced by value from the client's PIN encryption device / test key profile). The validator reported D-09 X_TD_DIFFERS_FROM_TC: Encrypted PIN Block Data is sent although the test case omits it - The test case leaves Encrypted PIN Block Data out (method awaiting_client_value), but the file sends 'OMU7ITM0WA8N113EGJN5BMT4LMB99V8V18GQ'.
- Declared stand-in: test_data_meta/TD-TC-000984.meta.json lists AccountNumber = '5151415036705883' as awaiting_client_value. The validator reported D-09 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5151415036705883'.
- Declared stand-in: test_data_meta/TD-TC-001602.meta.json lists EncryptedPINBlockData = 'HI44P8SGB1X360YZYMLBITJ7YWRDJTXLJ3XV' as awaiting_client_value (replaced by value from the client's PIN encryption device / test key profile). The validator reported D-06 X_TD_DIFFERS_FROM_TC: Encrypted PIN Block Data is sent although the test case omits it - The test case leaves Encrypted PIN Block Data out (method awaiting_client_value), but the file sends 'HI44P8SGB1X360YZYMLBITJ7YWRDJTXLJ3XV'.

### Acceptance criteria

- Client to supply the value; recalculate the segment length when it is filled in.

**Test data excerpt - [TC-001046](#tc-001046), step 1, `TD-TC-001046.json` (selected fields, actual then expected):**

```jsonc
// actual - line 16
"EncryptedPINBlockData": "OMU7ITM0WA8N113EGJN5BMT4LMB99V8V18GQ",
// expected
"EncryptedPINBlockData": "",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.; D-09: empty - 'OMU7ITM0WA8N113EGJN5BMT4LMB99V8V18GQ' is not a DUKPT KSN + PIN block; no online PIN on this credit request
```

<a id="d9"></a>

## Defect 9: Totals Request device versions are generated placeholders

**Priority:** Medium · **Kind:** Awaiting client input / run-time value · **Test cases:** 3 shown (86 in the run) · **Defect id:** I-05 (also in 20-11 (86 test cases))

<details><summary>All 86 test cases of the run with this defect (click to expand)</summary>

[TC-001067](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L94), [TC-001068](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L95), [TC-001069](#tc-001069), [TC-001070](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L97), [TC-001071](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L98), [TC-001072](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L99), [TC-001073](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L100), [TC-001074](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L101), [TC-001075](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L102), [TC-001076](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L103), [TC-001077](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L104), [TC-001078](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L105), [TC-001079](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L106), [TC-001080](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L107), [TC-001081](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L108), [TC-001082](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L109), [TC-001083](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L110), [TC-001084](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L111), [TC-001085](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L112), [TC-001086](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L113), [TC-001087](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L114), [TC-001088](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L115), [TC-001089](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L116), [TC-001090](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L117), [TC-001091](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L118), [TC-001092](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L119), [TC-001093](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L120), [TC-001094](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L121), [TC-001095](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L122), [TC-001096](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L123), [TC-001097](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L124), [TC-001098](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L125), [TC-001099](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L126), [TC-001100](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L127), [TC-001101](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L128), [TC-001102](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L129), [TC-001103](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L130), [TC-001104](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L131), [TC-001105](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L132), [TC-001106](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L133), [TC-001107](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L134), [TC-001108](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L135), [TC-001109](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L136), [TC-001110](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L137), [TC-001111](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L138), [TC-001112](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L139), [TC-001113](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L140), [TC-001114](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L141), [TC-001115](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L142), [TC-001116](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L143), [TC-001117](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L144), [TC-001118](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L145), [TC-001119](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L146), [TC-001120](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L147), [TC-001121](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L148), [TC-001122](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L149), [TC-001123](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L150), [TC-001124](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L151), [TC-001125](#tc-001125), [TC-001126](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L153), [TC-001127](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L154), [TC-001128](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L155), [TC-001129](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L156), [TC-001130](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L157), [TC-001131](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L158), [TC-001132](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L159), [TC-001133](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L160), [TC-001134](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L161), [TC-001135](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L162), [TC-001136](#tc-001136), [TC-001137](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L164), [TC-001138](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L165), [TC-001139](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L166), [TC-001140](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L167), [TC-001141](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L168), [TC-001142](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L169), [TC-001143](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L170), [TC-001144](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L171), [TC-001145](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L172), [TC-001146](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L173), [TC-001147](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L174), [TC-001690](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L717), [TC-001691](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L718), [TC-001693](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L720), [TC-001694](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L721), [TC-001695](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L722)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-001125](#tc-001125) ([definition](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L152)) | `needs_client_input` | Totals Data Segment: Card Label one byte over its documented maximum length (4) | Card Label one byte over its documented maximum length (4) | [TD-TC-001125.json](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001125.json) |
| [TC-001069](#tc-001069) ([definition](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L96)) | `needs_client_input` | Totals Data Segment: Information Byte exactly at its documented maximum length (1 bytes) is accepted | Information Byte exactly at its documented maximum length (1 bytes) is accepted | [TD-TC-001069.json](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001069.json) |
| [TC-001136](#tc-001136) ([definition](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L163)) | `needs_client_input` | Totals Data Segment: Card Type Total Count one below its documented range (00001-99999) | Card Type Total Count one below its documented range (00001-99999) | [TD-TC-001136.json](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001136.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-001125 | 1 | [TD-TC-001125.json line 5](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001125.json#L5) → `Totals Data Segment` | `4C7QT1BE, 6XSCQHWT, W6T6RW0B` | The device version fields of the Totals Request are generated values |
| TC-001069 | 1 | [TD-TC-001069.json line 5](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001069.json#L5) → `Totals Data Segment` | `4C7QT1BE, 6XSCQHWT, W6T6RW0B` | The device version fields of the Totals Request are generated values |
| TC-001136 | 1 | [TD-TC-001136.json line 5](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001136.json#L5) → `Totals Data Segment` | `4C7QT1BE, 6XSCQHWT, W6T6RW0B` | The device version fields of the Totals Request are generated values |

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

**Test data excerpt - [TC-001125](#tc-001125), step 1, `TD-TC-001125.json` (selected fields, actual then expected):**

```jsonc
// actual - line 5
"Totals Data Segment": {
// expected
"Totals Data Segment": {  // I-05: Use the versions of the certified device that runs the test.
```

<a id="d10"></a>

## Defect 10: Expected Response Code not stated for a step, or several codes accepted

**Priority:** Medium · **Kind:** Test case issue to correct · **Test cases:** 1 shown (128 in the run) · **Defect id:** C-04 (also in 20-11 (128 test cases))

<details><summary>All 128 test cases of the run with this defect (click to expand)</summary>

[TC-001069](#tc-001069), [TC-001074](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L101), [TC-001079](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L106), [TC-001083](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L110), [TC-001086](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L113), [TC-001093](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L120), [TC-001097](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L124), [TC-001102](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L129), [TC-001107](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L134), [TC-001112](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L139), [TC-001113](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L140), [TC-001115](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L142), [TC-001119](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L146), [TC-001123](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L150), [TC-001124](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L151), [TC-001126](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L153), [TC-001132](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L159), [TC-001137](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L164), [TC-001138](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L165), [TC-001140](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L167), [TC-001144](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L171), [TC-001145](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L172), [TC-001150](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L177), [TC-001155](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L182), [TC-001162](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L189), [TC-001168](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L195), [TC-001172](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L199), [TC-001175](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L202), [TC-001180](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L207), [TC-001181](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L208), [TC-001183](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L210), [TC-001188](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L215), [TC-001193](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L220), [TC-001198](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L225), [TC-001202](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L229), [TC-001203](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L230), [TC-001205](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L232), [TC-001241](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L268), [TC-001246](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L273), [TC-001247](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L274), [TC-001249](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L276), [TC-001254](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L281), [TC-001258](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L285), [TC-001263](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L290), [TC-001268](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L295), [TC-001275](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L302), [TC-001280](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L307), [TC-001281](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L308), [TC-001283](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L310), [TC-001288](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L315), [TC-001295](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L322), [TC-001301](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L328), [TC-001306](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L333), [TC-001311](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L338), [TC-001317](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L344), [TC-001322](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L349), [TC-001327](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L354), [TC-001335](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L362), [TC-001340](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L367), [TC-001345](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L372), [TC-001349](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L376), [TC-001352](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L379), [TC-001359](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L386), [TC-001363](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L390), [TC-001368](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L395), [TC-001373](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L400), [TC-001378](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L405), [TC-001379](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L406), [TC-001381](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L408), [TC-001386](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L413), [TC-001391](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L418), [TC-001395](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L422), [TC-001399](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L426), [TC-001400](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L427), [TC-001402](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L429), [TC-001408](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L435), [TC-001413](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L440), [TC-001414](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L441), [TC-001416](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L443), [TC-001420](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L447), [TC-001421](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L448), [TC-001481](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L508), [TC-001486](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L513), [TC-001487](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L514), [TC-001489](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L516), [TC-001494](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L521), [TC-001498](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L525), [TC-001503](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L530), [TC-001508](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L535), [TC-001513](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L540), [TC-001523](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L550), [TC-001529](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L556), [TC-001535](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L562), [TC-001540](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L567), [TC-001545](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L572), [TC-001551](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L578), [TC-001557](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L584), [TC-001562](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L589), [TC-001566](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L593), [TC-001571](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L598), [TC-001577](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L604), [TC-001582](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L609), [TC-001586](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L613), [TC-001591](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L618), [TC-001690](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L717), [TC-001691](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L718), [TC-001696](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L723), [TC-001697](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L724), [TC-001707](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L734), [TC-001708](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L735), [TC-001723](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L750), [TC-001724](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L751), [TC-001742](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L769), [TC-001743](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L770), [TC-001755](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L782), [TC-001756](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L783), [TC-001761](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L788), [TC-001762](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L789), [TC-001767](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L794), [TC-001768](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L795), [TC-001770](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L797), [TC-001771](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L798), [TC-001773](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L800), [TC-001774](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L801), [TC-001779](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L806), [TC-001780](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L807), [TC-001785](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L812), [TC-001786](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L813)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-001069](#tc-001069) ([definition](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L96)) | `needs_client_input` | Totals Data Segment: Information Byte exactly at its documented maximum length (1 bytes) is accepted | Information Byte exactly at its documented maximum length (1 bytes) is accepted | [TD-TC-001069.json](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001069.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-001069 | - | test case record [test_cases.jsonl line 96](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L96) → `expected_response.response_code (step 1)` | `expected_response.response_code (step 1)` = `null` | The test case accepts several Response Codes instead of one |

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

**Priority:** Medium · **Kind:** To confirm with BUYPASS / SME · **Test cases:** 1 shown (1 in the run) · **Defect id:** S-05 (also in 20-11 (1 test cases))

<details><summary>All 1 test cases of the run with this defect (click to expand)</summary>

[TC-001136](#tc-001136)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-001136](#tc-001136) ([definition](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L163)) | `needs_client_input` | Totals Data Segment: Card Type Total Count one below its documented range (00001-99999) | Card Type Total Count one below its documented range (00001-99999) | [TD-TC-001136.json](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001136.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-001136 | 1 | [TD-TC-001136.json line 20](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001136.json#L20) → `Totals Data Segment → CardTypeTotalCount` | `00000` | The totals bucket is sent with a count of 00000 |

### Expected behavior

- Confirm with BUYPASS whether a bucket with a net count of zero is omitted or sent.

### Why it matters

- Element 16 allows 00001-99999, and the category section is sent only when data occurs for a card type. A net count of 00000 suggests the bucket should not be sent at all.

### Acceptance criteria

- Confirm with BUYPASS / SME.

**Specification reference (ATL105, word for word):**

- Element 16 Card Type Total Count (Chapter 13), PDF p.375 (printed 13-35): "Valid Codes/Values: 00001–99999" ([ATL105 text line 21894](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L21894))
- Section 12.6 Totals Data Segment, PDF p.237 (printed 12-20): "Field Nos. 15–17 are sent up to a maximum of 18 times—once for each of the following card types—in the order shown and only when data occurs for a card type." ([ATL105 text line 13692](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L13692))

**Test data excerpt - [TC-001136](#tc-001136), step 1, `TD-TC-001136.json` (selected fields, actual then expected):**

```jsonc
// actual - line 20
"CardTypeTotalCount": "00000"
// expected
"CardTypeTotalCount": "00000"  // S-05: Confirm with BUYPASS whether a bucket with a net count of zero is omitted or sent.
```

<a id="d12"></a>

## Defect 12: Same request as another test case (difference only on the device / response side)

**Priority:** Medium · **Kind:** To confirm with BUYPASS / SME · **Test cases:** 1 shown (94 in the run) · **Defect id:** C-08 (also in 20-11 (94 test cases))

<details><summary>All 94 test cases of the run with this defect (click to expand)</summary>

[TC-001153](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L180), [TC-001162](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L189), [TC-001179](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L206), [TC-001180](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L207), [TC-001198](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L225), [TC-001245](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L272), [TC-001249](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L276), [TC-001279](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L306), [TC-001286](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L313), [TC-001288](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L315), [TC-001298](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L325), [TC-001314](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L341), [TC-001338](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L365), [TC-001355](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L382), [TC-001377](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L404), [TC-001378](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L405), [TC-001395](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L422), [TC-001399](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L426), [TC-001405](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L432), [TC-001410](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L437), [TC-001413](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L440), [TC-001416](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L443), [TC-001420](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L447), [TC-001485](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L512), [TC-001489](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L516), [TC-001513](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L540), [TC-001696](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L723), [TC-001699](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L726), [TC-001702](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L729), [TC-001703](#tc-001703), [TC-001704](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L731), [TC-001705](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L732), [TC-001706](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L733), [TC-001707](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L734), [TC-001713](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L740), [TC-001714](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L741), [TC-001715](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L742), [TC-001716](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L743), [TC-001717](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L744), [TC-001718](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L745), [TC-001719](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L746), [TC-001720](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L747), [TC-001721](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L748), [TC-001722](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L749), [TC-001723](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L750), [TC-001724](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L751), [TC-001729](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L756), [TC-001730](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L757), [TC-001731](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L758), [TC-001732](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L759), [TC-001733](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L760), [TC-001734](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L761), [TC-001735](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L762), [TC-001736](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L763), [TC-001737](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L764), [TC-001738](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L765), [TC-001739](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L766), [TC-001740](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L767), [TC-001741](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L768), [TC-001748](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L775), [TC-001749](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L776), [TC-001750](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L777), [TC-001751](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L778), [TC-001752](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L779), [TC-001753](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L780), [TC-001754](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L781), [TC-001755](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L782), [TC-001756](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L783), [TC-001760](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L787), [TC-001762](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L789), [TC-001763](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L790), [TC-001764](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L791), [TC-001765](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L792), [TC-001766](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L793), [TC-001767](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L794), [TC-001768](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L795), [TC-001769](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L796), [TC-001770](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L797), [TC-001771](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L798), [TC-001772](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L799), [TC-001773](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L800), [TC-001774](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L801), [TC-001775](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L802), [TC-001776](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L803), [TC-001777](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L804), [TC-001778](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L805), [TC-001779](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L806), [TC-001780](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L807), [TC-001781](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L808), [TC-001782](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L809), [TC-001783](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L810), [TC-001784](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L811), [TC-001785](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L812), [TC-001786](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L813)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-001703](#tc-001703) ([definition](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L730)) | `ready` | TransArmor Key Load Request – Message structure: Required field Terminal Identifier omitted | Required field Terminal Identifier omitted | [TD-TC-001703.json](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001703.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-001703 | 1 | TD-TC-001703.json vs TD-TC-001251.json | `expected 1 vs 1` | Same request as TC-001251 (BRDE_TS13_TC23) |

### Expected behavior

- Check the difference on the device / in the response; optionally use another card.

### Why it matters

- Apart from the Sequence Number the message is identical to TC-001251 (all segments compared). TC-001251 expects 1; this test expects 1. What makes the two tests different is not in the message sent to BUYPASS.

### Acceptance criteria

- Check the difference on the device or in the response; optionally use another card.

<a id="d13"></a>

## Defect 13: No test data generated for a host test case

**Priority:** Medium · **Kind:** Awaiting client input / run-time value · **Test cases:** 1 shown (1 in the run) · **Defect id:** I-08 (also in 20-11 (16 test cases))

<details><summary>All 1 test cases of the run with this defect (click to expand)</summary>

[TC-001227](#tc-001227)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-001227](#tc-001227) ([definition](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L254)) | `blocked_no_test_data` | Variable Information Data Segment: Variable Information Length one more than the length of Variable Information | Variable Information Length one more than the length of Variable Information |  |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-001227 | - | test case record [test_cases.jsonl line 254](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L254) → `test_data_file` | `test_data_file` = `null` | No test data was generated for this host test case |

### Expected behavior

- Generate the test data once the missing input is available.

### Why it matters

- The test case sends a message to BUYPASS (EMV Financial Transaction Request) but has no test data file (status blocked_no_test_data).

### Acceptance criteria

- Generate the test data when the missing input is available.

<a id="d14"></a>

## Defect 14: Expiry format for stored credentials (entry mode 10) not stated

**Priority:** Medium · **Kind:** To confirm with BUYPASS / SME · **Test cases:** 1 shown (2 in the run) · **Defect id:** S-01 (also in 20-11 (2 test cases))

<details><summary>All 2 test cases of the run with this defect (click to expand)</summary>

[TC-001228](#tc-001228), [TC-001229](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L256)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-001228](#tc-001228) ([definition](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L255)) | `requires_review` | Variable Information Data Segment: POS Additional Information Indicator - Initial/Credential on File Indicator (Sub Table 08): code 'X' outside its documented valid codes I/C | Table 032 POS Additional Information Indicator - Initial/Credential on File Indicator (Sub Table 08): code 'X' outside its documented valid codes I/C | [TD-TC-001228.json](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001228.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-001228 | - | Card Discretionary Block Data (entry mode 10 steps) | `1229` | Expiry format for stored credentials is not stated |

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

**Priority:** Low · **Kind:** Citation issue · **Test cases:** 15 shown (805 in the run) · **Defect id:** Q-01 (also in 20-11 (1,027 test cases))

<details><summary>All 805 test cases of the run with this defect (click to expand)</summary>

[TC-000974](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L1), [TC-000975](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L2), [TC-000976](#tc-000976), [TC-000977](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L4), [TC-000978](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L5), [TC-000979](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L6), [TC-000980](#tc-000980), [TC-000981](#tc-000981), [TC-000982](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L9), [TC-000983](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L10), [TC-000984](#tc-000984), [TC-000985](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L12), [TC-000986](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L13), [TC-000987](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L14), [TC-000988](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L15), [TC-000989](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L16), [TC-000990](#tc-000990), [TC-000991](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L18), [TC-000992](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L19), [TC-000993](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L20), [TC-000994](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L21), [TC-000995](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L22), [TC-000996](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L23), [TC-000997](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L24), [TC-000998](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L25), [TC-000999](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L26), [TC-001000](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L27), [TC-001001](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L28), [TC-001002](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L29), [TC-001003](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L30), [TC-001004](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L31), [TC-001005](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L32), [TC-001006](#tc-001006), [TC-001007](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L34), [TC-001008](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L35), [TC-001009](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L36), [TC-001010](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L37), [TC-001011](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L38), [TC-001012](#tc-001012), [TC-001013](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L40), [TC-001014](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L41), [TC-001015](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L42), [TC-001016](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L43), [TC-001017](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L44), [TC-001018](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L45), [TC-001019](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L46), [TC-001020](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L47), [TC-001021](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L48), [TC-001022](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L49), [TC-001023](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L50), [TC-001024](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L51), [TC-001025](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L52), [TC-001026](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L53), [TC-001027](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L54), [TC-001028](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L55), [TC-001029](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L56), [TC-001030](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L57), [TC-001031](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L58), [TC-001032](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L59), [TC-001033](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L60), [TC-001034](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L61), [TC-001035](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L62), [TC-001036](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L63), [TC-001037](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L64), [TC-001038](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L65), [TC-001039](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L66), [TC-001040](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L67), [TC-001041](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L68), [TC-001042](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L69), [TC-001043](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L70), [TC-001044](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L71), [TC-001045](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L72), [TC-001046](#tc-001046), [TC-001047](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L74), [TC-001049](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L76), [TC-001050](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L77), [TC-001051](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L78), [TC-001052](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L79), [TC-001053](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L80), [TC-001054](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L81), [TC-001055](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L82), [TC-001056](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L83), [TC-001057](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L84), [TC-001058](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L85), [TC-001059](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L86), [TC-001060](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L87), [TC-001061](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L88), [TC-001062](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L89), [TC-001063](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L90), [TC-001064](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L91), [TC-001065](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L92), [TC-001066](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L93), [TC-001067](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L94), [TC-001068](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L95), [TC-001069](#tc-001069), [TC-001070](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L97), [TC-001071](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L98), [TC-001072](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L99), [TC-001073](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L100), [TC-001074](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L101), [TC-001075](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L102), [TC-001076](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L103), [TC-001077](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L104), [TC-001078](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L105), [TC-001079](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L106), [TC-001080](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L107), [TC-001081](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L108), [TC-001082](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L109), [TC-001083](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L110), [TC-001084](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L111), [TC-001085](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L112), [TC-001086](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L113), [TC-001087](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L114), [TC-001088](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L115), [TC-001089](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L116), [TC-001090](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L117), [TC-001091](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L118), [TC-001092](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L119), [TC-001093](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L120), [TC-001094](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L121), [TC-001095](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L122), [TC-001096](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L123), [TC-001097](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L124), [TC-001098](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L125), [TC-001099](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L126), [TC-001100](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L127), [TC-001101](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L128), [TC-001102](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L129), [TC-001103](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L130), [TC-001104](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L131), [TC-001105](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L132), [TC-001106](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L133), [TC-001107](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L134), [TC-001108](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L135), [TC-001109](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L136), [TC-001110](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L137), [TC-001111](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L138), [TC-001112](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L139), [TC-001113](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L140), [TC-001114](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L141), [TC-001115](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L142), [TC-001116](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L143), [TC-001117](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L144), [TC-001118](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L145), [TC-001119](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L146), [TC-001120](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L147), [TC-001121](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L148), [TC-001122](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L149), [TC-001123](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L150), [TC-001124](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L151), [TC-001125](#tc-001125), [TC-001126](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L153), [TC-001127](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L154), [TC-001128](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L155), [TC-001129](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L156), [TC-001130](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L157), [TC-001131](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L158), [TC-001132](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L159), [TC-001133](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L160), [TC-001134](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L161), [TC-001135](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L162), [TC-001136](#tc-001136), [TC-001137](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L164), [TC-001138](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L165), [TC-001139](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L166), [TC-001140](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L167), [TC-001141](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L168), [TC-001142](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L169), [TC-001143](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L170), [TC-001144](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L171), [TC-001145](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L172), [TC-001146](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L173), [TC-001147](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L174), [TC-001148](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L175), [TC-001149](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L176), [TC-001150](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L177), [TC-001151](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L178), [TC-001152](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L179), [TC-001153](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L180), [TC-001154](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L181), [TC-001155](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L182), [TC-001156](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L183), [TC-001157](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L184), [TC-001158](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L185), [TC-001159](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L186), [TC-001160](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L187), [TC-001161](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L188), [TC-001162](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L189), [TC-001163](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L190), [TC-001164](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L191), [TC-001165](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L192), [TC-001166](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L193), [TC-001167](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L194), [TC-001168](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L195), [TC-001169](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L196), [TC-001170](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L197), [TC-001171](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L198), [TC-001172](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L199), [TC-001173](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L200), [TC-001174](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L201), [TC-001175](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L202), [TC-001176](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L203), [TC-001177](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L204), [TC-001178](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L205), [TC-001179](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L206), [TC-001180](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L207), [TC-001181](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L208), [TC-001182](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L209), [TC-001183](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L210), [TC-001184](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L211), [TC-001185](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L212), [TC-001186](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L213), [TC-001187](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L214), [TC-001188](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L215), [TC-001189](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L216), [TC-001190](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L217), [TC-001191](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L218), [TC-001192](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L219), [TC-001193](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L220), [TC-001194](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L221), [TC-001195](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L222), [TC-001196](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L223), [TC-001197](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L224), [TC-001198](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L225), [TC-001199](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L226), [TC-001200](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L227), [TC-001201](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L228), [TC-001202](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L229), [TC-001203](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L230), [TC-001204](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L231), [TC-001205](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L232), [TC-001206](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L233), [TC-001207](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L234), [TC-001208](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L235), [TC-001209](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L236), [TC-001210](#tc-001210), [TC-001211](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L238), [TC-001212](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L239), [TC-001213](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L240), [TC-001214](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L241), [TC-001215](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L242), [TC-001216](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L243), [TC-001217](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L244), [TC-001218](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L245), [TC-001219](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L246), [TC-001220](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L247), [TC-001221](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L248), [TC-001222](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L249), [TC-001223](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L250), [TC-001224](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L251) and 555 more - every one is in [Defects_in_the_run.csv](Defects_in_the_run.csv)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-000990](#tc-000990) ([definition](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L17)) | `needs_client_input` | Standard Message Data Segment: Card Discretionary Block Data one byte over its documented maximum length (51) | Card Discretionary Block Data one byte over its documented maximum length (51) | [TD-TC-000990.json](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-000990.json) |
| [TC-001046](#tc-001046) ([definition](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L73)) | `needs_client_input` | Standard Message Data Segment: Segment Length one more than its rendered bytes | Segment 100 Segment Length one more than its rendered bytes | [TD-TC-001046.json](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001046.json) |
| [TC-001125](#tc-001125) ([definition](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L152)) | `needs_client_input` | Totals Data Segment: Card Label one byte over its documented maximum length (4) | Card Label one byte over its documented maximum length (4) | [TD-TC-001125.json](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001125.json) |
| [TC-000984](#tc-000984) ([definition](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L11)) | `needs_client_input` | Standard Message Data Segment: Prompt Code one byte over its documented maximum length (4) | Prompt Code one byte over its documented maximum length (4) | [TD-TC-000984.json](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-000984.json) |
| [TC-001210](#tc-001210) ([definition](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L237)) | `needs_client_input` | Variable Information Data Segment: Variable Information Indicator one byte over its documented maximum length (3) | Variable Information Indicator one byte over its documented maximum length (3) | [TD-TC-001210.json](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001210.json) |
| [TC-000976](#tc-000976) ([definition](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L3)) | `needs_client_input` | Standard Message Data Segment: Information Byte exactly at its documented maximum length (1 bytes) is accepted | Information Byte exactly at its documented maximum length (1 bytes) is accepted | [TD-TC-000976.json](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-000976.json) |
| [TC-000981](#tc-000981) ([definition](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L8)) | `needs_client_input` | Standard Message Data Segment: Terminal Identifier exactly at its documented maximum length (22 bytes) is accepted | Terminal Identifier exactly at its documented maximum length (22 bytes) is accepted | [TD-TC-000981.json](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-000981.json) |
| [TC-001006](#tc-001006) ([definition](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L33)) | `needs_client_input` | Standard Message Data Segment: Fuel Purchase Amount exactly at its documented range minimum (1-99999999) is accepted | Fuel Purchase Amount exactly at its documented range minimum (1-99999999) is accepted | [TD-TC-001006.json](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001006.json) |
| [TC-001012](#tc-001012) ([definition](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L39)) | `blocked_verification` | Standard Message Data Segment: Nonfuel Amount exactly at its documented range minimum (1-99999999) is accepted | Nonfuel Amount exactly at its documented range minimum (1-99999999) is accepted | [TD-TC-001012.json](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001012.json) |
| [TC-001602](#tc-001602) ([definition](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L629)) | `needs_client_input` | Financial Transaction Request – Message structure: Maximal field-inclusion profile request is accepted | Maximal field-inclusion profile request is accepted | [TD-TC-001602.json](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001602.json) |
| [TC-000980](#tc-000980) ([definition](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L7)) | `ready` | Standard Message Data Segment: Terminal Identifier one byte over its documented maximum length (22) | Terminal Identifier one byte over its documented maximum length (22) | [TD-TC-000980.json](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-000980.json) |
| [TC-001069](#tc-001069) ([definition](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L96)) | `needs_client_input` | Totals Data Segment: Information Byte exactly at its documented maximum length (1 bytes) is accepted | Information Byte exactly at its documented maximum length (1 bytes) is accepted | [TD-TC-001069.json](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001069.json) |
| + 3 more: [TC-001136](#tc-001136), [TC-001703](#tc-001703), [TC-001227](#tc-001227) | | | | |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-000990 | - | test case record [test_cases.jsonl line 17](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L17) → `spec_basis[0]` | `spec_basis[0]` = `p.None: "Card Discretionary Block Data: AN max 51"` | The citation of the rule gives no ATL105 page |
| TC-001046 | - | test case record [test_cases.jsonl line 73](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L73) → `spec_basis[0]` | `spec_basis[0]` = `p.None: "Identifies the length of the segment in which it appears."` | The citation of the rule gives no ATL105 page |
| TC-001125 | - | test case record [test_cases.jsonl line 152](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L152) → `spec_basis[0]` | `spec_basis[0]` = `p.None: "Card Label: AN max 4"` | The citation of the rule gives no ATL105 page |
| TC-000984 | - | test case record [test_cases.jsonl line 11](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L11) → `spec_basis[0]` | `spec_basis[0]` = `p.None: "Prompt Code: AN max 4"` | The citation of the rule gives no ATL105 page |
| TC-001210 | - | test case record [test_cases.jsonl line 237](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L237) → `spec_basis[0]` | `spec_basis[0]` = `p.None: "Variable Information Indicator: AN max 3"` | The citation of the rule gives no ATL105 page |
| TC-000976 | - | test case record [test_cases.jsonl line 3](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L3) → `spec_basis[0]` | `spec_basis[0]` = `p.None: "Information Byte: AN max 1"` | The citation of the rule gives no ATL105 page |
| TC-000981 | - | test case record [test_cases.jsonl line 8](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L8) → `spec_basis[0]` | `spec_basis[0]` = `p.None: "Terminal Identifier: AN max 22"` | The citation of the rule gives no ATL105 page |
| TC-001006 | - | test case record [test_cases.jsonl line 33](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L33) → `spec_basis[0]` | `spec_basis[0]` = `p.None: "Valid Codes/Values: 1-99999999"` | The citation of the rule gives no ATL105 page |
| TC-001012 | - | test case record [test_cases.jsonl line 39](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L39) → `spec_basis[0]` | `spec_basis[0]` = `p.None: "Valid Codes/Values: 1-99999999"` | The citation of the rule gives no ATL105 page |
| TC-001602 | - | test case record [test_cases.jsonl line 629](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L629) → `spec_basis[0]` | `spec_basis[0]` = `p.None: "maximal"` | The citation of the rule gives no ATL105 page |
| TC-000980 | - | test case record [test_cases.jsonl line 7](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L7) → `spec_basis[0]` | `spec_basis[0]` = `p.None: "Terminal Identifier: AN max 22"` | The citation of the rule gives no ATL105 page |
| TC-001069 | - | test case record [test_cases.jsonl line 96](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L96) → `spec_basis[0]` | `spec_basis[0]` = `p.None: "Information Byte: AN max 1"` | The citation of the rule gives no ATL105 page |
| TC-001136 | - | test case record [test_cases.jsonl line 163](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L163) → `spec_basis[0]` | `spec_basis[0]` = `p.None: "Valid Codes/Values: 00001-99999"` | The citation of the rule gives no ATL105 page |
| TC-001703 | - | test case record [test_cases.jsonl line 730](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L730) → `spec_basis[0]` | `spec_basis[0]` = `p.None: "Terminal Identifier: AN max 22"` | The citation of the rule gives no ATL105 page |
| TC-001227 | - | test case record [test_cases.jsonl line 254](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L254) → `spec_basis[0]` | `spec_basis[0]` = p.None: "Identifies the length of Variable Information (Element No. 113) in the Variable Information Data Segment." | The citation of the rule gives no ATL105 page |

### Expected behavior

- Cite the Chapter 13 page of the element and quote its ATL105 text word for word.

### Why it matters

- The spec_basis entry quotes "Card Discretionary Block Data: AN max 51" with page = null, so it cannot be traced to ATL105. The text is a summary of the element's attributes, not an ATL105 sentence.

**BA explanation:** "Some quotes the generator wrote into the test cases cite the wrong page, give no page, or are not ATL105 text. They do not change the request, but a reviewer following the citation will not find the rule."

### Acceptance criteria

- Every spec_basis quote is ATL105 text, word for word, on the cited page and about this transaction.

<a id="not-defects"></a>

## Not defects (shown so they are not raised again)

One row per kind of finding with its first example; each test case section below lists its own.

| Kind | Finding (first example) | Test cases | Actual | Where | Why it is correct |
|---|---|---|---|---|---|
| Intended violation of a negative test (correct) | Card Discretionary Block Data is not valid | [TC-000990](#tc-000990) | `AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA` | [TD-TC-000990.json line 15](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-000990.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `A value that meets: AN, variable length 51.`). |
| Intended violation of a negative test (correct) | Segment Length is not valid | [TC-001046](#tc-001046) | `140` | [TD-TC-001046.json line 7](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001046.json#L7) → `Standard Message Data Segment → SegmentLength` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `139`). |
| Intended violation of a negative test (correct) | Segment 105 length is counted with the wrong separators and label width | [TC-001125](#tc-001125), [TC-001136](#tc-001136) | `089` | [TD-TC-001125.json line 7](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001125.json#L7) → `Totals Data Segment → SegmentLength` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `088`). |
| Intended violation of a negative test (correct) | Card Label (Element 13) is not 4 characters | [TC-001125](#tc-001125) | `'AAAAA'` | [TD-TC-001125.json line 20](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001125.json#L20) → `Totals Data Segment → CardLabel` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `'AAAAA' (AAAAA followed by -1 spaces)`). |
| Intended violation of a negative test (correct) | Card Label (Totals) is not valid | [TC-001125](#tc-001125) | `AAAAA` | [TD-TC-001125.json line 20](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001125.json#L20) → `Totals Data Segment → CardLabel` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.`). |
| Intended violation of a negative test (correct) | Prompt Code is not valid | [TC-000984](#tc-000984) | `AAAAA` | [TD-TC-000984.json line 10](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-000984.json#L10) → `Standard Message Data Segment → PromptCode` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `A value that meets: Transaction Type 'A' = Account Verification; Card Type 'AAAA' = see Appendix E.`). |
| Intended violation of a negative test (correct) | Table 005 value is not valid | [TC-001210](#tc-001210) | `2` | [TD-TC-001210.json line 27](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001210.json#L27) → `Variable Information Data Segment → VariableInformationSection[3]` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `A valid code.`). |
| Intended violation of a negative test (correct) | Variable Information Indicator 'AAAA' is not an ATL105 table ID | [TC-001210](#tc-001210) | `AAAA` | [TD-TC-001210.json line 27](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001210.json#L27) → `Variable Information Data Segment → VariableInformationSection[0]` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `A valid table ID.`). |
| Intended violation of a negative test (correct) | Terminal Identifier is not valid | [TC-000980](#tc-000980) | `AAAAAAAAAAAAAAAAAAAAAAA` | [TD-TC-000980.json line 9](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-000980.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `A value that meets: Device Type 'AA' + State Code 'AA' (not in Appendix D) + Merchant Number and Device Number 'AAAAAAAAAAAAAAAAAAA'.`). |

<a id="test-data"></a>

## Test data - actual and expected, per test case

For each test case: its findings (actual value, where it is, what it should be), the test data as delivered (click to expand) and the expected test data - the same file with every change; each changed line ends with a `//` comment naming the defect id. Values in `<...>` must come from the client, BUYPASS or the previous response.

<a id="tc-000990"></a>

### TC-000990 (BRDE_TS1_TC17) - Card Discretionary Block Data one byte over its documented maximum length (51)

**Test name:** Standard Message Data Segment: Card Discretionary Block Data one byte over its documented maximum length (51). **What the test does:** step 1 sends `0020` (POS Purchase/Capture), expected Response Code `1`.

**Status:** `needs_client_input` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 17](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L17) · **Every field against ATL105:** [Result_MD_Folder/TC-000990.md](Result_MD_Folder/TC-000990.md) · **Step-by-step guide:** [TC-000990-Manual-Validation.md](Manual%20Validation/TC-000990-Manual-Validation.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Account Number is not valid | Test data defect | `TOTALS REQUEST` | [TD-TC-000990.json line 14](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-000990.json#L14) → `Standard Message Data Segment → AccountNumber` | A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule). |
| Q-01 | The citation of the rule gives no ATL105 page | Citation issue | `spec_basis[0]` = `p.None: "Card Discretionary Block Data: AN max 51"` | test case record [test_cases.jsonl line 17](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L17) → `spec_basis[0]` | Cite the Chapter 13 page of the element and quote its ATL105 text word for word. |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-000990.json line 51](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-000990.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=9BDD6CCFC3C2EE60, 9F36=1AD3, 9F37=F57376F6, 95=8000008000` | [TD-TC-000990.json line 54](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-000990.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-000990.json line 9](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-000990.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| N-01 | Card Discretionary Block Data is not valid | Intended violation of a negative test (correct) | `AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA` | [TD-TC-000990.json line 15](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-000990.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `A value that meets: AN, variable length 51.`). |

<details><summary>Test data - actual, step 1: TD-TC-000990.json (click to expand)</summary>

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
      "SequenceNumber": "009901",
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

<details open><summary>Test data - expected, step 1: TD-TC-000990.json (changed lines end with //)</summary>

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
      "SequenceNumber": "009901",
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

<a id="tc-001046"></a>

### TC-001046 (BRDE_TS1_TC93) - Segment 100 Segment Length one more than its rendered bytes

**Test name:** Standard Message Data Segment: Segment Length one more than its rendered bytes. **What the test does:** step 1 sends `0020` (POS Purchase/Capture), expected Response Code `1`.

**Status:** `needs_client_input` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 73](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L73) · **Every field against ATL105:** [Result_MD_Folder/TC-001046.md](Result_MD_Folder/TC-001046.md) · **Step-by-step guide:** [TC-001046-Manual-Validation.md](Manual%20Validation/TC-001046-Manual-Validation.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Approval Number is not valid | Test data defect | `0CI2N6` | [TD-TC-001046.json line 23](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001046.json#L23) → `Standard Message Data Segment → ApprovalNumber` | A value that meets: Not sent on a purchase. |
| D-09 | Encrypted PIN Block Data is not a DUKPT KSN + PIN block | Test data defect | `OMU7ITM0WA8N113EGJN5BMT4LMB99V8V18GQ` | [TD-TC-001046.json line 16](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001046.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | A real DUKPT KSN + PIN block, or leave it empty for credit. |
| Q-01 | The citation of the rule gives no ATL105 page | Citation issue | `spec_basis[0]` = `p.None: "Identifies the length of the segment in which it appears."` | test case record [test_cases.jsonl line 73](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L73) → `spec_basis[0]` | Cite the Chapter 13 page of the element and quote its ATL105 text word for word. |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-001046.json line 51](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001046.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=6F1D5B4CA7CC2180, 9F36=9DED, 9F37=BC8BBA14, 95=8000008000` | [TD-TC-001046.json line 54](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001046.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-001046.json line 9](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001046.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data | Awaiting client input / run-time value | `OMU7ITM0WA8N113EGJN5BMT4LMB99V8V18GQ` | [TD-TC-001046.json line 16](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001046.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| N-01 | Segment Length is not valid | Intended violation of a negative test (correct) | `140` | [TD-TC-001046.json line 7](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001046.json#L7) → `Standard Message Data Segment → SegmentLength` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `139`). |

<details><summary>Test data - actual, step 1: TD-TC-001046.json (click to expand)</summary>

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
      "EncryptedPINBlockData": "OMU7ITM0WA8N113EGJN5BMT4LMB99V8V18GQ",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "010461",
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

<details open><summary>Test data - expected, step 1: TD-TC-001046.json (changed lines end with //)</summary>

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "140",  // N-01: different from step None ('139') on purpose - the rule this negative test breaks; keep; I-01/D-09: recalculate: 090 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "020"
      },
      "AccountNumber": "5147295465216009",
      "CardDiscretionaryBlockData": "310920107515544",
      "EncryptedPINBlockData": "",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.; D-09: empty - 'OMU7ITM0WA8N113EGJN5BMT4LMB99V8V18GQ' is not a DUKPT KSN + PIN block; no online PIN on this credit request
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "010461",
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

<a id="tc-001125"></a>

### TC-001125 (BRDE_TS6_TC15) - Card Label one byte over its documented maximum length (4)

**Test name:** Totals Data Segment: Card Label one byte over its documented maximum length (4). **What the test does:** step 1 sends `` (?), expected Response Code `1`.

**Status:** `needs_client_input` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 152](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L152) · **Every field against ATL105:** [Result_MD_Folder/TC-001125.md](Result_MD_Folder/TC-001125.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Card Type Total Count (Totals) is not valid | Test data defect | `` | [TD-TC-001125.json line 5](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001125.json#L5) → `Totals Data Segment → CardTypeTotalCount` | A value that meets: Required. |
| D-09 | Card Type Total Amount (Totals) is not valid | Test data defect | `` | [TD-TC-001125.json line 5](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001125.json#L5) → `Totals Data Segment → CardTypeTotalAmount` | A value that meets: Required. |
| Q-01 | The citation of the rule gives no ATL105 page | Citation issue | `spec_basis[0]` = `p.None: "Card Label: AN max 4"` | test case record [test_cases.jsonl line 152](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L152) → `spec_basis[0]` | Cite the Chapter 13 page of the element and quote its ATL105 text word for word. |
| I-05 | The device version fields of the Totals Request are generated values | Awaiting client input / run-time value | `4C7QT1BE, 6XSCQHWT, W6T6RW0B` | [TD-TC-001125.json line 5](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001125.json#L5) → `Totals Data Segment` | Use the versions of the certified device that runs the test. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` |  → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| N-01 | Segment 105 length is counted with the wrong separators and label width | Intended violation of a negative test (correct) | `089` | [TD-TC-001125.json line 7](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001125.json#L7) → `Totals Data Segment → SegmentLength` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `088`). |
| N-01 | Card Label (Element 13) is not 4 characters | Intended violation of a negative test (correct) | `'AAAAA'` | [TD-TC-001125.json line 20](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001125.json#L20) → `Totals Data Segment → CardLabel` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `'AAAAA' (AAAAA followed by -1 spaces)`). |
| N-01 | Card Label (Totals) is not valid | Intended violation of a negative test (correct) | `AAAAA` | [TD-TC-001125.json line 20](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001125.json#L20) → `Totals Data Segment → CardLabel` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.`). |

<details><summary>Test data - actual, step 1: TD-TC-001125.json (click to expand)</summary>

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
      "SequenceNumber": "011251",
      "CurrencyCode": "840",
      "GrandTotal": "00000000",
      "CardLabel": "AAAAA"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-001125.json (changed lines end with //)</summary>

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
      "SequenceNumber": "011251",
      "CurrencyCode": "840",
      "GrandTotal": "00000000",
      "CardLabel": "AAAAA"  // N-01: different from step None (''AAAAA' (AAAAA followed by -1 spaces)') on purpose - the rule this negative test breaks; keep; N-01: different from step None ('A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.') on purpose - the rule this negative test breaks; keep
    }
  }
}
```

</details>

<a id="tc-000984"></a>

### TC-000984 (BRDE_TS1_TC25) - Prompt Code one byte over its documented maximum length (4)

**Test name:** Standard Message Data Segment: Prompt Code one byte over its documented maximum length (4). **What the test does:** step 1 sends `AAAAA` (Account Verification), expected Response Code `1`.

**Status:** `needs_client_input` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 11](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L11) · **Every field against ATL105:** [Result_MD_Folder/TC-000984.md](Result_MD_Folder/TC-000984.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-13 | Card Discretionary Block Data is not valid | Test data defect | `1029` | [TD-TC-000984.json line 12](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-000984.json#L12) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `CardDiscretionaryBlockData` = the card's Track 2 data after the '=' (expiry YYMM + 3-digit service code + discretionary data) from the client's test card - or a keyed entry mode if only the expiry is known. |
| Q-01 | The citation of the rule gives no ATL105 page | Citation issue | `spec_basis[0]` = `p.None: "Prompt Code: AN max 4"` | test case record [test_cases.jsonl line 11](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L11) → `spec_basis[0]` | Cite the Chapter 13 page of the element and quote its ATL105 text word for word. |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-000984.json line 48](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-000984.json#L48) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=51852C6869DB235B, 9F36=F4BC, 9F37=DB45900C, 95=8000008000` | [TD-TC-000984.json line 51](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-000984.json#L51) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-000984.json line 9](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-000984.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5151415036705883` | [TD-TC-000984.json line 11](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-000984.json#L11) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| N-01 | Prompt Code is not valid | Intended violation of a negative test (correct) | `AAAAA` | [TD-TC-000984.json line 10](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-000984.json#L10) → `Standard Message Data Segment → PromptCode` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `A value that meets: Transaction Type 'A' = Account Verification; Card Type 'AAAA' = see Appendix E.`). |

<details><summary>Test data - actual, step 1: TD-TC-000984.json (click to expand)</summary>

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
      "SequenceNumber": "009841",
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

<details open><summary>Test data - expected, step 1: TD-TC-000984.json (changed lines end with //)</summary>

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
      "SequenceNumber": "009841",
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

<a id="tc-001210"></a>

### TC-001210 (BRDE_TS10_TC1) - Variable Information Indicator one byte over its documented maximum length (3)

**Test name:** Variable Information Data Segment: Variable Information Indicator one byte over its documented maximum length (3). **What the test does:** step 1 sends `0020` (POS Purchase/Capture), expected Response Code `1`.

**Status:** `needs_client_input` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 237](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L237) · **Every field against ATL105:** [Result_MD_Folder/TC-001210.md](Result_MD_Folder/TC-001210.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-13 | Card Discretionary Block Data is not valid | Test data defect | `0331` | [TD-TC-001210.json line 15](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001210.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `CardDiscretionaryBlockData` = the card's Track 2 data after the '=' (expiry YYMM + 3-digit service code + discretionary data) from the client's test card - or a keyed entry mode if only the expiry is known. |
| Q-01 | The citation of the rule gives no ATL105 page | Citation issue | `spec_basis[0]` = `p.None: "Variable Information Indicator: AN max 3"` | test case record [test_cases.jsonl line 237](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L237) → `spec_basis[0]` | Cite the Chapter 13 page of the element and quote its ATL105 text word for word. |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-001210.json line 56](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001210.json#L56) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=981248349FA4D156, 9F36=4790, 9F37=C9A0D978, 95=8000008000` | [TD-TC-001210.json line 59](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001210.json#L59) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-001210.json line 9](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001210.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| N-01 | Table 005 value is not valid | Intended violation of a negative test (correct) | `2` | [TD-TC-001210.json line 27](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001210.json#L27) → `Variable Information Data Segment → VariableInformationSection[3]` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `A valid code.`). |
| N-01 | Variable Information Indicator 'AAAA' is not an ATL105 table ID | Intended violation of a negative test (correct) | `AAAA` | [TD-TC-001210.json line 27](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001210.json#L27) → `Variable Information Data Segment → VariableInformationSection[0]` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `A valid table ID.`). |

<details><summary>Test data - actual, step 1: TD-TC-001210.json (click to expand)</summary>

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
      "SequenceNumber": "012101",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "050",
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
          "VariableInformationLength": "001",
          "VariableInformation": "2"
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

<details open><summary>Test data - expected, step 1: TD-TC-001210.json (changed lines end with //)</summary>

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
      "SequenceNumber": "012101",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "050",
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
          "VariableInformationLength": "001",
          "VariableInformation": "2"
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

<a id="tc-000976"></a>

### TC-000976 (BRDE_TS1_TC7) - Information Byte exactly at its documented maximum length (1 bytes) is accepted

**Test name:** Standard Message Data Segment: Information Byte exactly at its documented maximum length (1 bytes) is accepted. **What the test does:** step 1 sends `0020` (POS Purchase/Capture), expected Response Code `0`.

**Status:** `needs_client_input` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 3](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L3) · **Every field against ATL105:** [Result_MD_Folder/TC-000976.md](Result_MD_Folder/TC-000976.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-15 | Information Byte is not valid | Test data defect | `A` | [TD-TC-000976.json line 8](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-000976.json#L8) → `Standard Message Data Segment → InformationByte` | A value that meets: 1 character: 'A' = not a valid code. |
| Q-01 | The citation of the rule gives no ATL105 page | Citation issue | `spec_basis[0]` = `p.None: "Information Byte: AN max 1"` | test case record [test_cases.jsonl line 3](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L3) → `spec_basis[0]` | Cite the Chapter 13 page of the element and quote its ATL105 text word for word. |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-000976.json line 51](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-000976.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=10E40F248A144726, 9F36=474D, 9F37=32180A66, 95=8000008000` | [TD-TC-000976.json line 54](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-000976.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-000976.json line 9](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-000976.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |

<details><summary>Test data - actual, step 1: TD-TC-000976.json (click to expand)</summary>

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
      "SequenceNumber": "009761",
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

<details open><summary>Test data - expected, step 1: TD-TC-000976.json (changed lines end with //)</summary>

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
      "SequenceNumber": "009761",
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

<a id="tc-000981"></a>

### TC-000981 (BRDE_TS1_TC14) - Terminal Identifier exactly at its documented maximum length (22 bytes) is accepted

**Test name:** Standard Message Data Segment: Terminal Identifier exactly at its documented maximum length (22 bytes) is accepted. **What the test does:** step 1 sends `0020` (POS Purchase/Capture), expected Response Code `0`.

**Status:** `needs_client_input` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 8](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L8) · **Every field against ATL105:** [Result_MD_Folder/TC-000981.md](Result_MD_Folder/TC-000981.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-15 | Terminal Identifier is not at its documented maximum length | Test data defect | `JX41894821001` | [TD-TC-000981.json line 9](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-000981.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | A valid Terminal Identifier of exactly 22 characters, or drop the test if no such value can be approved. |
| Q-01 | The citation of the rule gives no ATL105 page | Citation issue | `spec_basis[0]` = `p.None: "Terminal Identifier: AN max 22"` | test case record [test_cases.jsonl line 8](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L8) → `spec_basis[0]` | Cite the Chapter 13 page of the element and quote its ATL105 text word for word. |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-000981.json line 51](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-000981.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=077BCB0AACD5A10C, 9F36=1A07, 9F37=291CF6D3, 95=8000008000` | [TD-TC-000981.json line 54](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-000981.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-000981.json line 9](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-000981.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |

<details><summary>Test data - actual, step 1: TD-TC-000981.json (click to expand)</summary>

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
      "SequenceNumber": "009811",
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

<details open><summary>Test data - expected, step 1: TD-TC-000981.json (changed lines end with //)</summary>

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
      "SequenceNumber": "009811",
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

<a id="tc-001006"></a>

### TC-001006 (BRDE_TS1_TC74) - Fuel Purchase Amount exactly at its documented range minimum (1-99999999) is accepted

**Test name:** Standard Message Data Segment: Fuel Purchase Amount exactly at its documented range minimum (1-99999999) is accepted. **What the test does:** step 1 sends `0020` (POS Purchase/Capture), expected Response Code `0`.

**Status:** `needs_client_input` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 33](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L33) · **Every field against ATL105:** [Result_MD_Folder/TC-001006.md](Result_MD_Folder/TC-001006.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-15 | Fuel Purchase Amount is not valid | Test data defect | `00000001` | [TD-TC-001006.json line 18](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001006.json#L18) → `Standard Message Data Segment → FuelPurchaseAmount` | A value that meets: N, variable length 7 with two assumed decimals: '00000001' = $0.01. |
| D-02 | Conditional fields sent although their condition does not apply | Test data defect | Fuel Purchase Amount '00000001' at a general (non-petroleum) merchant | [TD-TC-001006.json line 18](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001006.json#L18) → `Standard Message Data Segment → FuelPurchaseAmount` | Send conditional fields only when their condition holds. |
| Q-01 | The citation of the rule gives no ATL105 page | Citation issue | `spec_basis[0]` = `p.None: "Valid Codes/Values: 1-99999999"` | test case record [test_cases.jsonl line 33](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L33) → `spec_basis[0]` | Cite the Chapter 13 page of the element and quote its ATL105 text word for word. |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-001006.json line 51](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001006.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=D2DA1E1BF0755E0D, 9F36=4A53, 9F37=197ABC64, 95=8000008000` | [TD-TC-001006.json line 54](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001006.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-001006.json line 9](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001006.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |

<details><summary>Test data - actual, step 1: TD-TC-001006.json (click to expand)</summary>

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
      "SequenceNumber": "010061",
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

<details open><summary>Test data - expected, step 1: TD-TC-001006.json (changed lines end with //)</summary>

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
      "SequenceNumber": "010061",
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

<a id="tc-001012"></a>

### TC-001012 (BRDE_TS1_TC75) - Nonfuel Amount exactly at its documented range minimum (1-99999999) is accepted

**Test name:** Standard Message Data Segment: Nonfuel Amount exactly at its documented range minimum (1-99999999) is accepted. **What the test does:** step 1 sends `0020` (POS Purchase/Capture), expected Response Code `0`.

**Status:** `blocked_verification` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 39](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L39) · **Every field against ATL105:** [Result_MD_Folder/TC-001012.md](Result_MD_Folder/TC-001012.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-15 | Nonfuel Amount is not valid | Test data defect | `00000001` | [TD-TC-001012.json line 19](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001012.json#L19) → `Standard Message Data Segment → NonfuelAmount` | A value that meets: Digits only, at most 7 for MasterCard (8 only for Amex): '00000001' = $0.01. |
| D-15 | Test data does not meet the test case's own rule check LEG-NONFUEL-AMOUNT-MAX-LENGTH | Test data defect | `rule_checks LEG-NONFUEL-AMOUNT-MAX-LENGTH (step 1)` = `null` | test case record [test_cases.jsonl line 39](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L39) → `rule_checks LEG-NONFUEL-AMOUNT-MAX-LENGTH (step 1)` | Correct the test data (or the rule check) so that the assertion holds. |
| Q-01 | The citation of the rule gives no ATL105 page | Citation issue | `spec_basis[0]` = `p.None: "Valid Codes/Values: 1-99999999"` | test case record [test_cases.jsonl line 39](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L39) → `spec_basis[0]` | Cite the Chapter 13 page of the element and quote its ATL105 text word for word. |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-001012.json line 51](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001012.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=D32061BEEC05FFB2, 9F36=41D2, 9F37=2CFA7590, 95=8000008000` | [TD-TC-001012.json line 54](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001012.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-001012.json line 9](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001012.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |

<details><summary>Test data - actual, step 1: TD-TC-001012.json (click to expand)</summary>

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
      "SequenceNumber": "010121",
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

<details open><summary>Test data - expected, step 1: TD-TC-001012.json (changed lines end with //)</summary>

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
      "SequenceNumber": "010121",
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

<a id="tc-001602"></a>

### TC-001602 (BRDE_TS30_TC1) - Maximal field-inclusion profile request is accepted

**Test name:** Financial Transaction Request – Message structure: Maximal field-inclusion profile request is accepted. **What the test does:** step 1 sends `0020` (POS Purchase/Capture), expected Response Code `0`.

**Status:** `needs_client_input` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 629](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L629) · **Every field against ATL105:** [Result_MD_Folder/TC-001602.md](Result_MD_Folder/TC-001602.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-02 | Encrypted PIN Block Data is not a DUKPT KSN + PIN block | Test data defect | `HI44P8SGB1X360YZYMLBITJ7YWRDJTXLJ3XV` | [TD-TC-001602.json line 16](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001602.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | A real DUKPT KSN + PIN block, or leave it empty for credit. |
| D-02 | Conditional fields sent although their condition does not apply | Test data defect | Local Date and Local Time '0615251430' (Element 49 identifies the date/time of a preauthorized transaction; this step is not one); Pump/Lane Number '1' at a general (non-petroleum) merchant; Fuel Purchase Amount '1' at a general (non-petroleum) merchant | [TD-TC-001602.json line 24](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001602.json#L24), [TD-TC-001602.json line 17](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001602.json#L17), [TD-TC-001602.json line 18](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001602.json#L18) → `Standard Message Data Segment → LocalDateandLocalTime, PumpLaneNumber, FuelPurchaseAmount` | Send conditional fields only when their condition holds. |
| Q-01 | The citation of the rule gives no ATL105 page | Citation issue | `spec_basis[0]` = `p.None: "maximal"` | test case record [test_cases.jsonl line 629](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L629) → `spec_basis[0]` | Cite the Chapter 13 page of the element and quote its ATL105 text word for word. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-001602.json line 9](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001602.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data | Awaiting client input / run-time value | `HI44P8SGB1X360YZYMLBITJ7YWRDJTXLJ3XV` | [TD-TC-001602.json line 16](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001602.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |

<details><summary>Test data - actual, step 1: TD-TC-001602.json (click to expand)</summary>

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
      "EncryptedPINBlockData": "HI44P8SGB1X360YZYMLBITJ7YWRDJTXLJ3XV",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "016021",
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

<details open><summary>Test data - expected, step 1: TD-TC-001602.json (changed lines end with //)</summary>

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "133",  // I-01/D-02: recalculate: 072 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "020"
      },
      "AccountNumber": "5168232454390762",
      "CardDiscretionaryBlockData": "320420174256613",
      "EncryptedPINBlockData": "",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.; D-02: empty - 'HI44P8SGB1X360YZYMLBITJ7YWRDJTXLJ3XV' is not a DUKPT KSN + PIN block; no online PIN on this credit request
      "PumpLaneNumber": "",  // D-02: empty - fuel field at a non-petroleum merchant
      "FuelPurchaseAmount": "",  // D-02: empty - fuel field at a non-petroleum merchant
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "016021",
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

<a id="tc-000980"></a>

### TC-000980 (BRDE_TS1_TC29) - Terminal Identifier one byte over its documented maximum length (22)

**Test name:** Standard Message Data Segment: Terminal Identifier one byte over its documented maximum length (22). **What the test does:** step 1 sends `0020` (POS Purchase/Capture), expected Response Code `1`.

**Status:** `ready` · **AI result:** BLOCKED - Only after the client / run-time values are filled in · **Test case record:** [test_cases.jsonl line 7](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L7) · **Every field against ATL105:** [Result_MD_Folder/TC-000980.md](Result_MD_Folder/TC-000980.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| C-03 | Marked 'ready' although the terminal is a placeholder | Test case issue to correct | `status` = `ready` | test case record [test_cases.jsonl line 7](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L7) → `status` | `status` = `requires_review` (not `ready`) until the real Terminal Identifier is supplied. |
| Q-01 | The citation of the rule gives no ATL105 page | Citation issue | `spec_basis[0]` = `p.None: "Terminal Identifier: AN max 22"` | test case record [test_cases.jsonl line 7](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L7) → `spec_basis[0]` | Cite the Chapter 13 page of the element and quote its ATL105 text word for word. |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-000980.json line 51](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-000980.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=42B3EFDEDF06EDD1, 9F36=4BB2, 9F37=EA771E6A, 95=8000008000` | [TD-TC-000980.json line 54](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-000980.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `AAAAAAAAAAAAAAAAAAAAAAA` | [TD-TC-000980.json line 9](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-000980.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 23 (this placeholder) plus the length of the real Terminal Identifier. |
| C-07 | The 'different terminal' is a generated value not set up at BUYPASS | To confirm with BUYPASS / SME | `AAAAAAAAAAAAAAAAAAAAAAA` | [TD-TC-000980.json line 9](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-000980.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Use a second real terminal of the same merchant. |
| N-01 | Terminal Identifier is not valid | Intended violation of a negative test (correct) | `AAAAAAAAAAAAAAAAAAAAAAA` | [TD-TC-000980.json line 9](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-000980.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `A value that meets: Device Type 'AA' + State Code 'AA' (not in Appendix D) + Merchant Number and Device Number 'AAAAAAAAAAAAAAAAAAA'.`). |

<details><summary>Test data - actual, step 1: TD-TC-000980.json (click to expand)</summary>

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
      "SequenceNumber": "009801",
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

<details open><summary>Test data - expected, step 1: TD-TC-000980.json (changed lines end with //)</summary>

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
      "SequenceNumber": "009801",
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

<a id="tc-001069"></a>

### TC-001069 (BRDE_TS6_TC9) - Information Byte exactly at its documented maximum length (1 bytes) is accepted

**Test name:** Totals Data Segment: Information Byte exactly at its documented maximum length (1 bytes) is accepted. **What the test does:** step 1 sends `` (?), expected Response Code 5/6/B/D/N/W.

**Status:** `needs_client_input` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 96](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L96) · **Every field against ATL105:** [Result_MD_Folder/TC-001069.md](Result_MD_Folder/TC-001069.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-15 | Information Byte (Totals) is not valid | Test data defect | `A` | [TD-TC-001069.json line 8](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001069.json#L8) → `Totals Data Segment → InformationByte` | A value that meets: 'A' = not valid. |
| C-04 | The test case accepts several Response Codes instead of one | Test case issue to correct | `expected_response.response_code (step 1)` = `null` | test case record [test_cases.jsonl line 96](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L96) → `expected_response.response_code (step 1)` | State the one expected Response Code for this transaction type (from BUYPASS or a reference run). |
| Q-01 | The citation of the rule gives no ATL105 page | Citation issue | `spec_basis[0]` = `p.None: "Information Byte: AN max 1"` | test case record [test_cases.jsonl line 96](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L96) → `spec_basis[0]` | Cite the Chapter 13 page of the element and quote its ATL105 text word for word. |
| I-05 | The device version fields of the Totals Request are generated values | Awaiting client input / run-time value | `4C7QT1BE, 6XSCQHWT, W6T6RW0B` | [TD-TC-001069.json line 5](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001069.json#L5) → `Totals Data Segment` | Use the versions of the certified device that runs the test. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` |  → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |

<details><summary>Test data - actual, step 1: TD-TC-001069.json (click to expand)</summary>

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
      "SequenceNumber": "010691",
      "CurrencyCode": "840",
      "GrandTotal": "00000000"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-001069.json (changed lines end with //)</summary>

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
      "SequenceNumber": "010691",
      "CurrencyCode": "840",
      "GrandTotal": "00000000"
    }
  }
}
```

</details>

<a id="tc-001136"></a>

### TC-001136 (BRDE_TS6_TC77) - Card Type Total Count one below its documented range (00001-99999)

**Test name:** Totals Data Segment: Card Type Total Count one below its documented range (00001-99999). **What the test does:** step 1 sends `` (?), expected Response Code `1`.

**Status:** `needs_client_input` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 163](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L163) · **Every field against ATL105:** [Result_MD_Folder/TC-001136.md](Result_MD_Folder/TC-001136.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Card Label (Totals) is not valid | Test data defect | `` | [TD-TC-001136.json line 5](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001136.json#L5) → `Totals Data Segment → CardLabel` | A value that meets: Required. |
| D-09 | Card Type Total Amount (Totals) is not valid | Test data defect | `` | [TD-TC-001136.json line 5](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001136.json#L5) → `Totals Data Segment → CardTypeTotalAmount` | A value that meets: Required. |
| Q-01 | The citation of the rule gives no ATL105 page | Citation issue | `spec_basis[0]` = `p.None: "Valid Codes/Values: 00001-99999"` | test case record [test_cases.jsonl line 163](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L163) → `spec_basis[0]` | Cite the Chapter 13 page of the element and quote its ATL105 text word for word. |
| I-05 | The device version fields of the Totals Request are generated values | Awaiting client input / run-time value | `4C7QT1BE, 6XSCQHWT, W6T6RW0B` | [TD-TC-001136.json line 5](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001136.json#L5) → `Totals Data Segment` | Use the versions of the certified device that runs the test. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` |  → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| S-05 | The totals bucket is sent with a count of 00000 | To confirm with BUYPASS / SME | `00000` | [TD-TC-001136.json line 20](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001136.json#L20) → `Totals Data Segment → CardTypeTotalCount` | Confirm with BUYPASS whether a bucket with a net count of zero is omitted or sent. |
| N-01 | Segment 105 length is counted with the wrong separators and label width | Intended violation of a negative test (correct) | `089` | [TD-TC-001136.json line 7](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001136.json#L7) → `Totals Data Segment → SegmentLength` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `084`). |

<details><summary>Test data - actual, step 1: TD-TC-001136.json (click to expand)</summary>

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
      "SequenceNumber": "011361",
      "CurrencyCode": "840",
      "GrandTotal": "00000000",
      "CardTypeTotalCount": "00000"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-001136.json (changed lines end with //)</summary>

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
      "SequenceNumber": "011361",
      "CurrencyCode": "840",
      "GrandTotal": "00000000",
      "CardTypeTotalCount": "00000"  // S-05: Confirm with BUYPASS whether a bucket with a net count of zero is omitted or sent.
    }
  }
}
```

</details>

<a id="tc-001703"></a>

### TC-001703 (BRDE_TS34_TC7) - Required field Terminal Identifier omitted

**Test name:** TransArmor Key Load Request – Message structure: Required field Terminal Identifier omitted. **What the test does:** step 1 sends `` (?), expected Response Code `1`.

**Status:** `ready` · **AI result:** REVIEW - Yes, after the points to confirm are answered · **Test case record:** [test_cases.jsonl line 730](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L730) · **Every field against ATL105:** [Result_MD_Folder/TC-001703.md](Result_MD_Folder/TC-001703.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| Q-01 | The citation of the rule gives no ATL105 page | Citation issue | `spec_basis[0]` = `p.None: "Terminal Identifier: AN max 22"` | test case record [test_cases.jsonl line 730](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L730) → `spec_basis[0]` | Cite the Chapter 13 page of the element and quote its ATL105 text word for word. |
| C-08 | Same request as TC-001251 (BRDE_TS13_TC23) | To confirm with BUYPASS / SME | `expected 1 vs 1` | TD-TC-001703.json vs TD-TC-001251.json | Check the difference on the device / in the response; optionally use another card. |
| SCOPE | TransArmor Key Load Request: not checked field by field | Not checked - request type outside the validator's trained ATL105 rules | `TransArmor Key Load Request` | TD-TC-001703.json | Check the request against its Chapter 11 layout by hand. |

<details><summary>Test data - actual, step 1: TD-TC-001703.json (click to expand)</summary>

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

<details open><summary>Test data - expected, step 1: TD-TC-001703.json (changed lines end with //)</summary>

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

<a id="tc-001227"></a>

### TC-001227 (BRDE_TS10_TC30) - Variable Information Length one more than the length of Variable Information

**Test name:** Variable Information Data Segment: Variable Information Length one more than the length of Variable Information. **What the test does:** .

**Status:** `blocked_no_test_data` · **AI result:** BLOCKED - Only after the client / run-time values are filled in · **Test case record:** [test_cases.jsonl line 254](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L254) · **Every field against ATL105:** [Result_MD_Folder/TC-001227.md](Result_MD_Folder/TC-001227.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| Q-01 | The citation of the rule gives no ATL105 page | Citation issue | `spec_basis[0]` = p.None: "Identifies the length of Variable Information (Element No. 113) in the Variable Information Data Segment." | test case record [test_cases.jsonl line 254](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L254) → `spec_basis[0]` | Cite the Chapter 13 page of the element and quote its ATL105 text word for word. |
| I-08 | No test data was generated for this host test case | Awaiting client input / run-time value | `test_data_file` = `null` | test case record [test_cases.jsonl line 254](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L254) → `test_data_file` | Generate the test data once the missing input is available. |

<a id="tc-001228"></a>

### TC-001228 (BRDE_TS10_TC19) - Table 032 POS Additional Information Indicator - Initial/Credential on File Indicator (Sub Table 08): code 'X' outside its documented valid codes I/C

**Test name:** Variable Information Data Segment: POS Additional Information Indicator - Initial/Credential on File Indicator (Sub Table 08): code 'X' outside its documented valid codes I/C. **What the test does:** step 1 sends `0020` (POS Purchase/Capture), expected Response Code `1`.

**Status:** `requires_review` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 255](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L255) · **Every field against ATL105:** [Result_MD_Folder/TC-001228.md](Result_MD_Folder/TC-001228.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Table 030 (POS Condition Code) is missing | Test data defect | `tables sent: 005, 032, 031` | [TD-TC-001228.json line 27](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001228.json#L27) → `Variable Information Data Segment` | Add Table 030 (10 digits, values from Appendix Q) for the certified terminal. |
| D-09 | The Credential on File indicators are missing | Test data defect | `tables sent: 005, 032, 031` | [TD-TC-001228.json line 27](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001228.json#L27) → `Variable Information Data Segment` | Add Table 032 sub-table 08 = 'C' (Credential on File); Table 049 sub-table 02 (Transaction Initiation Indicator 'C' or 'M'); Table 056 sub-table 09 (MasterCard MIT/CIT category). |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-001228.json line 9](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001228.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| S-01 | Expiry format for stored credentials is not stated | To confirm with BUYPASS / SME | `1229` | Card Discretionary Block Data (entry mode 10 steps) | Confirm the expiry format for entry mode 10 with BUYPASS. |

<details><summary>Test data - actual, step 1: TD-TC-001228.json (click to expand)</summary>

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
      "SequenceNumber": "012281",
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

<details open><summary>Test data - expected, step 1: TD-TC-001228.json (changed lines end with //)</summary>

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
      "SequenceNumber": "012281",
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

1. **Negative tests that break a second rule besides the one under test** - open [TC-000990](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L17) and read the test name and objective, then open [TD-TC-000990.json line 14](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-000990.json#L14) → `Standard Message Data Segment → AccountNumber`: actual `TOTALS REQUEST`; expected: A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule).
2. **Card read from the chip or stripe, but the card data is only an MMYY expiry** - open [TC-000984](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L11) and read the test name and objective, then open [TD-TC-000984.json line 12](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-000984.json#L12) → `Standard Message Data Segment → CardDiscretionaryBlockData`: actual `1029`; expected: `CardDiscretionaryBlockData` = the card's Track 2 data after the '=' (expiry YYMM + 3-digit service code + discretionary data) from the client's test card - or a keyed entry mode if only the expiry is known.
3. **The Terminal Identifier is a generated placeholder, yet the test cases are marked ready** - open [TC-000990](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L17) and read the test name and objective, then open [TD-TC-000990.json line 9](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-000990.json#L9) → `Standard Message Data Segment → TerminalIdentifier`: actual `JX41894821001`; expected: Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier.
4. **Positive boundary test: the value is not at the documented limit or is not a valid value** - open [TC-000976](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L3) and read the test name and objective, then open [TD-TC-000976.json line 8](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-000976.json#L8) → `Standard Message Data Segment → InformationByte`: actual `A`; expected: A value that meets: 1 character: 'A' = not a valid code.
5. **Optional Segment 100 fields filled with invalid values or with values whose conditions do not apply** - open [TC-001006](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L33) and read the test name and objective, then open [TD-TC-001006.json line 18](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001006.json#L18) → `Standard Message Data Segment → FuelPurchaseAmount`: actual Fuel Purchase Amount '00000001' at a general (non-petroleum) merchant; expected: Send conditional fields only when their condition holds.
6. **'Different terminal' negative tests use a terminal BUYPASS does not know** - open [TC-000980](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L7) and read the test name and objective, then open [TD-TC-000980.json line 9](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-000980.json#L9) → `Standard Message Data Segment → TerminalIdentifier`: actual `AAAAAAAAAAAAAAAAAAAAAAA`; expected: Use a second real terminal of the same merchant.
7. **EMV chip data is generated, not captured from a card or simulator** - open [TC-000990](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L17) and read the test name and objective, then open [TD-TC-000990.json line 51](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-000990.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum`: actual `2012091700000100000102171`; expected: Confirm the checksum of the host's current CA Public Key file before execution.
8. **Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value)** - open [TC-001046](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L73) and read the test name and objective, then open [TD-TC-001046.json line 16](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001046.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData`: actual `OMU7ITM0WA8N113EGJN5BMT4LMB99V8V18GQ`; expected: Client to supply the value; recalculate the segment length when it is filled in.
9. **Totals Request device versions are generated placeholders** - open [TC-001125](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L152) and read the test name and objective, then open [TD-TC-001125.json line 5](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001125.json#L5) → `Totals Data Segment`: actual `4C7QT1BE, 6XSCQHWT, W6T6RW0B`; expected: Use the versions of the certified device that runs the test.
10. **Expected Response Code not stated for a step, or several codes accepted** - open [TC-001069](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L96) and read the test name and objective, then open test case record [test_cases.jsonl line 96](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L96) → `expected_response.response_code (step 1)`: actual `expected_response.response_code (step 1)` = `null`; expected: State the one expected Response Code for this transaction type (from BUYPASS or a reference run).
11. **Other points to confirm** - open [TC-001136](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L163) and read the test name and objective, then open [TD-TC-001136.json line 20](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001136.json#L20) → `Totals Data Segment → CardTypeTotalCount`: actual `00000`; expected: Confirm with BUYPASS whether a bucket with a net count of zero is omitted or sent.
12. **Same request as another test case (difference only on the device / response side)** - open [TC-001703](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L730) and read the test name and objective, then open TD-TC-001703.json vs TD-TC-001251.json: actual `expected 1 vs 1`; expected: Check the difference on the device / in the response; optionally use another card.
13. **No test data generated for a host test case** - open [TC-001227](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L254) and read the test name and objective, then open test case record [test_cases.jsonl line 254](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L254) → `test_data_file`: actual `test_data_file` = `null`; expected: Generate the test data once the missing input is available.
14. **Expiry format for stored credentials (entry mode 10) not stated** - open [TC-001228](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L255) and read the test name and objective, then open Card Discretionary Block Data (entry mode 10 steps): actual `1229`; expected: Confirm the expiry format for entry mode 10 with BUYPASS.
15. **ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context** - open [TC-000990](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L17) and read the test name and objective, then open test case record [test_cases.jsonl line 17](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl#L17) → `spec_basis[0]`: actual `spec_basis[0]` = `p.None: "Card Discretionary Block Data: AN max 51"`; expected: Cite the Chapter 13 page of the element and quote its ATL105 text word for word.

## Summary for BA

**15 defects in 16 of the 16 test cases; 5 of them are high priority.**

High priority:

- Negative tests that break a second rule besides the one under test - 5 test case(s) (also in 20-11 (40 test cases)).
- Card read from the chip or stripe, but the card data is only an MMYY expiry - 2 test case(s) (also in 20-11 (457 test cases)).
- The Terminal Identifier is a generated placeholder, yet the test cases are marked ready - 14 test case(s) (also in 20-11 (546 test cases)).
- Positive boundary test: the value is not at the documented limit or is not a valid value - 5 test case(s) (also in 20-11 (33 test cases)).
- Optional Segment 100 fields filled with invalid values or with values whose conditions do not apply - 2 test case(s) (also in 20-11 (8 test cases)).

Medium and low priority: 'Different terminal' negative tests use a terminal BUYPASS does not know (1); EMV chip data is generated, not captured from a card or simulator (9); Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value) (3); Totals Request device versions are generated placeholders (3); Expected Response Code not stated for a step, or several codes accepted (1); Other points to confirm (1); Same request as another test case (difference only on the device / response side) (1); No test data generated for a host test case (1); Expiry format for stored credentials (entry mode 10) not stated (1); ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context (15).

The risk is misleading test results and coverage, not a demonstrated host defect: the requests must match the scenario each test claims, and nothing can run before the real client values are supplied.

## ATL105 v2026-5 compendium grounding

The validator quotes the ATL105 specification text of release 2026-5 (above). Every defect kind of this sheet is also linked to the rules of the BUYPASS ATL105 v2026-5 Reference Compendium (847 rules, recorded in `knowledge_base/atl105_knowledge.db`). **Basis** = the compendium rule states the requirement the defect checks; **related** = rules to read with the finding; **outside the compendium** = the requirement is in a chapter the compendium does not cover, so the 2026-5 text quoted above is the only basis. Each rule id below was checked against the knowledge base when this sheet was written.

| Defect id | Defect | Test cases in the run | Compendium basis (v2026-5) | Related rules | Outside the compendium |
|---|---|---:|---|---|---|
| D-09 | A negative test breaks more than the one rule it is meant to break | 42 | - | VARINFO-RULE-044, ELEM-A-RULE-112, CODE-RULE-033, ELEM-A-RULE-016 | - |
| D-13 | Card read from the chip / stripe, but Card Discretionary Block Data holds only an MMYY expiry instead of the Track 2 data after the '=' | 33 | ELEM-A-RULE-010, ELEM-A-RULE-036 | VARINFO-RULE-013, ELEM-A-RULE-012 | - |
| C-03 | Test case marked 'ready' although its Terminal Identifier is a placeholder | 4 | - | ELEM-A-RULE-111, ELEM-A-RULE-112, SEG-RULE-008 | - |
| I-01 | Terminal Identifier is a generated placeholder | 341 | - | ELEM-A-RULE-111, ELEM-A-RULE-112, SEG-RULE-008 | - |
| D-15 | Positive boundary test: the value is not at the documented limit or is not a valid value | 32 | - | - | - |
| D-02 | Optional Segment 100 fields filled with invalid values or with values whose conditions do not apply | 9 | ELEM-A-RULE-026, SEG-RULE-016, SEG-RULE-013, ELEM-A-RULE-054 | ELEM-A-RULE-025, ELEM-A-RULE-066 | - |
| C-07 | 'Different terminal' negative uses a generated terminal that is not set up at BUYPASS | 18 | - | ELEM-A-RULE-112, CODE-RULE-033, VARINFO-RULE-084 | - |
| I-04 | EMV chip data is generated, not from a card / simulator | 225 | - | SEG-RULE-116, ELEM-B-RULE-083 | - |
| I-12 | Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value) | 21 | - | SEG-RULE-073, SEG-RULE-002 | - |
| I-05 | Totals Request device versions are generated placeholders | 86 | - | SEG-RULE-055, SEG-RULE-056 | - |
| C-04 | Expected Response Code not stated for a step, or several codes accepted | 128 | - | ELEM-A-RULE-090, ELEM-A-RULE-091, ELEM-A-RULE-092 | - |
| S-05 | Other points to confirm | 1 | - | - | - |
| C-08 | Same request as another test case (difference only on the device / response side) | 94 | - | - | - |
| I-08 | No test data generated for a host test case | 1 | - | - | - |
| S-01 | Expiry format for stored credentials (entry mode 10) not stated | 2 | - | CODE-RULE-024, VARINFO-RULE-060, ELEM-A-RULE-036, ELEM-A-RULE-016 | - |
| Q-01 | Quote not found in ATL105 or missing (generator note or other text cited as ATL105) | 805 | - | - | - |
| Q-02 | Quote is on a different page than cited | 10 | - | - | - |

Basis rules, word for word from the compendium:

- **ELEM-A-RULE-010** (compendium p.79; spec p13-24, p13-31): "Track 2 swipe → data between sentinels split at =: before → Account Number, after → Card Discretionary Block Data; = replaces Field Separator. p13-24, p13-31"
- **ELEM-A-RULE-036** (compendium p.80; spec p13-32): "Manually keyed card → expiration date MMYY in No. 12; a value must be sent for all authorizations even for expired cards. p13-32"
- **ELEM-A-RULE-026** (compendium p.79; spec p13-28): "Approval Number present in a Purchase Request → treated as preauthorized; BUYPASS does not seek authorization. p13-28"
- **SEG-RULE-016** (compendium p.38; spec p12-8): "Seg 100 Local Date and Local Time (F16, Elem 49) -> 10 bytes, local date/time of the preauthorized transaction. (p12-8)"
- **SEG-RULE-013** (compendium p.38; spec p12-7): "Seg 100 PIN transaction using DUKPT -> Encrypted PIN Block Data (F8, Elem 33, max 36) = 16-20 byte KSN + 16-byte PIN block. (p12-7)"
- **ELEM-A-RULE-054** (compendium p.80; spec p13-42): "Encrypted PIN Block Data (33) AN ≤36 = KSN (16–20) + PIN block (16); DUKPT; required for debit/EBT; not for completion; FS inserted if absent. p13-42"

### v2026-5 rule changes that touch this run

Segments sent by the run's requests: 100 (267), 101 (1), 105 (84), 106 (1), 109 (64), 110 (8), 111 (271), 112 (1), 116 (42), 117 (1), 118 (73), 119 (108), 120 (1), 130 (226), 131 (1), 132 (51), 133 (1). Appendix I tables sent in Segment 111: 005 (272), 030 (225), 031 (272), 032 (1), 049 (1).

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
Run key `run_set_24_11_mastercard:data_element_validation:20261125-183353-e77f1d` - 22 result(s) recorded by the AI / SME review between 2026-11-25T18:45 and 2026-11-25T19:03: COMPLIANT 8 · CONFIRMED 7 · REJECTED 5 · NEEDS_SME 2. Every rule id and quote was checked against the ATL105 v2026-5 compendium when it was recorded (`add-finding` refuses anything else); corrected results are replaced by their correction.

| # | Result id | Verdict | Test case | Defect id | Field | Observed | Expected | Compendium basis | Confidence | Rationale | By |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | `c0d411be` | **COMPLIANT** | TC-001209 | NONE | Segment 112 Additional Information Data Segment (host response) | `no request of the run set carries Segment 112; TC-001209 sends the Variable Information segment with Segment Type '112' ` | Segment 112 only in host responses | SEG-RULE-230 | high | Segment 112 is a host response segment and the rule only says what it may carry; TC-001209 is a negative data-element test whose deliberate wrong Segment Type is 112 (G-08), not a real Segment 112, and no test case expects or contradicts this content. | copilot |
| 2 | `6ba7ead2` | **COMPLIANT** | TC-001209 | NONE | Segment 112 Additional Information Data Segment (host response) | `no request of the run set carries Segment 112; TC-001209 sends the Variable Information segment with Segment Type '112' ` | Segment 112 only in host responses | SEG-RULE-231 | high | Segment 112 is a host response segment and the rule only says what it may carry; TC-001209 is a negative data-element test whose deliberate wrong Segment Type is 112 (G-08), not a real Segment 112, and no test case expects or contradicts this content. | copilot |
| 3 | `02e9c0b0` | **COMPLIANT** | TC-001209 | NONE | Segment 112 Additional Information Data Segment (host response) | `no request of the run set carries Segment 112; TC-001209 sends the Variable Information segment with Segment Type '112' ` | Segment 112 only in host responses | SEG-RULE-232 | high | Segment 112 is a host response segment and the rule only says what it may carry; TC-001209 is a negative data-element test whose deliberate wrong Segment Type is 112 (G-08), not a real Segment 112, and no test case expects or contradicts this content. | copilot |
| 4 | `155b1700` | **COMPLIANT** | TC-001209 | NONE | Segment 112 Additional Information Data Segment (host response) | `no request of the run set carries Segment 112; TC-001209 sends the Variable Information segment with Segment Type '112' ` | Segment 112 only in host responses | SEG-RULE-233 | high | Segment 112 is a host response segment and the rule only says what it may carry; TC-001209 is a negative data-element test whose deliberate wrong Segment Type is 112 (G-08), not a real Segment 112, and no test case expects or contradicts this content. | copilot |
| 5 | `b47285b1` | **COMPLIANT** | TC-001209 | NONE | Segment 112 Additional Information Data Segment (host response) | `no request of the run set carries Segment 112; TC-001209 sends the Variable Information segment with Segment Type '112' ` | Segment 112 only in host responses | SEG-RULE-234 | high | Segment 112 is a host response segment and the rule only says what it may carry; TC-001209 is a negative data-element test whose deliberate wrong Segment Type is 112 (G-08), not a real Segment 112, and no test case expects or contradicts this content. | copilot |
| 6 | `1c7d82b0` | **COMPLIANT** | TC-001229 | NONE | Segment 111 Table 049 sub-table 25 (request) / Appendix K Table 044 (response) | `TC-001229 sends Table 049 '021X' (sub-table 02 with the intended invalid code X); sub-table 25 is not sent in DE or main` | Table 044 expected only after I-049 sub-table 25 = Y | ADDINFO-RULE-060 | high | No request asks for the Merchant Tran ID echo and no test case expects Table 044, so nothing contradicts the rule. | copilot |
| 7 | `1b26010b` | **COMPLIANT** | TC-001229 | NONE | Segment 111 Table 049 sub-table 28 (request) / Appendix K Table 046 (response) | `sub-table 28 is not sent in DE or main and no test case expects Table 046; the run set uses MasterCard cards only` | Table 046 expected only for Voyager after I-049 sub-table 28 = Y | ADDINFO-RULE-062 | high | The rule concerns Voyager restriction codes; no request asks for them and no test case expects Table 046. | copilot |
| 8 | `eed8e276` | **COMPLIANT** | TC-001229 | NONE | Segment 111 Table 049 sub-table 30 (request) / Appendix K Table 047 (response) | `sub-table 30 is not sent in DE or main and no test case expects Table 047; the run set uses MasterCard cards only` | Table 047 expected only for Visa after I-049 sub-table 30 | ADDINFO-RULE-063 | high | The rule concerns Visa only; no request sends I-049 sub-table 30 and no test case expects the Visa Category Code. | copilot |
| 9 | `ec3374d3` | **CONFIRMED** | TC-000990 | D-09 (FIELD_2) | TD-TC-000990.json -> Standard Message Data Segment -> AccountNumber | `TOTALS REQUEST` | a MasterCard card number (client test card); only the Card Discretionary Block Data overflow breaks a rule | - | high | The negative test targets Card Discretionary Block Data one byte over 51, but the request also sends the text 'TOTALS REQUEST' as Account Number, which is not a card number (the test case's own conformance note says so), so a decline cannot be attributed to the intended violation. | copilot |
| 10 | `f8f16d5b` | **CONFIRMED** | TC-000984 | D-13 (FIELD_12) | TD-TC-000984.json -> Standard Message Data Segment -> CardDiscretionaryBlockData | `1029 with Table 005 051 (chip read) in a single-message EMV request` | the Track 2 data after the '=' (YYMM + service code + discretionary data) | ELEM-A-RULE-010 | high | This is an original chip-read request, not a follow-on, so Card Discretionary Block Data must carry the track data after the '='; '1029' is only an expiry, and as YYMM month 29 is invalid. The test's intended violation is the Prompt Code length. | copilot |
| 11 | `f23dca36` | **REJECTED** | TC-000980 | C-03 (READY_WITH_PLACEHOLDER) | test case status | `ready; its Terminal Identifier AAAAAAAAAAAAAAAAAAAAAAA is the deliberate 23-byte value of this length test; no awaiting ` | status ready is consistent: the test needs no assigned terminal | - | medium | The Terminal Identifier is the intended violation (one byte over 22), not a placeholder waiting for a real terminal, and the test case lists no awaiting input, so 'ready' is justified (G-08). The recorded BA/dev decision already keeps C-03 out of the BA discussion. | copilot |
| 12 | `329c06da` | **CONFIRMED** | TC-000976 | D-15 (FIELD_44) | TD-TC-000976.json -> Standard Message Data Segment -> InformationByte | `A` | 0 (or 1 / ?) | ELEM-A-RULE-063 | high | The positive boundary test expects approval but sends 'A', which is not a valid Information Byte. | copilot |
| 13 | `5493c383` | **CONFIRMED** | TC-001006 | D-02 (X_OPTIONAL_FIELD_CONDITION) | TD-TC-001006.json -> Standard Message Data Segment -> FuelPurchaseAmount | `00000001 at MERCHANT 01 (general retail, attended POS)` | Fuel Purchase Amount only on a transaction with fuel sales (petroleum merchant) | ELEM-A-RULE-061 | medium | Element 41 is the total of fuel sold and is included on transactions with fuel sales; the general-retail test merchant sells no fuel, so the boundary test belongs at a petroleum merchant. The same value is also 8 bytes on a MasterCard, over the 7-byte maximum for non-Amex cards, which the validator  | copilot |
| 14 | `61c02504` | **REJECTED** | TC-000980 | C-07 (X_NEG_RANDOM_TERMINAL) | TD-TC-000980.json -> Standard Message Data Segment -> TerminalIdentifier | `AAAAAAAAAAAAAAAAAAAAAAA (method deliberate_violation_length)` | no 'different terminal' check applies | - | high | TC-000980 tests the Terminal Identifier one byte over its 22-byte maximum; the 23-character value is the intended violation (G-08), not a 'different terminal' of the same-device rule. | copilot |
| 15 | `0e6039de` | **NEEDS_SME** | TC-001069 | C-04 (EXPECTED_RESPONSE_OPEN) | test case expected_response.response_code (Totals Request) | `any of 5, 6, B, D, N, W` | the one approved-totals code of the test host, to confirm with BUYPASS | - | medium | Element 83 defines several approval codes for a Totals Request (5, and variants with e-mail, proprietary data, host discount or custom receipt text pending); which one the host returns depends on host-side pending data that the request does not carry, so the spec cannot fix one code. | copilot |
| 16 | `9bb27d9d` | **REJECTED** | TC-001136 | S-05 (TOTALS_ZERO_BUCKET) | TD-TC-001136.json -> Totals Data Segment -> CardTypeTotalCount | `00000, the intended violation of this negative test (one below the 00001-99999 range)` | no SME question: the decline is the test's purpose | - | high | TC-001136 is a negative data-element test whose deliberate value is the count 00000 (G-08); the question whether a zero-count bucket is omitted does not arise. | copilot |
| 17 | `6d7b1460` | **CONFIRMED** | TC-001703 | C-08 (X_SAME_REQUEST) | TD-TC-001703.json vs TD-TC-001251.json | `identical TransArmor Key Load requests with an empty Terminal Identifier; both expect 1` | the 'omitted' variant differs from the 'sent empty' variant on the wire, or one test is dropped | - | high | 'Terminal Identifier omitted' and 'Terminal Identifier sent empty' produce the same message, so the two tests do not test different things. | copilot |
| 18 | `2d4220db` | **NEEDS_SME** | TC-001228 | S-01 (COF_EXPIRY_FORMAT) | TD-TC-001228.json -> Standard Message Data Segment -> CardDiscretionaryBlockData (entry mode 10) | `1229 (MMYY) with Table 005 101 (credential on file)` | MMYY or YYMM for a stored credential, to confirm with BUYPASS | ELEM-A-RULE-036 | medium | The compendium states MMYY only for manually keyed cards and does not state the expiry format of a credential-on-file transaction; same open point as main TC-000343. | copilot |
| 19 | `513160d6` | **CONFIRMED** | TC-000984 | I-12 | TD-TC-000984.json -> Standard Message Data Segment -> AccountNumber | `5151415036705883 = the sidecar sentValue (awaiting_client_value)` | the client's test card | - | high | The sidecar declares the Account Number with this exact value as an awaiting client value and the test case awaits a client card, so the difference from the test case is by design. | copilot |
| 20 | `6e9bf02a` | **CONFIRMED** | TC-000994 | I-12 | TD-TC-000994.json -> Standard Message Data Segment -> EncryptedPINBlockData | `HBEWN5V2GFL0FK8EQ0AIWIGWU9Q33IP9FJ66 = the sidecar sentValue (awaiting_client_value)` | the value from the client's PIN encryption device / test key profile | - | high | The sidecar declares the PIN block with this exact value as an awaiting client value, so reporting it as differing from the test case is not a defect. | copilot |
| 21 | `2fabbb94` | **REJECTED** | TC-000994 | D-02 (X_PIN_BLOCK_FORMAT) | TD-TC-000994.json -> Standard Message Data Segment -> EncryptedPINBlockData | `36 characters (AN), declared awaiting_client_value, in a test of the 36-byte maximum` | the client's DUKPT KSN + PIN block at 36 characters | SEG-RULE-013 | medium | The test checks that a 36-byte PIN block is accepted, and the stand-in is exactly 36 characters in the element's AN layout; the real DUKPT content comes from the client's PIN device, so the format finding does not apply to the composed value. | copilot |
| 22 | `13a15b98` | **REJECTED** | TC-001046 | D-09 (X_PIN_BLOCK_FORMAT) | TD-TC-001046.json -> Standard Message Data Segment -> EncryptedPINBlockData | `36 characters (AN), declared awaiting_client_value` | the client's DUKPT KSN + PIN block | SEG-RULE-013 | medium | The PIN block stand-in has the element's own layout and is not a second violation of this Segment Length test; the other D-09 finding of the same test (Approval Number sent on a purchase) is a different finding and is not covered by this result. | copilot |

Quoted compendium text (word for word, with the source it was verified in):

- **SEG-RULE-230** (compendium p.44; spec p12-30) [result 1]: "may carry Transaction Link Action Indicator information"
- **SEG-RULE-231** (compendium p.44; spec p12-30) [result 2]: "may carry Merchant Tran ID Indicator information"
- **SEG-RULE-232** (compendium p.44; spec p12-30) [result 3]: "may carry Applied Special Service Indicator information"
- **SEG-RULE-233** (compendium p.44; spec p12-30) [result 4]: "may carry Voyager Restriction Code Indicator information"
- **SEG-RULE-234** (compendium p.44; spec p12-30) [result 5]: "may carry Visa Category Code information"
- **ADDINFO-RULE-060** (compendium p.265; spec pK-33) [result 6]: "Table 044 Merchant Tran ID echoed only if I-049/25 = Y"
- **ADDINFO-RULE-062** (compendium p.265; spec pK-33) [result 7]: "Table 046 Voyager Restriction Code (length 001, N1) returned only if I-049/28 = Y"
- **ADDINFO-RULE-063** (compendium p.265; spec pK-33–pK-34) [result 8]: "Table 047 Visa Category Code returned only for card type Visa with I-049/30 in request"
- **ELEM-A-RULE-010** (compendium p.79; spec p13-24, p13-31) [result 10]: "data between sentinels split at ="
- **ELEM-A-RULE-063** (compendium p.80; spec p13-46) [result 12]: "? download, 0 single-message, 1 multimessage"
- **ELEM-A-RULE-061** (compendium p.80; spec p13-45) [result 13]: "Fuel Purchase Amount required on any transaction with fuel sales"
- **ELEM-A-RULE-036** (compendium p.80; spec p13-32) [result 18]: "expiration date MMYY in No. 12"
- **SEG-RULE-013** (compendium p.38; spec p12-7) [result 21]: "Encrypted PIN Block Data (F8, Elem 33, max 36) = 16-20 byte KSN + 16-byte PIN block"
- **SEG-RULE-013** (compendium p.38; spec p12-7) [result 22]: "Encrypted PIN Block Data (F8, Elem 33, max 36) = 16-20 byte KSN + 16-byte PIN block"
<!-- ATL105-KB:AI-REVIEW:END -->

<a id="appendix"></a>

## Appendix - run files checked, documents and how this sheet was produced

The run's `MANIFEST.json` lists 1,653 files with their SHA-256; 1,653 of them are in the folder. Files these test cases use:

| File | SHA-256 | Same as MANIFEST.json |
|---|---|---|
| [test_cases/test_cases.jsonl](../../run_set_24_11_mastercard/data_element_validation/test_cases/test_cases.jsonl) | `a8b88cfa2cc2d9c5…` | yes |
| [test_data/TD-TC-000990.json](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-000990.json) | `f1430a7164917193…` | yes |
| [test_data/TD-TC-001046.json](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001046.json) | `4e9650d73f61d6c3…` | yes |
| [test_data/TD-TC-001125.json](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001125.json) | `2266c154f7742e06…` | yes |
| [test_data/TD-TC-000984.json](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-000984.json) | `4ba260162100afc3…` | yes |
| [test_data/TD-TC-001210.json](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001210.json) | `58e9a18fd45ad74a…` | yes |
| [test_data/TD-TC-000976.json](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-000976.json) | `3ae1657c27241b8f…` | yes |
| [test_data/TD-TC-000981.json](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-000981.json) | `e2a2ff4de264ff67…` | yes |
| [test_data/TD-TC-001006.json](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001006.json) | `604d8c0e07bc5db5…` | yes |
| [test_data/TD-TC-001012.json](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001012.json) | `7e2ff6fea1ae6494…` | yes |
| [test_data/TD-TC-001602.json](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001602.json) | `c4d7bd7e9894c8f3…` | yes |
| [test_data/TD-TC-000980.json](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-000980.json) | `fd0f843c26368b79…` | yes |
| [test_data/TD-TC-001069.json](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001069.json) | `4ca6d8c3ebee2666…` | yes |
| [test_data/TD-TC-001136.json](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001136.json) | `ebe26f4466b2be62…` | yes |
| [test_data/TD-TC-001703.json](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001703.json) | `df30fb8390e07663…` | yes |
| [test_data/TD-TC-001228.json](../../run_set_24_11_mastercard/data_element_validation/test_data/TD-TC-001228.json) | `d4c74534054589df…` | yes |

The other 797 test data files of the run were read as well, for the checks across test cases (Sequence Number per terminal, identical requests).

| Document | What it is |
|---|---|
| [Result_MD_Folder/ATL105-TD-Validation-Summary.md](Result_MD_Folder/ATL105-TD-Validation-Summary.md) | Summary: every finding with the ATL105 section, PDF page, printed page and exact text, how to check it by hand and the fix |
| [Result_MD_Folder/TC-000990.md](Result_MD_Folder/TC-000990.md) | BRDE_TS1_TC17: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-001046.md](Result_MD_Folder/TC-001046.md) | BRDE_TS1_TC93: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-001125.md](Result_MD_Folder/TC-001125.md) | BRDE_TS6_TC15: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-000984.md](Result_MD_Folder/TC-000984.md) | BRDE_TS1_TC25: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-001210.md](Result_MD_Folder/TC-001210.md) | BRDE_TS10_TC1: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-000976.md](Result_MD_Folder/TC-000976.md) | BRDE_TS1_TC7: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-000981.md](Result_MD_Folder/TC-000981.md) | BRDE_TS1_TC14: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-001006.md](Result_MD_Folder/TC-001006.md) | BRDE_TS1_TC74: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-001012.md](Result_MD_Folder/TC-001012.md) | BRDE_TS1_TC75: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-001602.md](Result_MD_Folder/TC-001602.md) | BRDE_TS30_TC1: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-000980.md](Result_MD_Folder/TC-000980.md) | BRDE_TS1_TC29: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-001069.md](Result_MD_Folder/TC-001069.md) | BRDE_TS6_TC9: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-001136.md](Result_MD_Folder/TC-001136.md) | BRDE_TS6_TC77: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-001703.md](Result_MD_Folder/TC-001703.md) | BRDE_TS34_TC7: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-001227.md](Result_MD_Folder/TC-001227.md) | BRDE_TS10_TC30: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-001228.md](Result_MD_Folder/TC-001228.md) | BRDE_TS10_TC19: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Manual Validation/TC-000990-Manual-Validation.md](Manual%20Validation/TC-000990-Manual-Validation.md) | BRDE_TS1_TC17: step-by-step manual validation guide with the ATL105 extracts |
| [Manual Validation/TC-001046-Manual-Validation.md](Manual%20Validation/TC-001046-Manual-Validation.md) | BRDE_TS1_TC93: step-by-step manual validation guide with the ATL105 extracts |

Produced with (from `core-auth-ai-validation-framework/regression-artifact-validator`): `python knowledge_base/atl105_kb.py validate-run --run core-auth-ai-validation-framework/regression-artifact-validator/run_set_24_11_mastercard`. The validator ran on all 813 test cases of the run; this sheet covers the test cases above.

