# TC-025960 (BR33_TS3_TC1) - Manual Validation Guide

**BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved**

A step-by-step path to check this test case and its test data by hand against ATL105 and to confirm or reject what the AI validation reported. The ATL105 text needed for every check is copied into [section 11](#s11) (each line was found on the stated page), so the specification does not have to be opened. The same release is the attached `BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-4 (1).pdf` (byte-identical to the validator's copy).

| Item | Value |
|---|---|
| AI validation result | **FAIL** - can it run as-is? No - fix the defects first |
| Findings | 4 Test data defect, 1 Test case issue to correct, 8 Awaiting client input / run-time value, 2 To confirm with BUYPASS / SME, 1 Test case defect (section 9) |
| Test case record | [test_cases.jsonl line 70](../../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L70) (the whole test case is on this one line) |
| Test data | [TD-TC-025960.step1.purchase.json](../../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025960.step1.purchase.json), [TD-TC-025960.step2.reversal.json](../../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025960.step2.reversal.json) |
| Scenario | BR33_TS3 - Purchase/Capture – Magnetic Stripe (GENERAL) |
| Type / polarity | `happy_path` Happy path / Positive |
| Template | `G-HP-22d1e41da1` |
| Status in the test case | `blocked_verification` |
| Specification | BUYPASS Platform ATL105 Message Format Specifications, release 2026-4 (October 09, 2026) |

**How to read this guide**

- **PDF p.** is the page number shown in the PDF viewer; **printed** is the page number in the ATL105 footer.
- Links such as **[EL58]** jump to the ATL105 text copied in [section 11](#s11).
- A **Field Separator** is the separator character that follows a field in the real (wire) message; it counts as one character. The JSON test data does not show it.
- **AI result** is what the AI validation decided; **Your check** is for you (☑ agree, or note what you found).
- **Intended** marks the rule a negative test breaks on purpose - that is correct for the test.

<a id="s1"></a>

## 1. What this test case does

| Item | Value | Field in the test case record |
|---|---|---|
| Objective | Happy path: Purchase/Capture (returns Universal Unique Identifier) -> Purchase Reversal sending Table 029 Universal Unique Identifier | `test_objective` |
| Validation focus | Happy path | `validation_focus` |
| Merchant | MERCHANT 01 (POS PLACEHOLDER) (id M01, POS), merchant_provenance = placeholder | `merchant` |
| Card | MasterCard Credit - Prompt Code card type 020 | `dimensions` |
| Message chain (Transaction Types) | 0 -> 8 | `message_chain` |
| Awaiting input | Terminal Identifier of merchant M01 registered with the host (merchants.json terminal_id); JX41894821001 is a same-layout generated value | `awaiting_inputs` |
| Awaiting input | step 1: 100 Account Number - awaiting a client-supplied value | `awaiting_inputs` |
| Awaiting input | step 1: 100 Card Discretionary Block Data - data read from the card (p.371) of the client's test card, together with its Account Number | `awaiting_inputs` |
| Awaiting input | step 1: 108 Loyalty Track 2 Data - awaiting a client-supplied value | `awaiting_inputs` |
| Awaiting input | step 2: 100 Account Number - awaiting a client-supplied value | `awaiting_inputs` |
| Awaiting input | step 2: 100 Card Discretionary Block Data - expiration date YYMM (follow-on, p.105) of the client's test card, together with its Account Number | `awaiting_inputs` |
| Awaiting input | step 2: 108 Loyalty Track 2 Data - awaiting a client-supplied value | `awaiting_inputs` |

| Step | Role | Prompt Code in the file | Expected response | Test data file |
|---|---|---|---|---|
| 1 | purchase | `0040` = POS Purchase/Capture, card type 040 | `0` (ASSERT) | [TD-TC-025960.step1.purchase.json](../../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025960.step1.purchase.json) |
| 2 | reversal | `8040` = Purchase reversal, card type 040 | any of 0, 2 (INFER) | [TD-TC-025960.step2.reversal.json](../../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025960.step2.reversal.json) |

<a id="s2"></a>

## 2. Manual validation path (do these steps in order)

1. **Open the test case.** Open [test_cases.jsonl line 70](../../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L70). The record is one long line: copy it into a new file, set the language to JSON and format it (Shift+Alt+F). Confirm the id, display id, status and steps in [section 1](#s1).
2. **Open the test data files** next to this guide: [TD-TC-025960.step1.purchase.json](../../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025960.step1.purchase.json), [TD-TC-025960.step2.reversal.json](../../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025960.step2.reversal.json).
3. **Check the message structure** ([S11.1](#x-s11-1), [S12.1](#x-s12-1), [S12.10](#x-s12-10)): root `Financial Transaction Request`, Data Section 1 (`MessageFormatVersionIdentifier`, `NumberofSegments`), Segment 100 with its 17 fields, Segment 111 with Tables .
4. **See how each value was produced** ([section 3](#s3)): compare every value in the file with the value and method recorded in the test case.
5. **Check every field** ([section 4](#s4)) and mark the Your check column.
6. **Recalculate** the segment lengths, the card check digit and the expiry ([section 5](#s5)).
7. **Check the links between the steps** ([section 6](#s6)).
8. **Check the expected responses** ([section 7](#s7)) and the **ATL105 citations** ([section 8](#s8)).
9. **Confirm each finding** ([section 9](#s9)) with its 'How to confirm by hand' steps.
10. **Check across test cases** ([section 10](#s10)) and **sign off** ([section 12](#s12)).

<a id="s3"></a>

## 3. How the test data was generated

The test data file is the wire-ready copy of the request stored in the test case. For every field the test case records the value, the generation `method`, the ATL105 page it relied on (`source_page`) and notes (`flags`). Segment Length / Number of Segments are calculated when the file is built. Values that exist only after an earlier step has run are written as instruction text in angle brackets.

### 3.1 Step 1 - [TD-TC-025960.step1.purchase.json](../../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025960.step1.purchase.json)

In [test_cases.jsonl line 70](../../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L70): `steps[0].request["<segment>"]["<field>"]`.

| Segment / field | In the test data file | In the test case | Same? | How it was produced (`method`) | Page used | Notes (`flags`) |
|---|---|---|---|---|---|---|
| DS1 / Message Format Version Identifier (55) | `ATL105` | `ATL105` | Yes | Fixed value from the Chapter 11 message layout (`fixed_value_chapter11_table`) | p.391 (printed 13-51) | - |
| DS1 / Number of Segments (63) | `02` | (none) | Calculated | Not stored in the test case; counted from the segments when the file was built (`derived_segment_count`) | p.395 (printed 13-55) | - |
| 100 / Segment Type (El. 85) | `100` | `100` | Yes | Fixed value set by ATL105 for this field (`fixed_value`) | p.223 (printed 12-6) | - |
| 100 / Segment Length (El. 84) | `088` | (none) | Calculated | Not stored in the test case; calculated from the other fields when the file was built (`derived_at_wire_encoding`) | p.223 (printed 12-6) | DERIVED_AT_WIRE_ENCODING |
| 100 / Information Byte (El. 44) | `0` | `0` | Yes | Value configured once for all test data (client setting) (`test_data_config_value`) | p.223 (printed 12-6) | QE_EXAMPLE_SUPERSEDED_BY_USER_VALUE |
| 100 / Terminal Identifier (El. 102) | `JX41894821001` | `JX41894821001` | Yes | Generated Terminal Identifier for the merchant's terminal (placeholder merchant) (`realistic_terminal_id`) | p.223 (printed 12-6) | TERMINAL_ID_PER_MERCHANT |
| 100 / Prompt Code (El. 78) | `0040` | `0040` | Yes | Fixed by the flow template for this step (`flow_fixed_transaction_code`) | p.223 (printed 12-6) | AMBIGUOUS_LENGTH, CONSTRAINT_RULE_UNDEFINED, FLOW_FIXED_ELEMENT |
| 100 / Account Number (El. 2) | `5560943194688547` | (none) | No | awaiting_client_value (`awaiting_client_value`) | p.224 (printed 12-7) | AMBIGUOUS_LENGTH, AWAITING_CLIENT_VALUE |
| 100 / Card Discretionary Block Data (El. 12) | `31031019593388021110` | (none) | No | awaiting_client_value (`awaiting_client_value`) | - | AWAITING_CLIENT_VALUE |
| 100 / Encrypted PIN Block Data (El. 33) | (empty) | (none) | Yes (not sent) | Not used in this transaction - sent empty (`omitted`) | - | CONDITIONAL_FIELD_OMITTED |
| 100 / Pump/Lane Number (El. 79) | (empty) | (none) | Yes (not sent) | Not used in this transaction - sent empty (`omitted`) | - | CONDITIONAL_FIELD_OMITTED |
| 100 / Fuel Purchase Amount (El. 41) | (empty) | (none) | Yes (not sent) | Not used in this transaction - sent empty (`omitted`) | - | CONDITIONAL_FIELD_OMITTED |
| 100 / Nonfuel Amount (El. 58) | `1500` | `1500` | Yes | Fixed by the test scenario (`scenario_parameter_literal`) | p.224 (printed 12-7) | - |
| 100 / Tax Amount (El. 99) | (empty) | (none) | Yes (not sent) | Not used in this transaction - sent empty (`omitted`) | - | CONDITIONAL_FIELD_OMITTED |
| 100 / Cash Amount (El. 17) | (empty) | (none) | Yes (not sent) | Not used in this transaction - sent empty (`omitted`) | - | CONDITIONAL_FIELD_OMITTED |
| 100 / Sequence Number (El. 86) | `259601` | `259601` | Yes | Sequence Number allocated by the generator (unique per terminal across the run) (`qe_example_value`) | p.224 (printed 12-7) | SEQUENCE_ALLOCATED |
| 100 / Approval Number (El. 5) | (empty) | (none) | Yes (not sent) | Not used in this transaction - sent empty (`omitted`) | - | CONDITIONAL_FIELD_OMITTED, RESPONSE_ORIGIN_FIELD_SUPPRESSED |
| 100 / Local Date and Local Time (El. 49) | (empty) | (none) | Yes (not sent) | Not used in this transaction - sent empty (`omitted`) | - | CONDITIONAL_FIELD_OMITTED |
| 100 / Partial Approval Indicator (El. 121) | `1` | `1` | Yes | Value configured once for all test data (client setting) (`test_data_config_value`) | p.225 (printed 12-8) | QE_EXAMPLE_SUPERSEDED_BY_USER_VALUE |
| 108 / Segment Type (El. 85) | `108` | `108` | Yes | Fixed value set by ATL105 for this field (`fixed_value`) | p.238 (printed 12-21) | - |
| 108 / Segment Length (El. 84) | `120` | (none) | Calculated | Not stored in the test case; calculated from the other fields when the file was built (`derived_at_wire_encoding`) | p.238 (printed 12-21) | DERIVED_AT_WIRE_ENCODING |
| 108 / Loyalty Program ID (El. 138) | `076690` | `076690` | Yes | format_synthesis (`format_synthesis`) | p.238 (printed 12-21) | QE_EXAMPLE_VALUES_REJECTED, UNTRUSTED_VALID_VALUES |
| 108 / Loyalty Account Number (El. 139) | (empty) | (none) | Yes (not sent) | Not used in this transaction - sent empty (`omitted`) | - | CONDITIONAL_FIELD_OMITTED |
| 108 / Points to Redeem (El. 140) | `963947` | `963947` | Yes | format_synthesis (`format_synthesis`) | p.238 (printed 12-21) | - |
| 108 / Coupon ID (El. 141) | `5220312399542668281` | `5220312399542668281` | Yes | format_synthesis (`format_synthesis`) | p.238 (printed 12-21) | - |
| 108 / Coupon Amount (El. 142) | `54185511` | `54185511` | Yes | realistic_amount (`realistic_amount`) | p.238 (printed 12-21) | - |
| 108 / Update Code (El. 143) | (empty) | (none) | Yes (not sent) | Not used in this transaction - sent empty (`omitted`) | - | CONDITIONAL_FIELD_OMITTED |
| 108 / Street Address (El. 144) | (empty) | (none) | Yes (not sent) | Not used in this transaction - sent empty (`omitted`) | - | CONDITIONAL_FIELD_OMITTED |
| 108 / Phone Number, Loyalty (El. 145) | (empty) | (none) | Yes (not sent) | Not used in this transaction - sent empty (`omitted`) | - | CONDITIONAL_FIELD_OMITTED |
| 108 / Expiration Date (El. 146) | (empty) | (none) | Yes (not sent) | Not used in this transaction - sent empty (`omitted`) | - | CONDITIONAL_FIELD_OMITTED |
| 108 / Payment Tender Type (El. 148) | `VS` | `VS` | Yes | Sequence Number allocated by the generator (unique per terminal across the run) (`qe_example_value`) | p.239 (printed 12-22) | - |
| 108 / Loyalty Track 2 Data (El. 147) | `25053942068204728356593852548325402785` | (none) | No | awaiting_client_value (`awaiting_client_value`) | p.239 (printed 12-22) | AWAITING_CLIENT_VALUE |
| 108 / Loyalty Information Version (El. 150) | `1` | `1` | Yes | Sequence Number allocated by the generator (unique per terminal across the run) (`qe_example_value`) | p.239 (printed 12-22) | - |
| 108 / Unit of Work (El. 151) | `3384975883098741951` | `3384975883098741951` | Yes | format_synthesis (`format_synthesis`) | p.239 (printed 12-22) | - |

### 3.2 Step 2 - [TD-TC-025960.step2.reversal.json](../../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025960.step2.reversal.json)

In [test_cases.jsonl line 70](../../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L70): `steps[1].request["<segment>"]["<field>"]`.

| Segment / field | In the test data file | In the test case | Same? | How it was produced (`method`) | Page used | Notes (`flags`) |
|---|---|---|---|---|---|---|
| DS1 / Message Format Version Identifier (55) | `ATL105` | `ATL105` | Yes | Fixed value from the Chapter 11 message layout (`fixed_value_chapter11_table`) | p.391 (printed 13-51) | - |
| DS1 / Number of Segments (63) | `02` | (none) | Calculated | Not stored in the test case; counted from the segments when the file was built (`derived_segment_count`) | p.395 (printed 13-55) | - |
| 100 / Segment Type (El. 85) | `100` | `100` | Yes | Fixed value set by ATL105 for this field (`fixed_value`) | p.223 (printed 12-6) | - |
| 100 / Segment Length (El. 84) | `078` | (none) | Calculated | Not stored in the test case; calculated from the other fields when the file was built (`derived_at_wire_encoding`) | p.223 (printed 12-6) | DERIVED_AT_WIRE_ENCODING |
| 100 / Information Byte (El. 44) | `0` | `0` | Yes | Value configured once for all test data (client setting) (`test_data_config_value`) | p.223 (printed 12-6) | QE_EXAMPLE_SUPERSEDED_BY_USER_VALUE |
| 100 / Terminal Identifier (El. 102) | `JX41894821001` | `JX41894821001` | Yes | Generated Terminal Identifier for the merchant's terminal (placeholder merchant) (`realistic_terminal_id`) | p.223 (printed 12-6) | TERMINAL_ID_PER_MERCHANT |
| 100 / Prompt Code (El. 78) | `8040` | `8040` | Yes | Fixed by the flow template for this step (`flow_fixed_transaction_code`) | p.223 (printed 12-6) | AMBIGUOUS_LENGTH, CONSTRAINT_RULE_UNDEFINED, FLOW_FIXED_ELEMENT |
| 100 / Account Number (El. 2) | `5560943194688547` | (none) | No | awaiting_client_value (`awaiting_client_value`) | p.224 (printed 12-7) | AMBIGUOUS_LENGTH, AWAITING_CLIENT_VALUE |
| 100 / Card Discretionary Block Data (El. 12) | `3103` | (none) | No | awaiting_client_value (`awaiting_client_value`) | - | AWAITING_CLIENT_VALUE |
| 100 / Encrypted PIN Block Data (El. 33) | (empty) | (none) | Yes (not sent) | Not used in this transaction - sent empty (`omitted`) | - | CONDITIONAL_FIELD_OMITTED |
| 100 / Pump/Lane Number (El. 79) | (empty) | (none) | Yes (not sent) | Not used in this transaction - sent empty (`omitted`) | - | CONDITIONAL_FIELD_OMITTED |
| 100 / Fuel Purchase Amount (El. 41) | (empty) | (none) | Yes (not sent) | Not used in this transaction - sent empty (`omitted`) | - | CONDITIONAL_FIELD_OMITTED |
| 100 / Nonfuel Amount (El. 58) | `1500` | `1500` | Yes | Copied from step 1 (`flow_carried_value`) | p.224 (printed 12-7) | FLOW_LINK |
| 100 / Tax Amount (El. 99) | (empty) | (none) | Yes (not sent) | Not used in this transaction - sent empty (`omitted`) | - | CONDITIONAL_FIELD_OMITTED |
| 100 / Cash Amount (El. 17) | (empty) | (none) | Yes (not sent) | Not used in this transaction - sent empty (`omitted`) | - | CONDITIONAL_FIELD_OMITTED |
| 100 / Sequence Number (El. 86) | `259601` | `259601` | Yes | Copied from step 1 (`flow_carried_value`) | p.224 (printed 12-7) | FLOW_LINK, SEQUENCE_ALLOCATED |
| 100 / Approval Number (El. 5) | `QUF388` | `QUF388` | Yes | Comes from the step 1 response at run time; the test case only holds a provisional value (`flow_response_runtime_value`) | p.224 (printed 12-7) | UNTRUSTED_VALID_VALUES, FLOW_REQUIRED_FIELD_INCLUDED, FLOW_LINK_NEEDS_RUNTIME_VALUE, FLOW_RESPONSE_SHAPE_FILLED_VIA |
| 100 / Local Date and Local Time (El. 49) | (empty) | (none) | Yes (not sent) | Not used in this transaction - sent empty (`omitted`) | - | CONDITIONAL_FIELD_OMITTED |
| 100 / Partial Approval Indicator (El. 121) | `1` | `1` | Yes | Value configured once for all test data (client setting) (`test_data_config_value`) | p.225 (printed 12-8) | QE_EXAMPLE_SUPERSEDED_BY_USER_VALUE |
| 108 / Segment Type (El. 85) | `108` | `108` | Yes | Fixed value set by ATL105 for this field (`fixed_value`) | p.238 (printed 12-21) | - |
| 108 / Segment Length (El. 84) | `120` | (none) | Calculated | Not stored in the test case; calculated from the other fields when the file was built (`derived_at_wire_encoding`) | p.238 (printed 12-21) | DERIVED_AT_WIRE_ENCODING |
| 108 / Loyalty Program ID (El. 138) | `659366` | `659366` | Yes | format_synthesis (`format_synthesis`) | p.238 (printed 12-21) | QE_EXAMPLE_VALUES_REJECTED, UNTRUSTED_VALID_VALUES |
| 108 / Loyalty Account Number (El. 139) | (empty) | (none) | Yes (not sent) | Not used in this transaction - sent empty (`omitted`) | - | CONDITIONAL_FIELD_OMITTED |
| 108 / Points to Redeem (El. 140) | `404116` | `404116` | Yes | format_synthesis (`format_synthesis`) | p.238 (printed 12-21) | - |
| 108 / Coupon ID (El. 141) | `9893826249214870770` | `9893826249214870770` | Yes | format_synthesis (`format_synthesis`) | p.238 (printed 12-21) | - |
| 108 / Coupon Amount (El. 142) | `11037145` | `11037145` | Yes | realistic_amount (`realistic_amount`) | p.238 (printed 12-21) | - |
| 108 / Update Code (El. 143) | (empty) | (none) | Yes (not sent) | Not used in this transaction - sent empty (`omitted`) | - | CONDITIONAL_FIELD_OMITTED |
| 108 / Street Address (El. 144) | (empty) | (none) | Yes (not sent) | Not used in this transaction - sent empty (`omitted`) | - | CONDITIONAL_FIELD_OMITTED |
| 108 / Phone Number, Loyalty (El. 145) | (empty) | (none) | Yes (not sent) | Not used in this transaction - sent empty (`omitted`) | - | CONDITIONAL_FIELD_OMITTED |
| 108 / Expiration Date (El. 146) | (empty) | (none) | Yes (not sent) | Not used in this transaction - sent empty (`omitted`) | - | CONDITIONAL_FIELD_OMITTED |
| 108 / Payment Tender Type (El. 148) | `VS` | `VS` | Yes | Sequence Number allocated by the generator (unique per terminal across the run) (`qe_example_value`) | p.239 (printed 12-22) | - |
| 108 / Loyalty Track 2 Data (El. 147) | `19375874138676354238218895019277009243` | (none) | No | awaiting_client_value (`awaiting_client_value`) | p.239 (printed 12-22) | AWAITING_CLIENT_VALUE |
| 108 / Loyalty Information Version (El. 150) | `1` | `1` | Yes | Sequence Number allocated by the generator (unique per terminal across the run) (`qe_example_value`) | p.239 (printed 12-22) | - |
| 108 / Unit of Work (El. 151) | `5842202255131075654` | `5842202255131075654` | Yes | format_synthesis (`format_synthesis`) | p.239 (printed 12-22) | - |

Generator notes used above (full text of `flags`):

- DERIVED_AT_WIRE_ENCODING: 'Segment Length''s own spec text defines its value as computed from other rendered content (e.g. segment/element lengths), never synthesized
- QE_EXAMPLE_SUPERSEDED_BY_USER_VALUE: 'Information Byte' has QE example value(s); the client-entered value is used instead
- TERMINAL_ID_PER_MERCHANT: one Terminal Identifier per merchant terminal (element 102, p.417); State Code = numeric ANSI code (Appendix D, p.514)
- AMBIGUOUS_LENGTH: max_length_raw has 2 candidate numbers [4, 14], using max_length_bytes=4
- CONSTRAINT_RULE_UNDEFINED: element '78' ('Prompt Code') has no DEFINED length rule (UNRESOLVED_KB_GAP) — see docs/client-inputs/CLIENT_INPUT_REGISTER.md; max_length=4 is one arbitrary catalog pick, not length-verifiable
- FLOW_FIXED_ELEMENT: Prompt Code.TransactionType = '0'
- AMBIGUOUS_LENGTH: max_length_raw has 5 candidate numbers [24, 25, 50, 105, 425], using max_length_bytes=24
- AWAITING_CLIENT_VALUE: 'Account Number' belongs to card type '040' (Loyalty), which needs a client card profile
- AWAITING_CLIENT_VALUE: Card Discretionary Block Data = data read from the card (p.371) of the client's test card
- CONDITIONAL_FIELD_OMITTED
- SEQUENCE_ALLOCATED: unique per terminal across the run set; follow-ons carry the original's number (element 86, p.409, BR-409-3)
- RESPONSE_ORIGIN_FIELD_SUPPRESSED: a later flow step carries this element from THIS step's own RESPONSE (processor-generated); the active inclusion profile would otherwise have included it here, which would misrepresent it as terminal-supplied — set it via scenario parameters to test a variant where it IS request-supplied
- QE_EXAMPLE_SUPERSEDED_BY_USER_VALUE: 'Partial Approval Indicator' has QE example value(s); the client-entered value is used instead
- QE_EXAMPLE_VALUES_REJECTED: none of 'Loyalty Program ID''s documented QE example values passed character_type/length validation
- UNTRUSTED_VALID_VALUES: attribute's valid_values_parsed skipped (heuristically/unstructured-parsed from narrative text)
- AWAITING_CLIENT_VALUE: 'Loyalty Track 2 Data' belongs to card type '040' (Loyalty), which needs a client card profile
- FLOW_FIXED_ELEMENT: Prompt Code.TransactionType = '8'
- AWAITING_CLIENT_VALUE: Card Discretionary Block Data = expiration date YYMM (follow-on, p.105) of the client's test card
- FLOW_LINK: 'Nonfuel Amount' is equal relative to step 1
- FLOW_LINK: carried 'Sequence Number' from step 1 — The Sequence Number must be the Sequence Number contained in the original transaction.
- FLOW_REQUIRED_FIELD_INCLUDED: this element is the target of a declared flow link — its inclusion is asserted by the flow, not by the generic inclusion profile
- FLOW_LINK_NEEDS_RUNTIME_VALUE: 'Approval Number' comes from step 1's RESPONSE, which is processor-generated and cannot be derived from the spec
- FLOW_RESPONSE_SHAPE_FILLED_VIA: format_synthesis — value is provisional, substitute step 1's live response value at execution time

<a id="s4"></a>

## 4. Field-by-field check

For each row: find the JSON key in the test data file, read the value, apply the ATL105 rule (linked) and compare with the expected value.

### 4.1 Step 1 - [TD-TC-025960.step1.purchase.json](../../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025960.step1.purchase.json)

| # | Field (Element) | JSON key | Value in the file | ATL105 rule | How to check | Expected | AI result | Your check |
|---|---|---|---|---|---|---|---|---|
| DS1-1 | Message Format Version Identifier (55) | `MessageFormatVersionIdentifier` | `ATL105` | Fixed 6 characters: ATL105 ([S11.1](#x-s11-1), [EL55](#x-el55)) | Read the value. | ATL105 | - | ☐ |
| DS1-2 | Number of Segments (63) | `NumberofSegments` | `02` | Up to two digits: Segment 100 plus N-1 other segments ([S11.1](#x-s11-1), [EL63](#x-el63)) | Count the segment objects: Standard Message Data Segment, Loyalty Card Data Segment = 2. | 02 | - | ☐ |
| 100-1 | Segment Type (85) | `SegmentType` | `100` | Fixed value: 100 ([S12.1](#x-s12-1), [EL85](#x-el85)) | Read the value. | 100 | - | ☐ |
| 100-2 | Segment Length (84) | `SegmentLength` | `088` | Length of all 17 fields + all Field Separators ([S12.1](#x-s12-1), [EL84](#x-el84)) | Add up the fields - section 5.1, step 1. | 088 | - | ☐ |
| 100-3 | Information Byte (44) | `InformationByte` | `0` | One character: ? download, 0 single-message, 1 multimessage ([EL44](#x-el44)) | `0` = single-message transmission. | 0 (single-message) | - | ☐ |
| 100-4 | Terminal Identifier (102) | `TerminalIdentifier` | `JX41894821001` | Up to 22 characters: Device Type + ANSI State Code + BUYPASS Merchant Number + Device Number; assigned by BUYPASS ([EL102](#x-el102), [APP-D](#x-app-d)) | 13 characters (at most 22). Device Type `JX`, State Code `41` = Oregon (OR), United States (Appendix D), then `894821001` = BUYPASS Merchant Number (6-15) + Device Number (3). Only BUYPASS can confirm it. | Valid layout; the real value comes from BUYPASS (placeholder here) | - | ☐ |
| 100-5 | Prompt Code (78) | `PromptCode.TransactionType + PromptCode.CardType` | `0040` | 4 characters: Transaction Type (Appendix G) + Card Type (Appendix E) ([EL78](#x-el78), [APP-G](#x-app-g), [APP-E](#x-app-e)) | JSON splits it into TransactionType `0` and CardType `040`; on the wire `0040`. Appendix G: `0` = POS Purchase/Capture; Appendix E: `040` = ?. | 0020 | - | ☐ |
| 100-6 | Account Number (2) | `AccountNumber` | `5560943194688547` | Up to 24 characters ([EL2](#x-el2)) | 16 digits (at most 24). MasterCard range 51-55 / 2221-2720 (starts 55); last digit is a Luhn check digit - section 5.3. | MasterCard number, valid check digit | - | ☐ |
| 100-7 | Card Discretionary Block Data (12) | `CardDiscretionaryBlockData` | `31031019593388021110` | Keyed card: expiry MMYY ([EL12](#x-el12), [S10.1.1](#x-s10-1-1)) | `31031019593388021110` is not a 4-digit MMYY expiry with a month 01-12. | MMYY, valid month, not expired | - | ☐ |
| 100-8 | Encrypted PIN Block Data (33) | `EncryptedPINBlockData` | (empty) | Conditional (C): encrypted PIN block (DUKPT); this keyed credit transaction has no PIN ([S12.1](#x-s12-1)) | Must be empty; the Field Separator is still sent. | (empty) | - | ☐ |
| 100-9 | Pump/Lane Number (79) | `PumpLaneNumber` | (empty) | Conditional (C): pump or lane number; not a petroleum transaction ([S12.1](#x-s12-1)) | Must be empty; the Field Separator is still sent. | (empty) | - | ☐ |
| 100-10 | Fuel Purchase Amount (41) | `FuelPurchaseAmount` | (empty) | Conditional (C): fuel purchase amount; no fuel ([S12.1](#x-s12-1)) | Must be empty; the Field Separator is still sent. | (empty) | - | ☐ |
| 100-11 | Nonfuel Amount (58) | `NonfuelAmount` | `1500` | Up to 8 digits, two assumed decimals; at most 7 digits for non-American Express cards ([EL58](#x-el58)) | `1500` = $15.00; digits only, 4 digits. | 1500 ($15.00, scenario amount) | - | ☐ |
| 100-12 | Tax Amount (99) | `TaxAmount` | (empty) | Conditional (C): tax amount; not sent ([S12.1](#x-s12-1)) | Must be empty; the Field Separator is still sent. | (empty) | - | ☐ |
| 100-13 | Cash Amount (17) | `CashAmount` | (empty) | Conditional (C): cash amount (cash back); not used ([S12.1](#x-s12-1)) | Must be empty; the Field Separator is still sent. | (empty) | - | ☐ |
| 100-14 | Sequence Number (86) | `SequenceNumber` | `259601` | 6 digits 000001-999999, unique per transaction; follow-ons carry the original's number ([EL86](#x-el86)) | `259601`: 6 digits, not 000000. Unique for this terminal (section 10). | 6 digits, unique | - | ☐ |
| 100-15 | Approval Number (5) | `ApprovalNumber` | (empty) | Conditional: required on reversals; not sent on a purchase or a Time-out Reversal ([EL5](#x-el5)) | Not sent on a purchase (it would make the purchase preauthorized). | (empty) | - | ☐ |
| 100-16 | Local Date and Local Time (49) | `LocalDateandLocalTime` | (empty) | Conditional (C): local date and time of a preauthorized transaction; not preauthorized ([S12.1](#x-s12-1)) | Must be empty; the Field Separator is still sent. | (empty) | - | ☐ |
| 100-17 | Partial Approval Indicator (121) | `PartialApprovalIndicator` | `1` | One digit: 0 not supported, 1 supported, 5 card balance only (American Express prepaid) ([EL121](#x-el121)) | `1` = partial approval supported; required on all transactions. | 0 or 1 (merchant setting; 1 here) | - | ☐ |
| 111-1 | Segment Type (85) | `SegmentType` | (not sent) | Fixed value: 111 ([S12.10](#x-s12-10), [EL85](#x-el85)) | Read the value. | 111 | - | ☐ |
| 111-2 | Segment Length (84) | `SegmentLength` | (not sent) | Length incl. Segment Type and Field Separators ([S12.10](#x-s12-10), [EL84](#x-el84)) | Section 5.2, step 1. | 009 | - | ☐ |

### 4.2 Step 2 - [TD-TC-025960.step2.reversal.json](../../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025960.step2.reversal.json)

| # | Field (Element) | JSON key | Value in the file | ATL105 rule | How to check | Expected | AI result | Your check |
|---|---|---|---|---|---|---|---|---|
| DS1-1 | Message Format Version Identifier (55) | `MessageFormatVersionIdentifier` | `ATL105` | Fixed 6 characters: ATL105 ([S11.1](#x-s11-1), [EL55](#x-el55)) | Read the value. | ATL105 | - | ☐ |
| DS1-2 | Number of Segments (63) | `NumberofSegments` | `02` | Up to two digits: Segment 100 plus N-1 other segments ([S11.1](#x-s11-1), [EL63](#x-el63)) | Count the segment objects: Standard Message Data Segment, Loyalty Card Data Segment = 2. | 02 | - | ☐ |
| 100-1 | Segment Type (85) | `SegmentType` | `100` | Fixed value: 100 ([S12.1](#x-s12-1), [EL85](#x-el85)) | Read the value. | 100 | - | ☐ |
| 100-2 | Segment Length (84) | `SegmentLength` | `078` | Length of all 17 fields + all Field Separators ([S12.1](#x-s12-1), [EL84](#x-el84)) | Add up the fields - section 5.1, step 2. | 078 | - | ☐ |
| 100-3 | Information Byte (44) | `InformationByte` | `0` | One character: ? download, 0 single-message, 1 multimessage ([EL44](#x-el44)) | `0` = single-message transmission. | 0 (single-message) | - | ☐ |
| 100-4 | Terminal Identifier (102) | `TerminalIdentifier` | `JX41894821001` | Up to 22 characters: Device Type + ANSI State Code + BUYPASS Merchant Number + Device Number; assigned by BUYPASS ([EL102](#x-el102), [APP-D](#x-app-d)) | 13 characters (at most 22). Device Type `JX`, State Code `41` = Oregon (OR), United States (Appendix D), then `894821001` = BUYPASS Merchant Number (6-15) + Device Number (3). Only BUYPASS can confirm it. Follow-on of step 1: step 1 used `JX41894821001` - same device. | Valid layout; the real value comes from BUYPASS (placeholder here); same as step 1 | - | ☐ |
| 100-5 | Prompt Code (78) | `PromptCode.TransactionType + PromptCode.CardType` | `8040` | 4 characters: Transaction Type (Appendix G) + Card Type (Appendix E) ([EL78](#x-el78), [APP-G](#x-app-g), [APP-E](#x-app-e)) | JSON splits it into TransactionType `8` and CardType `040`; on the wire `8040`. Appendix G: `8` = Purchase reversal; Appendix E: `040` = ?. | 8020 | - | ☐ |
| 100-6 | Account Number (2) | `AccountNumber` | `5560943194688547` | Up to 24 characters ([EL2](#x-el2)) | 16 digits (at most 24). MasterCard range 51-55 / 2221-2720 (starts 55); last digit is a Luhn check digit - section 5.3. Same card as step 1: `5560943194688547`. | MasterCard number, valid check digit; same as step 1 | - | ☐ |
| 100-7 | Card Discretionary Block Data (12) | `CardDiscretionaryBlockData` | `3103` | Follow-on credit message: expiry YYMM only, joined to the Account Number by '=' ([S10.1.8.2](#x-s10-1-8-2), [EL12](#x-el12)) | Step 1 sent MMYY `31031019593388021110`; as YYMM `03101959338802111031`. | 03101959338802111031 | - | ☐ |
| 100-8 | Encrypted PIN Block Data (33) | `EncryptedPINBlockData` | (empty) | Conditional (C): encrypted PIN block (DUKPT); this keyed credit transaction has no PIN ([S12.1](#x-s12-1)) | Must be empty; the Field Separator is still sent. | (empty) | - | ☐ |
| 100-9 | Pump/Lane Number (79) | `PumpLaneNumber` | (empty) | Conditional (C): pump or lane number; not a petroleum transaction ([S12.1](#x-s12-1)) | Must be empty; the Field Separator is still sent. | (empty) | - | ☐ |
| 100-10 | Fuel Purchase Amount (41) | `FuelPurchaseAmount` | (empty) | Conditional (C): fuel purchase amount; no fuel ([S12.1](#x-s12-1)) | Must be empty; the Field Separator is still sent. | (empty) | - | ☐ |
| 100-11 | Nonfuel Amount (58) | `NonfuelAmount` | `1500` | Up to 8 digits, two assumed decimals; at most 7 digits for non-American Express cards ([EL58](#x-el58)) | `1500` = $15.00; digits only, 4 digits. | 1500 (same as step 1) | - | ☐ |
| 100-12 | Tax Amount (99) | `TaxAmount` | (empty) | Conditional (C): tax amount; not sent ([S12.1](#x-s12-1)) | Must be empty; the Field Separator is still sent. | (empty) | - | ☐ |
| 100-13 | Cash Amount (17) | `CashAmount` | (empty) | Conditional (C): cash amount (cash back); not used ([S12.1](#x-s12-1)) | Must be empty; the Field Separator is still sent. | (empty) | - | ☐ |
| 100-14 | Sequence Number (86) | `SequenceNumber` | `259601` | 6 digits 000001-999999, unique per transaction; follow-ons carry the original's number ([EL86](#x-el86), [S10.1.2.1](#x-s10-1-2-1)) | `259601`: 6 digits, not 000000. A reversal keeps the original's number: step 1 has `259601` - same. | 259601 | - | ☐ |
| 100-15 | Approval Number (5) | `ApprovalNumber` | `QUF388` | Conditional: required on reversals; not sent on a purchase or a Time-out Reversal ([EL5](#x-el5)) | The file has `QUF388`. | (empty) on a purchase; 6 characters on a reversal | - | ☐ |
| 100-16 | Local Date and Local Time (49) | `LocalDateandLocalTime` | (empty) | Conditional (C): local date and time of a preauthorized transaction; not preauthorized ([S12.1](#x-s12-1)) | Must be empty; the Field Separator is still sent. | (empty) | - | ☐ |
| 100-17 | Partial Approval Indicator (121) | `PartialApprovalIndicator` | `1` | One digit: 0 not supported, 1 supported, 5 card balance only (American Express prepaid) ([EL121](#x-el121)) | `1` = partial approval supported; required on all transactions. | 0 or 1 (merchant setting; 1 here) | - | ☐ |
| 111-1 | Segment Type (85) | `SegmentType` | (not sent) | Fixed value: 111 ([S12.10](#x-s12-10), [EL85](#x-el85)) | Read the value. | 111 | - | ☐ |
| 111-2 | Segment Length (84) | `SegmentLength` | (not sent) | Length incl. Segment Type and Field Separators ([S12.10](#x-s12-10), [EL84](#x-el84)) | Section 5.2, step 2. | 009 | - | ☐ |

<a id="s5"></a>

## 5. Calculations

<a id="s5-1"></a>
### 5.1 Segment 100 length

Rule ([S12.1](#x-s12-1), [EL84](#x-el84)): count every field of the segment - including Segment Type and Segment Length - plus one Field Separator after each of the 17 fields, even when the field is empty.

**Step 1 - TD-TC-025960.step1.purchase.json**

| No. | Field | Value counted | Characters | Field Separator | Running total |
|---|---|---|---|---|---|
| 1 | Segment Type | `100` | 3 | 1 | 4 |
| 2 | Segment Length | `088` | 3 | 1 | 8 |
| 3 | Information Byte | `0` | 1 | 1 | 10 |
| 4 | Terminal Identifier | `JX41894821001` | 13 | 1 | 24 |
| 5 | Prompt Code | `0040` | 4 | 1 | 29 |
| 6 | Account Number | `5560943194688547` | 16 | 1 | 46 |
| 7 | Card Discretionary Block Data | `31031019593388021110` | 20 | 1 | 67 |
| 8 | Encrypted PIN Block Data | (empty) | 0 | 1 | 68 |
| 9 | Pump/Lane Number | (empty) | 0 | 1 | 69 |
| 10 | Fuel Purchase Amount | (empty) | 0 | 1 | 70 |
| 11 | Nonfuel Amount | `1500` | 4 | 1 | 75 |
| 12 | Tax Amount | (empty) | 0 | 1 | 76 |
| 13 | Cash Amount | (empty) | 0 | 1 | 77 |
| 14 | Sequence Number | `259601` | 6 | 1 | 84 |
| 15 | Approval Number | (empty) | 0 | 1 | 85 |
| 16 | Local Date and Local Time | (empty) | 0 | 1 | 86 |
| 17 | Partial Approval Indicator | `1` | 1 | 1 | 88 |

Total **088**; the file declares `088`: **match**.

**Step 2 - TD-TC-025960.step2.reversal.json**

| No. | Field | Value counted | Characters | Field Separator | Running total |
|---|---|---|---|---|---|
| 1 | Segment Type | `100` | 3 | 1 | 4 |
| 2 | Segment Length | `078` | 3 | 1 | 8 |
| 3 | Information Byte | `0` | 1 | 1 | 10 |
| 4 | Terminal Identifier | `JX41894821001` | 13 | 1 | 24 |
| 5 | Prompt Code | `8040` | 4 | 1 | 29 |
| 6 | Account Number | `5560943194688547` | 16 | 1 | 46 |
| 7 | Card Discretionary Block Data | `3103` | 4 | 1 | 51 |
| 8 | Encrypted PIN Block Data | (empty) | 0 | 1 | 52 |
| 9 | Pump/Lane Number | (empty) | 0 | 1 | 53 |
| 10 | Fuel Purchase Amount | (empty) | 0 | 1 | 54 |
| 11 | Nonfuel Amount | `1500` | 4 | 1 | 59 |
| 12 | Tax Amount | (empty) | 0 | 1 | 60 |
| 13 | Cash Amount | (empty) | 0 | 1 | 61 |
| 14 | Sequence Number | `259601` | 6 | 1 | 68 |
| 15 | Approval Number | `QUF388` | 6 | 1 | 75 |
| 16 | Local Date and Local Time | (empty) | 0 | 1 | 76 |
| 17 | Partial Approval Indicator | `1` | 1 | 1 | 78 |

Total **078**; the file declares `078`: **match**.

<a id="s5-2"></a>
### 5.2 Segment 111 length

Rule ([S12.10](#x-s12-10), [EL84](#x-el84)): Field Separator after Field 1 and Field 2; none inside or between the tables; one after the final table.

**Step 1**

| Part | Value | Characters | Field Separator | Running total |
|---|---|---|---|---|
| Segment Type | `` | 0 | 1 | 1 |
| Segment Length | `` | 0 | 1 | 2 |

Total **002**; the file declares `None`: **MISMATCH**.

**Step 2**

| Part | Value | Characters | Field Separator | Running total |
|---|---|---|---|---|
| Segment Type | `` | 0 | 1 | 1 |
| Segment Length | `` | 0 | 1 | 2 |

Total **002**; the file declares `None`: **MISMATCH**.

<a id="s5-3"></a>
### 5.3 Card number check digit (Luhn) and expiry

ATL105 refers card numbers to the BUYPASS IIN Reference Manual ([EL2](#x-el2)); MasterCard numbers start with 51-55 or 2221-2720 and end with a Luhn check digit: from the right, double every second digit (subtract 9 above 9) and add everything; the sum must end in 0.

**`5560943194688547`**

| Position | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Digit | 5 | 5 | 6 | 0 | 9 | 4 | 3 | 1 | 9 | 4 | 6 | 8 | 8 | 5 | 4 | 7 |
| Doubled? | ×2 |  | ×2 |  | ×2 |  | ×2 |  | ×2 |  | ×2 |  | ×2 |  | ×2 |  |
| Value added | 1 | 5 | 3 | 0 | 9 | 4 | 6 | 1 | 9 | 4 | 3 | 8 | 7 | 5 | 8 | 7 |

Sum = 80 → check digit **valid**; starts with `55` → **in** the MasterCard range.

| Step | Card Discretionary Block Data | Format | Meaning | Check |
|---|---|---|---|---|
| 1 | `31031019593388021110` | - | - | not a 4-digit MMYY expiry (track data, or broken on purpose by a negative test) |
| 2 | `3103` | YYMM ([S10.1.8.2](#x-s10-1-8-2)) | March 2031 | step 1 MMYY `31031019593388021110` → YYMM `03101959338802111031`: **DIFFERENT** |

<a id="s6"></a>

## 6. Links between the steps

### 6.2 Step 2 (reversal) compared with step 1

| Check | Step 1 | Step 2 | Result | Expected | ATL105 | Your check |
|---|---|---|---|---|---|---|
| Sequence Number | `259601` | `259601` | same | same as the original | [EL86](#x-el86), [S10.1.2.1](#x-s10-1-2-1) | ☐ |
| Account Number | `5560943194688547` | `5560943194688547` | same | same as the original | [S2.3.1](#x-s2-3-1) | ☐ |
| Terminal Identifier (same device) | `JX41894821001` | `JX41894821001` | same | same as the original | [S2.3.1](#x-s2-3-1), [EL102](#x-el102) | ☐ |
| Nonfuel Amount | `1500` | `1500` | same | same as the original | [S2.3.1](#x-s2-3-1), [S10.1.2.1](#x-s10-1-2-1) | ☐ |
| Expiry (MMYY → YYMM) | `31031019593388021110` | `3103` | **DIFFERENT** | `03101959338802111031` | [S10.1.8.2](#x-s10-1-8-2) | ☐ |
| Approval Number | (empty) | `QUF388` | `QUF388` | Approval Number of the step 1 response | [EL5](#x-el5) | ☐ |
| Prompt Code | `0040` | `8040` | Purchase reversal | 8020 | [APP-G](#x-app-g) | ☐ |
| PAN Entry Mode (Table 005 pos. 1-2) | `None` | `None` | same | same as the original | [APP-J](#x-app-j) | ☐ |

Link rules written in the test case (`tx_legs[1].link_defs`):

| Type | Field | Page cited | Rule text in the test case |
|---|---|---|---|
| `carry_request_field` | Sequence Number | p.84 (printed 10-5) | The Sequence Number must be the Sequence Number contained in the original transaction. |
| `carry_response_field` | Approval Number | p.368 (printed 13-28) | Plan v7 W2: Element 5 (p.368) 'Required on reversals for matching information to the original purchase' - the Approval Number returned in the original transaction's RESPONSE (runtime link, never invented). |
| `carry_request_field` | Terminal Identifier | p.40 (printed 2-5) | Plan v7 W2: a follow-on of the same transaction is sent by the same device as its original (stated for TOR p.40 'A TOR must be sent from the same device as the original financial transaction request'; applied to every follow-on for matching). |
| `amount_relation` | Nonfuel Amount | p.84 (printed 10-5) | Plan v7 W2: p.84 'The amount in a Reversal (Void) request must be the amount approved in the original transaction response' (full approval: equal to the original requested amount). |

<a id="s7"></a>

## 7. Expected responses

Response Codes are listed in [EL83X](#x-el83x). Tier: ASSERT = taken from ATL105; FLAG / INFER = not fully grounded, to be confirmed.

| Step | Expected | Tier | Meaning | ATL105 basis | AI result | Your check |
|---|---|---|---|---|---|---|
| 1 | `0` | ASSERT | Approved—Purchase/Capture | [EL83X](#x-el83x) | PASS | ☐ |
| 2 | `0`, `2` | INFER | Approved—Purchase/Capture; Approved—Authorization only | [EL83X](#x-el83x) | REVIEW | ☐ |

<a id="s8"></a>

## 8. Citations written in the test case (`spec_basis`)

ATL105 quotes were checked word for word on the cited page by the AI validation; quotes from other documents (Petroleum Industry Processing Specification, EMV guide) are listed but not checked here.

| # | Source | Page cited | Quote | AI check | Your check |
|---|---|---|---|---|---|
| 1 | ATL105 | p.567 (printed Appendix I-18) | This table must be sent on subsequent transactions if, and only if, the original transaction received a UUID in Segment 112, Table 027. In that case, it must hold the UUID received in the original transaction. | PASS - Found word-for-word on the cited page | ☐ |
| 2 | ATL105 | p.135 (printed 10-56) | The following point-of-sale transactions can include loyalty card information: ... Purchase/Capture | PASS - Found word-for-word on the cited page | ☐ |
| 3 | ATL105 | p.81 (printed 10-2) | If a Pre-Auth transaction is approved offline, the full track data must be sent. Also if a Sale transaction is approved offline, the full track data must be sent | PASS - Found word-for-word on the cited page | ☐ |

<a id="s9"></a>

## 9. What is wrong, missing or to confirm - and how to check each finding by hand

| # | Kind | Finding | Step | Severity | Found by |
|---|---|---|---|---|---|
| [1](#i1) | Test data defect | The file is not a Financial Transaction Request | 1 | FAIL | Trained AI validator |
| [2](#i2) | Test data defect | Test data does not meet the test case's own rule check LEG-ENTRY-MODE | 1 | FAIL | Extended check |
| [3](#i3) | Test data defect | The file is not a Financial Transaction Request | 2 | FAIL | Trained AI validator |
| [4](#i4) | Test data defect | Test data does not meet the test case's own rule check LEG-ENTRY-MODE | 2 | FAIL | Extended check |
| [5](#i5) | Test case defect | The test claims Table 029 Universal Unique Identifier but the request does not send it | 1 | FAIL | Extended check |
| [6](#i6) | Test case issue to correct | The test case accepts several Response Codes instead of one | all | REVIEW | Trained AI validator |
| [7](#i7) | Awaiting client input / run-time value | Declared stand-in (awaiting_client_value): Account Number | 1 | FAIL | Extended check |
| [8](#i8) | Awaiting client input / run-time value | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | 1 | FAIL | Extended check |
| [9](#i9) | Awaiting client input / run-time value | Declared stand-in (awaiting_client_value): Loyalty Track 2 Data | 1 | FAIL | Extended check |
| [10](#i10) | Awaiting client input / run-time value | Loyalty Card Data Segment: content is synthesized, not client data | 1 | BLOCKED | Extended check |
| [11](#i11) | Awaiting client input / run-time value | Declared stand-in (awaiting_client_value): Account Number | 2 | FAIL | Extended check |
| [12](#i12) | Awaiting client input / run-time value | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | 2 | FAIL | Extended check |
| [13](#i13) | Awaiting client input / run-time value | Declared stand-in (awaiting_client_value): Loyalty Track 2 Data | 2 | FAIL | Extended check |
| [14](#i14) | Awaiting client input / run-time value | Loyalty Card Data Segment: content is synthesized, not client data | 2 | BLOCKED | Extended check |
| [15](#i15) | To confirm with BUYPASS / SME | Loyalty Card Data Segment: length depends on an unclear Field Separator rule | 1 | REVIEW | Extended check |
| [16](#i16) | To confirm with BUYPASS / SME | Loyalty Card Data Segment: length depends on an unclear Field Separator rule | 2 | REVIEW | Extended check |

<a id="i1"></a>

### 9.1 The file is not a Financial Transaction Request - Test data defect

| Item | Value |
|---|---|
| Where | TD-TC-025960.step1.purchase.json |
| Value | `Loyalty Card Transaction Request` |
| ATL105 | [S11.1](#x-s11-1) Section 11.1 Financial Transactions (Data Section No. 1), PDF p.167 (printed 11-4): "All Financial Transaction Requests contain Element Nos. 55 and 63." |
| Why | The test data root must be 'Financial Transaction Request' or 'EMV Financial Transaction Request'. |
| What it should be | Regenerate the test data file. |
| Defect id (summary / sheet) | D-11 |

**How to confirm by hand**

1. Where: TD-TC-025960.step1.purchase.json - value `Loyalty Card Transaction Request`.
2. ATL105: Section 11.1 Financial Transactions (Data Section No. 1), PDF p.167 (printed 11-4): "All Financial Transaction Requests contain Element Nos. 55 and 63.".
3. Compare: The test data root must be 'Financial Transaction Request' or 'EMV Financial Transaction Request'.

Your conclusion: ☐ Agree ☐ Disagree - note: ____________

<a id="i2"></a>

### 9.2 Test data does not meet the test case's own rule check LEG-ENTRY-MODE - Test data defect

| Item | Value |
|---|---|
| Where | test case rule_checks LEG-ENTRY-MODE (step 1) |
| Value | `Table 005 is not sent` |
| ATL105 | - |
| Why | The test case asserts 'Appendix J PAN Entry Mode (Table 005 positions 1-2, p.638; follow-on 90 -> 02)' (table_slice_in, expect hold), but in the test data: Table 005 is not sent. |
| What it should be | Correct the test data (or the rule check) so that the assertion holds. |
| Defect id (summary / sheet) | D-07 |

**How to confirm by hand**

1. Where: test case rule_checks LEG-ENTRY-MODE (step 1) - value `Table 005 is not sent`.
2. Compare: The test case asserts 'Appendix J PAN Entry Mode (Table 005 positions 1-2, p.638; follow-on 90 -> 02)' (table_slice_in, expect hold), but in the test data: Table 005 is not sent.

Your conclusion: ☐ Agree ☐ Disagree - note: ____________

<a id="i3"></a>

### 9.3 The file is not a Financial Transaction Request - Test data defect

| Item | Value |
|---|---|
| Where | TD-TC-025960.step2.reversal.json |
| Value | `Loyalty Card Transaction Request` |
| ATL105 | [S11.1](#x-s11-1) Section 11.1 Financial Transactions (Data Section No. 1), PDF p.167 (printed 11-4): "All Financial Transaction Requests contain Element Nos. 55 and 63." |
| Why | The test data root must be 'Financial Transaction Request' or 'EMV Financial Transaction Request'. |
| What it should be | Regenerate the test data file. |
| Defect id (summary / sheet) | D-11 |

**How to confirm by hand**

1. Where: TD-TC-025960.step2.reversal.json - value `Loyalty Card Transaction Request`.
2. ATL105: Section 11.1 Financial Transactions (Data Section No. 1), PDF p.167 (printed 11-4): "All Financial Transaction Requests contain Element Nos. 55 and 63.".
3. Compare: The test data root must be 'Financial Transaction Request' or 'EMV Financial Transaction Request'.

Your conclusion: ☐ Agree ☐ Disagree - note: ____________

<a id="i4"></a>

### 9.4 Test data does not meet the test case's own rule check LEG-ENTRY-MODE - Test data defect

| Item | Value |
|---|---|
| Where | test case rule_checks LEG-ENTRY-MODE (step 2) |
| Value | `Table 005 is not sent` |
| ATL105 | - |
| Why | The test case asserts 'Appendix J PAN Entry Mode (Table 005 positions 1-2, p.638; follow-on 90 -> 02)' (table_slice_in, expect hold), but in the test data: Table 005 is not sent. |
| What it should be | Correct the test data (or the rule check) so that the assertion holds. |
| Defect id (summary / sheet) | D-07 |

**How to confirm by hand**

1. Where: test case rule_checks LEG-ENTRY-MODE (step 2) - value `Table 005 is not sent`.
2. Compare: The test case asserts 'Appendix J PAN Entry Mode (Table 005 positions 1-2, p.638; follow-on 90 -> 02)' (table_slice_in, expect hold), but in the test data: Table 005 is not sent.

Your conclusion: ☐ Agree ☐ Disagree - note: ____________

<a id="i5"></a>

### 9.5 The test claims Table 029 Universal Unique Identifier but the request does not send it - Test case defect

| Item | Value |
|---|---|
| Where | TD-TC-025960.step1.purchase.json -> Variable Information Data Segment |
| Value | `Segment 111 tables sent: ` |
| ATL105 | [EL111](#x-el111) Element 111 Variable Information Indicator (Chapter 13), PDF p.422 (printed 13-82): "Fixed length of 3 alphanumeric characters" |
| Why | The objective "Happy path: Purchase/Capture (returns Universal Unique Identifier) -> Purchase Reversal sending Table 029 Universal Unique Identifier" says the request carries Table 029 Universal Unique Identifier, but the test data does not contain it and the test case names no missing input (status `blocked_verification`). An approval would only prove that the request without Table 029 Universal Unique Identifier is approved - not that Table 029 Universal Unique Identifier is handled. |
| What it should be | Add Table 029 to Segment 111 with the data its Appendix I layout requires and recalculate the Segment 111 length - or keep the test out of 'ready' with the missing data named as an open item. |
| Defect id (summary / sheet) | C-10 |

**How to confirm by hand**

1. Where: TD-TC-025960.step1.purchase.json -> Variable Information Data Segment - value `Segment 111 tables sent: `.
2. ATL105: Element 111 Variable Information Indicator (Chapter 13), PDF p.422 (printed 13-82): "Fixed length of 3 alphanumeric characters".
3. Compare: The objective "Happy path: Purchase/Capture (returns Universal Unique Identifier) -> Purchase Reversal sending Table 029 Universal Unique Identifier" says the request carries Table 029 Universal Unique Identifier, but the test data does not contain it and the test case names no missing input (status `blocked_verification`). An approval would only prove that the request without Table 029 Universal Unique Identifier is approved - not that Table 029 Universal Unique Identifier is handled.

Your conclusion: ☐ Agree ☐ Disagree - note: ____________

<a id="i6"></a>

### 9.6 The test case accepts several Response Codes instead of one - Test case issue to correct

| Item | Value |
|---|---|
| Where | test case expected_response.response_code (step 2) |
| Value | `any of 0, 2` |
| ATL105 | [EL83X](#x-el83x) Element 83 Response Code (Chapter 13), PDF p.404 (printed 13-64): "0 Approved—Purchase/Capture"<br>[EL83X](#x-el83x) Element 83 Response Code (Chapter 13), PDF p.404 (printed 13-64): "2 Approved—Authorization only" |
| Why | The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns. |
| What it should be | State the one expected Response Code for this transaction type (from BUYPASS or a reference run). |
| Defect id (summary / sheet) | C-04 |

**How to confirm by hand**

1. Where: test case expected_response.response_code (step 2) - value `any of 0, 2`.
2. ATL105: Element 83 Response Code (Chapter 13), PDF p.404 (printed 13-64): "0 Approved—Purchase/Capture"; Element 83 Response Code (Chapter 13), PDF p.404 (printed 13-64): "2 Approved—Authorization only".
3. Compare: The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns.

Your conclusion: ☐ Agree ☐ Disagree - note: ____________

<a id="i7"></a>

### 9.7 Declared stand-in (awaiting_client_value): Account Number - Awaiting client input / run-time value

| Item | Value |
|---|---|
| Where | TD-TC-025960.step1.purchase.json -> Standard Message Data Segment -> AccountNumber |
| Value | `5560943194688547` |
| ATL105 | - |
| Why | Declared stand-in: test_data_meta/TD-TC-025960.step1.purchase.meta.json lists AccountNumber = '5560943194688547' as awaiting_client_value. The validator reported D-06 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5560943194688547'. |
| What it should be | Client to supply the value; recalculate the segment length when it is filled in. |
| Defect id (summary / sheet) | I-12 |

**How to confirm by hand**

1. Where: TD-TC-025960.step1.purchase.json -> Standard Message Data Segment -> AccountNumber - value `5560943194688547`.
2. Compare: Declared stand-in: test_data_meta/TD-TC-025960.step1.purchase.meta.json lists AccountNumber = '5560943194688547' as awaiting_client_value. The validator reported D-06 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5560943194688547'.

Your conclusion: ☐ Agree ☐ Disagree - note: ____________

<a id="i8"></a>

### 9.8 Declared stand-in (awaiting_client_value): Card Discretionary Block Data - Awaiting client input / run-time value

| Item | Value |
|---|---|
| Where | TD-TC-025960.step1.purchase.json -> Standard Message Data Segment -> CardDiscretionaryBlockData |
| Value | `31031019593388021110` |
| ATL105 | - |
| Why | Declared stand-in: test_data_meta/TD-TC-025960.step1.purchase.meta.json lists CardDiscretionaryBlockData = '31031019593388021110' as awaiting_client_value (replaced by data read from the card (p.371) of the client's test card, together with its Account Number). The validator reported D-06 X_TD_DIFFERS_FROM_TC: Card Discretionary Block Data is sent although the test case omits it - The test case leaves Card Discretionary Block Data out (method awaiting_client_value), but the file sends '31031019593388021110'. |
| What it should be | Client to supply the value; recalculate the segment length when it is filled in. |
| Defect id (summary / sheet) | I-12 |

**How to confirm by hand**

1. Where: TD-TC-025960.step1.purchase.json -> Standard Message Data Segment -> CardDiscretionaryBlockData - value `31031019593388021110`.
2. Compare: Declared stand-in: test_data_meta/TD-TC-025960.step1.purchase.meta.json lists CardDiscretionaryBlockData = '31031019593388021110' as awaiting_client_value (replaced by data read from the card (p.371) of the client's test card, together with its Account Number). The validator reported D-06 X_TD_DIFFERS_FROM_TC: Card Discretionary Block Data is sent although the test case omits it - The test case leaves Card Discretionary Block Data out (method awaiting_client_value), but the file sends '31031019593388021110'.

Your conclusion: ☐ Agree ☐ Disagree - note: ____________

<a id="i9"></a>

### 9.9 Declared stand-in (awaiting_client_value): Loyalty Track 2 Data - Awaiting client input / run-time value

| Item | Value |
|---|---|
| Where | TD-TC-025960.step1.purchase.json -> Loyalty Card Data Segment -> LoyaltyTrack2Data |
| Value | `25053942068204728356593852548325402785` |
| ATL105 | - |
| Why | Declared stand-in: test_data_meta/TD-TC-025960.step1.purchase.meta.json lists LoyaltyTrack2Data = '25053942068204728356593852548325402785' as awaiting_client_value. The validator reported D-06 X_TD_DIFFERS_FROM_TC: Loyalty Track 2 Data is sent although the test case omits it - The test case leaves Loyalty Track 2 Data out (method awaiting_client_value), but the file sends '25053942068204728356593852548325402785'. |
| What it should be | Client to supply the value; recalculate the segment length when it is filled in. |
| Defect id (summary / sheet) | I-12 |

**How to confirm by hand**

1. Where: TD-TC-025960.step1.purchase.json -> Loyalty Card Data Segment -> LoyaltyTrack2Data - value `25053942068204728356593852548325402785`.
2. Compare: Declared stand-in: test_data_meta/TD-TC-025960.step1.purchase.meta.json lists LoyaltyTrack2Data = '25053942068204728356593852548325402785' as awaiting_client_value. The validator reported D-06 X_TD_DIFFERS_FROM_TC: Loyalty Track 2 Data is sent although the test case omits it - The test case leaves Loyalty Track 2 Data out (method awaiting_client_value), but the file sends '25053942068204728356593852548325402785'.

Your conclusion: ☐ Agree ☐ Disagree - note: ____________

<a id="i10"></a>

### 9.10 Loyalty Card Data Segment: content is synthesized, not client data - Awaiting client input / run-time value

| Item | Value |
|---|---|
| Where | TD-TC-025960.step1.purchase.json -> Loyalty Card Data Segment |
| Value | `format_synthesis` |
| ATL105 |  Section 12.7 Loyalty Card Data Segment, PDF p.238 (printed 12-21): "It has a maximum length of 142 alphanumeric characters" |
| Why | The test case generated the Segment 108 values itself (format_synthesis); they are placeholders, so BUYPASS cannot be expected to approve them. Needed: the merchant's loyalty program data and loyalty card. |
| What it should be | Client to supply the merchant's loyalty program data and loyalty card; keep the test case out of 'ready' until then. |
| Defect id (summary / sheet) | I-06 |

**How to confirm by hand**

1. Open [test_cases.jsonl line 70](../../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L70): `request["Network Token Data Request"]["Network Token Data"]` has `method` = `spec_tlv_composite` and the flag SPEC_TLV_COMPOSITE "... provisional placeholder data".
2. Read [S12.38](#x-s12-38): the segment carries Network Token information sent from Ucom; a merchant entitled to First Data provisioned Network Tokens sends it.
3. Conclusion: the token `001` and its expiry `002` are made up, and whether MERCHANT 01 is entitled to network tokens is not known (other test cases of the same generator mark Segment 153 PENDING_CLIENT_CAPABILITY). An approval cannot be expected until the client supplies a real token. Status should not be 'ready'.

Your conclusion: ☐ Agree ☐ Disagree - note: ____________

<a id="i11"></a>

### 9.11 Declared stand-in (awaiting_client_value): Account Number - Awaiting client input / run-time value

| Item | Value |
|---|---|
| Where | TD-TC-025960.step2.reversal.json -> Standard Message Data Segment -> AccountNumber |
| Value | `5560943194688547` |
| ATL105 | - |
| Why | Declared stand-in: test_data_meta/TD-TC-025960.step2.reversal.meta.json lists AccountNumber = '5560943194688547' as awaiting_client_value. The validator reported D-06 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5560943194688547'. |
| What it should be | Client to supply the value; recalculate the segment length when it is filled in. |
| Defect id (summary / sheet) | I-12 |

**How to confirm by hand**

1. Where: TD-TC-025960.step2.reversal.json -> Standard Message Data Segment -> AccountNumber - value `5560943194688547`.
2. Compare: Declared stand-in: test_data_meta/TD-TC-025960.step2.reversal.meta.json lists AccountNumber = '5560943194688547' as awaiting_client_value. The validator reported D-06 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5560943194688547'.

Your conclusion: ☐ Agree ☐ Disagree - note: ____________

<a id="i12"></a>

### 9.12 Declared stand-in (awaiting_client_value): Card Discretionary Block Data - Awaiting client input / run-time value

| Item | Value |
|---|---|
| Where | TD-TC-025960.step2.reversal.json -> Standard Message Data Segment -> CardDiscretionaryBlockData |
| Value | `3103` |
| ATL105 | - |
| Why | Declared stand-in: test_data_meta/TD-TC-025960.step2.reversal.meta.json lists CardDiscretionaryBlockData = '3103' as awaiting_client_value (replaced by expiration date YYMM (follow-on, p.105) of the client's test card, together with its Account Number). The validator reported D-06 X_TD_DIFFERS_FROM_TC: Card Discretionary Block Data is sent although the test case omits it - The test case leaves Card Discretionary Block Data out (method awaiting_client_value), but the file sends '3103'. |
| What it should be | Client to supply the value; recalculate the segment length when it is filled in. |
| Defect id (summary / sheet) | I-12 |

**How to confirm by hand**

1. Where: TD-TC-025960.step2.reversal.json -> Standard Message Data Segment -> CardDiscretionaryBlockData - value `3103`.
2. Compare: Declared stand-in: test_data_meta/TD-TC-025960.step2.reversal.meta.json lists CardDiscretionaryBlockData = '3103' as awaiting_client_value (replaced by expiration date YYMM (follow-on, p.105) of the client's test card, together with its Account Number). The validator reported D-06 X_TD_DIFFERS_FROM_TC: Card Discretionary Block Data is sent although the test case omits it - The test case leaves Card Discretionary Block Data out (method awaiting_client_value), but the file sends '3103'.

Your conclusion: ☐ Agree ☐ Disagree - note: ____________

<a id="i13"></a>

### 9.13 Declared stand-in (awaiting_client_value): Loyalty Track 2 Data - Awaiting client input / run-time value

| Item | Value |
|---|---|
| Where | TD-TC-025960.step2.reversal.json -> Loyalty Card Data Segment -> LoyaltyTrack2Data |
| Value | `19375874138676354238218895019277009243` |
| ATL105 | - |
| Why | Declared stand-in: test_data_meta/TD-TC-025960.step2.reversal.meta.json lists LoyaltyTrack2Data = '19375874138676354238218895019277009243' as awaiting_client_value. The validator reported D-06 X_TD_DIFFERS_FROM_TC: Loyalty Track 2 Data is sent although the test case omits it - The test case leaves Loyalty Track 2 Data out (method awaiting_client_value), but the file sends '19375874138676354238218895019277009243'. |
| What it should be | Client to supply the value; recalculate the segment length when it is filled in. |
| Defect id (summary / sheet) | I-12 |

**How to confirm by hand**

1. Where: TD-TC-025960.step2.reversal.json -> Loyalty Card Data Segment -> LoyaltyTrack2Data - value `19375874138676354238218895019277009243`.
2. Compare: Declared stand-in: test_data_meta/TD-TC-025960.step2.reversal.meta.json lists LoyaltyTrack2Data = '19375874138676354238218895019277009243' as awaiting_client_value. The validator reported D-06 X_TD_DIFFERS_FROM_TC: Loyalty Track 2 Data is sent although the test case omits it - The test case leaves Loyalty Track 2 Data out (method awaiting_client_value), but the file sends '19375874138676354238218895019277009243'.

Your conclusion: ☐ Agree ☐ Disagree - note: ____________

<a id="i14"></a>

### 9.14 Loyalty Card Data Segment: content is synthesized, not client data - Awaiting client input / run-time value

| Item | Value |
|---|---|
| Where | TD-TC-025960.step2.reversal.json -> Loyalty Card Data Segment |
| Value | `format_synthesis` |
| ATL105 |  Section 12.7 Loyalty Card Data Segment, PDF p.238 (printed 12-21): "It has a maximum length of 142 alphanumeric characters" |
| Why | The test case generated the Segment 108 values itself (format_synthesis); they are placeholders, so BUYPASS cannot be expected to approve them. Needed: the merchant's loyalty program data and loyalty card. |
| What it should be | Client to supply the merchant's loyalty program data and loyalty card; keep the test case out of 'ready' until then. |
| Defect id (summary / sheet) | I-06 |

**How to confirm by hand**

1. Open [test_cases.jsonl line 70](../../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_cases/test_cases.jsonl#L70): `request["Network Token Data Request"]["Network Token Data"]` has `method` = `spec_tlv_composite` and the flag SPEC_TLV_COMPOSITE "... provisional placeholder data".
2. Read [S12.38](#x-s12-38): the segment carries Network Token information sent from Ucom; a merchant entitled to First Data provisioned Network Tokens sends it.
3. Conclusion: the token `001` and its expiry `002` are made up, and whether MERCHANT 01 is entitled to network tokens is not known (other test cases of the same generator mark Segment 153 PENDING_CLIENT_CAPABILITY). An approval cannot be expected until the client supplies a real token. Status should not be 'ready'.

Your conclusion: ☐ Agree ☐ Disagree - note: ____________

<a id="i15"></a>

### 9.15 Loyalty Card Data Segment: length depends on an unclear Field Separator rule - To confirm with BUYPASS / SME

| Item | Value |
|---|---|
| Where | TD-TC-025960.step1.purchase.json -> Loyalty Card Data Segment -> SegmentLength |
| Value | `120` |
| ATL105 |  Section 12.7 Loyalty Card Data Segment, PDF p.238 (printed 12-21): "All fields are separated by Field Separators, with a Field Separator following Field No. 13."<br> Section 12.7 Loyalty Card Data Segment, PDF p.238 (printed 12-21): "It has a maximum length of 142 alphanumeric characters" |
| Why | '120' assumes a Field Separator after every field (120). ATL105 reads differently for this segment - Field Separators up to Field 13 only (literal reading of p.238): 118. |
| What it should be | Confirm the Field Separator rule of this segment with BUYPASS. |
| Defect id (summary / sheet) | S-03 |

**How to confirm by hand**

1. Open [TD-TC-025960.step1.purchase.json](../../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025960.step1.purchase.json): `SegmentLengthIndicator` = `120`.
2. Do the calculation in [section 5.4](#s5-4) with the ATL105 text of [S12.38](#x-s12-38).
3. Conclusion: the declared value is right only if a Field Separator follows every field; ATL105 states the separator only between Fields 1 and 2. Confirm with BUYPASS.

Your conclusion: ☐ Agree ☐ Disagree - note: ____________

<a id="i16"></a>

### 9.16 Loyalty Card Data Segment: length depends on an unclear Field Separator rule - To confirm with BUYPASS / SME

| Item | Value |
|---|---|
| Where | TD-TC-025960.step2.reversal.json -> Loyalty Card Data Segment -> SegmentLength |
| Value | `120` |
| ATL105 |  Section 12.7 Loyalty Card Data Segment, PDF p.238 (printed 12-21): "All fields are separated by Field Separators, with a Field Separator following Field No. 13."<br> Section 12.7 Loyalty Card Data Segment, PDF p.238 (printed 12-21): "It has a maximum length of 142 alphanumeric characters" |
| Why | '120' assumes a Field Separator after every field (120). ATL105 reads differently for this segment - Field Separators up to Field 13 only (literal reading of p.238): 118. |
| What it should be | Confirm the Field Separator rule of this segment with BUYPASS. |
| Defect id (summary / sheet) | S-03 |

**How to confirm by hand**

1. Open [TD-TC-025960.step2.reversal.json](../../../../../../../../Downloads/65_BR_dump_27_11/first_data_loyalty_solutions_loyalty/test_data/TD-TC-025960.step2.reversal.json): `SegmentLengthIndicator` = `120`.
2. Do the calculation in [section 5.4](#s5-4) with the ATL105 text of [S12.38](#x-s12-38).
3. Conclusion: the declared value is right only if a Field Separator follows every field; ATL105 states the separator only between Fields 1 and 2. Confirm with BUYPASS.

Your conclusion: ☐ Agree ☐ Disagree - note: ____________

<a id="s10"></a>

## 10. Checks across test cases

| Check | Result | Detail |
|---|---|---|
| Sequence Number step 1 `259601` | PASS | new transaction: unique on terminal JX41894821001 across all 234 test cases |
| Sequence Number step 2 `259601` | PASS | follow-on: carries / is meant to carry the step 1 number |

<a id="s11"></a>

## 11. ATL105 text used in this guide

Copied from the BUYPASS Platform ATL105 Message Format Specifications, release 2026-4 (October 09, 2026). Each line below was found on the stated PDF page when this guide was generated.

<a id="x-s2-3-1"></a>

### [S2.3.1] Section 2.3.1 Time-out by Customer's Host/Controller/POS System

*PDF p.40 (printed 2-5)*

> A time-out occurs at the customer’s host/controller/POS system when either of the following situations occurs:<br>• The customer’s 30-second response interval expires without a response from BUYPASS.<br>• A response from BUYPASS is received after the customer’s 30-second response interval expires.
>
> If the customer’s host/controller/POS system receives a late response to the original transaction request from BUYPASS, the late response is ignored.
>
> Once a time-out occurs for a device, the customer’s host/controller/POS system formats a TOR, which is queued in the customer’s host/controller/POS system until the next financial transaction is initiated for that device. A TOR must be sent from the same device as the original financial transaction request that resulted in the TOR.
>
> The Sequence Number, Account Number, and dollar amount—assigned by the customer’s host/controller/POS system—are the elements used to match a request with its respective response. The Sequence Number of a TOR must be the same as the Sequence Number of the financial transaction being reversed. Each time any financial transaction request is forwarded to BUYPASS, the financial transaction should be assigned a new Sequence Number by the customer’s host/controller/POS system.
>
> Any response from BUYPASS to a TOR, whether it is an approval or a decline, is considered a valid response and should clear the TOR from the customer’s host/controller/POS queue.
>
> BUYPASS declines a TOR request as an unmatched reversal when BUYPASS has not received the original financial transaction request related to the TOR; or when the original financial transaction has already been reversed.

<a id="x-s10-1-1"></a>

### [S10.1.1] Section 10.1.1 Card Requirements (10.1.1.1 Expiration Date, 10.1.1.3 Manual Entry)

*PDF p.81 (printed 10-2)*

> 10.1.1.1 Expiration Date
>
> The device performs expiration date validation in a credit card transaction.
>
> Note: Dates up to and including December, 2049 (Format: 1249) are assumed to be in the twenty-first century.
>
> 10.1.1.3 Manual Entry
>
> Manual entry is allowed on a credit card transaction. If the device is unable to read the card's magnetic strip, it should prompt the user to swipe the card again—up to three times. If unable to read the magnetic strip after three attempts, the device should prompt for manual entry of the Account Number and Expiration Date (Format: MMYY).
>
> Note: If manual entry is used, this fact is indicated on the receipt and journal by an asterisk (\*) before the Account Number.

<a id="x-s10-1-2-1"></a>

### [S10.1.2.1] Section 10.1.2.1 Partial Approval Transaction

*PDF p.84 (printed 10-5)*

> A Partial Approval transaction enables a merchant to receive approval for the amount available on the presented credit card when the account balance is more or less than the amount of the Transaction Request.
>
> Credit networks supporting the Partial Approval transaction return an approval containing the following information:<br>Note: This information is returned when a Partial Approval Indicator value of 1 is sent in Partial Approval Indicator (Element No. 121).<br>• A Response Code (Element No. 83) value of F (Indicates “approval, partial amount approved.”)<br>• Approved Amount (Element No. 6) contains the approved partial amount, and the POS device must prompt for payment of the remaining balance due on the sale.<br>• The card balance—if returned by the issuer—is in the Additional Information Data Segment (Segment No. 112).
>
> Partial Approval transactions are supported for:<br>• POS Purchase<br>• POS Authorization Only<br>• CAT Authorization Only
>
> The amount in a Reversal (Void) request must be the amount approved in the original transaction response when a transaction has been partially approved. BUYPASS supports reversal of a partially approved original authorization and NOT a partial reversal of an original transaction.
>
> The amount in a TOR request must be the amount requested in the original transaction response when a transaction has been partially approved.
>
> The Sequence Number must be the Sequence Number contained in the original transaction request.

<a id="x-s10-1-8-2"></a>

### [S10.1.8.2] Section 10.1.8.2 Track Support Requirements

*PDF p.94-95 (printed 10-15 to 10-16)*

> The host message should only contain the following card data information in the Account Number and Card Discretionary Block Data fields:<br>• Account Number<br>• Expiration Date (Field format: YYMM)
>
> Note: These two items must be separated by an “=” sign, rather than a Field Separator.
>
> • The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date (Storage format – YYMM). No other

*PDF p.95 (printed 10-16):*

> Card Discretionary Data field follows the 4-digit Expiration Date. This scenario applies only to the following credit transactions:<br>• Credit Completions<br>• Credit POS Purchase Reversals<br>• Credit Time Out Reversals<br>• Credit POS Cancellations<br>• Credit Cancellations

<a id="x-s11-1"></a>

### [S11.1] Section 11.1 Financial Transactions - layout of a Financial Transaction Request

*PDF p.167-168 (printed 11-4 to 11-5)*

> All Financial Transaction Requests contain Element Nos. 55 and 63.
>
> Note: A Field Separator separates Field Nos. 1 and 2; and a Field Separator follows Field No. 2.

| Field No. | Ele. No. | Element Name | Len. | Entry (R/O/C) | Description | PDF p. |
|---|---|---|---|---|---|---|
| 1 | 55 | Message Format Version Identifier | 6 | R | Identifies the message format type and release version. | 167 |
| 2 | 63 | Number of Segments | 2 | R | Identifies the number of BUYPASS-defined segments included in the message. | 167 |

> All Financial Transaction Requests contain Segment No. 100.

| Field No. | Seg. No. | Segment Name | Max. Len. | Entry (R/O/C) | Description | PDF p. |
|---|---|---|---|---|---|---|
| 3 | 100 | Standard Message Data Segment | 218 | R | Contains the standard data required for all financial transactions. This segment is the only segment required for all financial transactions. | 167 |

*PDF p.168 (printed 11-5):*

> All Financial Transaction Requests contain none, one, or more of the following data segments in Field Nos. 4–9.

| Field No. | Seg. No. | Segment Name | Max. Len. | Entry (R/O/C) | Description | PDF p. |
|---|---|---|---|---|---|---|
| 4–9 | 111 | Variable Information Data Segment | 999 | C | Contains data elements unique to transactions requiring variable information. | 168 |

<a id="x-s12-1"></a>

### [S12.1] Section 12.1 Standard Message Data Segment (Segment 100)

*PDF p.223-225 (printed 12-6 to 12-8)*

> It is the only required data segment on all Financial Transaction Request messages.
>
> Any trailing fields within the data segment that are not needed should not be transmitted. For example, if a data segment has five fields defined, but the last two fields are optional, only three fields should be transmitted with the third field followed by a Field Separator.
>
> Note: All fields are separated by a Field Separator. When a field is not populated, still send the Field Separator.

| Field No. | Element No. | Element Name | Len. | Entry (R/O/C) | Description | PDF p. |
|---|---|---|---|---|---|---|
| 1 | 85 | Segment Type | 3 | R | Identifies the type of data segment being formatted. Fixed value: 100 Source: Device | 223 |
| 2 | 84 | Segment Length | 3 | R | Identifies the data segment’s length, including Segment Type’s length and Field Separators. Source: Device | 223 |
| 3 | 44 | Information Byte | 1 | R | Indicates whether the request is a single-message request or a multimessage request. Source: Device | 223 |
| 4 | 102 | Terminal Identifier | Var. | R | Identifies the device by Device Type, State Code, BUYPASS Merchant Number, and Device Number. Source: Device | 223 |
| 5 | 78 | Prompt Code | 4 | R | Identifies the Transaction Type and Card Type. Source: Device | 223 |
| 6 | 2 | Account Number | Var. | R | Identifies a portion of the cardholder’s account number or identification number. Source: Device | 224 |
| 7 | 12 | Card Discretionary Block Data | 51 | C | Identifies the card’s expiration date and discretionary data. Source: Device | 224 |
| 8 | 33 | Encrypted PIN Block Data | 36 | C | For DUKPT PIN encryption, this is a 16- to 20-byte KSN plus a 16-byte PIN block. Source: Cardholder | 224 |
| 9 | 79 | Pump/Lane Number | 2 | C | Identifies the pump or lane number at the point-of-service location. Source: Device | 224 |
| 10 | 41 | Fuel Purchase Amount | 8 | C | Identifies the net total dollar amount of all fuel purchase amounts less any applicable discounts and/or coupons. Source: Device | 224 |
| 11 | 58 | Nonfuel Amount | 8 | C | Identifies the total net dollar amount of all nonfuel, noncash, and nontax amounts less any applicable discounts and/or coupons. Source: Device | 224 |
| 12 | 99 | Tax Amount | 8 | C | Identifies the total dollar amount of all tax amounts. Source: Device | 224 |
| 13 | 17 | Cash Amount | 8 | C | Identifies the total dollar amount of all cash amounts. Source: Device | 224 |
| 14 | 86 | Sequence Number | 6 | R | Identifies the unique transaction sequence number assigned to and associated with a transaction throughout its life. Source: Device | 224 |
| 15 | 5 | Approval Number | 6 | C | Identifies the assigned Approval Number. Source: Device | 224 |
| 16 | 49 | Local Date and Local Time | 10 | C | Identifies the local date and local time of the preauthorized transaction. Source: Device | 225 |
| 17 | 121 | Partial Approval Indicator | 1 | R | Indicates whether or not a merchant supports credit/debit Partial Approvals. Source: Device | 225 |

<a id="x-s12-10"></a>

### [S12.10] Section 12.10 Variable Information Data Segment (Segment 111)

*PDF p.246 (printed 12-29)*

> This section describes Data Segment No. 111, Variable Information Data Segment.
>
> This data segment can appear in any of the fields in data Section No. 3.
>
> It has a maximum length of 999 alphanumeric characters (01–999/a-z/A–Z).
>
> Note: There is a Field Separator between Field Nos. 1 and 2 and between Field No. 2 and Variable Information Section. Field Separators are not between the elements in Variable Information Section. Field Separators are not between repetitions of Variable Information Section. A Field Separator follows the final Variable Information Section.

| Field No. | Element No. | Element Name | Len. | Entry (R/O/C) | Description | PDF p. |
|---|---|---|---|---|---|---|
| 1 | 85 | Segment Type | 3 | R | Identifies the type of data segment being formatted. Fixed value: 111 Source: Device | 246 |
| 2 | 84 | Segment Length | 3 | R | Identifies the data segment’s length, including Segment Type’s length and Field Separators. Source: Device | 246 |

> Variable Information Section: This section is repeated—by Variable Information Indicator—for a total variable length of up to 991 bytes. The Field Separator that follows Field No. 5 is included with the last repetition.

| Field No. | Element No. | Element Name | Len. | Entry (R/O/C) | Description | PDF p. |
|---|---|---|---|---|---|---|
| 3 | 111 | Variable Information Indicator | 3 | R | Identifies the type of variable information. Source: Device | 246 |
| 4 | 112 | Variable Information Length | 3 | R | Identifies the length of Variable Information (Element No. 113). Source: Device | 246 |
| 5 | 113 | Variable Information | Var. | R | Identifies the variable information. Source: Device | 246 |

<a id="x-s12-38"></a>

### [S12.38] Section 12.38 Network Token Data Request Segment (Segment 153)

*PDF p.310-312 (printed 12-93 to 12-95)*

> This segment is used to send Network Token transaction information from Ucom to BUYPASS.
>
> This section describes Data Segment No. 153, Network Token Data Request Segment.
>
> The sub-segments will be in the standard TLV format (sub-segment type, sub-segment length, sub-segment value). There is a Field Separator between Field Nos. 1 and 2. Field Separators are not there between the elements in Network Token Data Layouts.
>
> When a merchant is entitled to use both First Data provisioned Network Tokens and Auth Optimization service, the merchant is required to send the same and exact information from the original transaction request in all the follow-up transactions (Reversals, Completions, Cancellations, Void of Merchandise Return, Timeout Reversals).

| Field No. | Element No. | Element Name | Len. | Entry (R/O/C) | Description | PDF p. |
|---|---|---|---|---|---|---|
| 1 | 85 | Segment Type | 3 | R | Indicates the type of data segment being formatted Fixed Value 153 | 310 |
| 2 | 84 | Segment Length Indicator | 3 | R | Indicates the data segment length including the Segment Type length | 310 |
| 3 | 239 | Network Token Data | 999 | R | All or some of the Network Token sub-segment data is specified below. Data is in <tag><len><data> format. | 310 |

| Table | Table ID | Table Length | Table Data | PDF p. |
|---|---|---|---|---|
| Network Token | n3 Fixed value: 001 | n3 Variable | n Max. Len.: 19 Identifies the Network Token Data. | 311 |
| Network Token Expiration Date | n3 Fixed value: 002 | n3 Fixed Value: 004 | n Fixed Len.: 4 Identifies the Network Token Expiration Date. Format: YYMM | 311 |
| Network Token Input Indicator | n3 Fixed value: 004 | n3 Fixed Value: 001 | an Network Token Input Indicator | 311 |

*PDF p.312 (printed 12-95):*

> Identifies that the Token or PAN is sent by the merchant<br>Valid values are:<br>Y – Network Token<br>N – Clear PAN
>
> Network Token PAN Indicator<br>Field Attributes Description<br>Table ID n3 Fixed value: 006
>
> Identifies that the original transaction is authorized by either PAN or Token. This data is applicable only to subsequent transactions (Example: Reversal, Completion, Cancellation).

<a id="x-el2"></a>

### [EL2] Element 2 Account Number (Chapter 13)

*PDF p.363-365 (printed 13-23 to 13-25)*

> Number: 2 Name: Account Number
>
> Character Type: ANS Maximum Length: Non-TransArmor (all requests): 24 bytes

*PDF p.364 (printed 13-24):*

> Non-TransArmor—Initial Transaction—Request: Format: 123456789012nn…nn Where 123456789012nn…nn = a variable length (up to 24 alphanumeric bytes) Account Number.
>
> Purpose: Non-TransArmor: Identifies the card or account.

*PDF p.365 (printed 13-25):*

> Valid Codes/Values: Credit, debit, and EBT cards: Please refer to the most recent version of BUYPASS® Platform Issuer Identification Number (IIN) Reference Manual.

<a id="x-el5"></a>

### [EL5] Element 5 Approval Number (Chapter 13)

*PDF p.368 (printed 13-28)*

> Number: 5 Name: Approval Number
>
> Character Type: AN Maximum Length: 6 bytes
>
> Representation: Fixed length of six alphanumeric characters; space-filled
>
> Purpose: Identifies the assigned Approval Number.
>
> Processing Rules: Required on reversals for matching information to the original purchase. If it is included in a Purchase Request, then the Purchase Request is considered preauthorized, and BUYPASS does not go out for authorization.
>
> Valid Codes/Values: Any alphanumeric representation, including spaces

<a id="x-el12"></a>

### [EL12] Element 12 Card Discretionary Block Data (Chapter 13)

*PDF p.371-372 (printed 13-31 to 13-32)*

> Number: 12 Name: Card Discretionary Block Data
>
> Character Type: AN Maximum Length: 51 bytes
>
> Representation: Variable length of up to 51 alphanumeric characters
>
> Purpose: Identifies the card’s expiration date and/or discretionary data.

*PDF p.372 (printed 13-32):*

> Valid Codes/Values: For a card whose number has been manually entered, the expiration date is in MMYY format, and the other required data depends upon the application.
>
> Note: For all authorizations, merchants must send a value even for expired cards.

<a id="x-el44"></a>

### [EL44] Element 44 Information Byte (Chapter 13)

*PDF p.386 (printed 13-46)*

> Number: 44 Name: Information Byte
>
> Character Type: AN Maximum Length: 1 byte
>
> Representation: Fixed length of one alphanumeric character
>
> Single-message Request signifies one transaction is performed, and then communication is discontinued.
>
> Valid Codes/Values: Character Description<br>? Download Request<br>0 Single-message transmission<br>1 Multimessage transmission

<a id="x-el55"></a>

### [EL55] Element 55 Message Format Version Identifier (Chapter 13)

*PDF p.391-392 (printed 13-51 to 13-52)*

> Number: 55 Name: Message Format Version Identifier
>
> Character Type: AN Maximum Length: 6 bytes
>
> Representation: Fixed length of six alphanumeric characters
>
> Purpose: Identifies the type and release version of message format.
>
> For Financial Transaction Requests, the following data element and data segment always follow this data element:<br>• Element No. 63, Number of Segments<br>• Data Segment No. 100, Standard Message Data Segment

*PDF p.392 (printed 13-52):*

> Valid Codes/Values: Value Description<br>ATL105 Device/Controller (default)

<a id="x-el58"></a>

### [EL58] Element 58 Nonfuel Amount (Chapter 13)

*PDF p.393 (printed 13-53)*

> Number: 58 Name: Nonfuel Amount
>
> Character Type: N Maximum Length: 8 bytes
>
> Representation: Variable length of up to eight digits with two assumed decimal places
>
> Note: A maximum length of 8 bytes is allowed for American Express cards only. A maximum length of 7 bytes is allowed for all other card types.
>
> Purpose: Identifies the transaction’s dollar amount that is not a fuel, tax, or cash amount.
>
> Valid Codes/Values: 1–99999999

<a id="x-el63"></a>

### [EL63] Element 63 Number of Segments (Chapter 13)

*PDF p.395 (printed 13-55)*

> Number: 63 Name: Number of Segments
>
> Character Type: N Maximum Length: 2 bytes
>
> Representation: Variable length of up to two digits
>
> Financial Transaction Requests: This data element is always followed by Data Section No. 2 which contains Data Segment No. 100, Standard Message Data Segment, plus Data Section No. 3 which contains none, one, or more of the of the input data segments listed in Chapter 12.
>
> Valid Codes/Values: The value of this field, call it N, indicates that the transaction will have the 100 segment + N-1 of the input segments listed in Chapter 12.

<a id="x-el78"></a>

### [EL78] Element 78 Prompt Code (Chapter 13)

*PDF p.400-401 (printed 13-60 to 13-61)*

> Number: 78 Name: Prompt Code
>
> Character Type: AN Maximum Length: 4 bytes
>
> Representation: Variable length of three or four alphanumeric characters
>
> Purpose: In the case of a financial transaction, this is a 4-character Prompt Code that identifies the transaction’s Transaction Type (one character) and Card Type (three characters).

*PDF p.401 (printed 13-61):*

> Processing Rules: Must be a valid Transaction Type code and/or Card Type code.
>
> Valid Codes/Values: In the case of a financial transaction, position no. 1 is the Transaction Type (For a list of valid entries, please see Appendix G. Valid Transaction Type Codes.); and position nos. 2–4 are the Card Type (For a list of valid entries, please see Appendix E. Valid Card Type Codes.).

<a id="x-el83x"></a>

### [EL83X] Element 83 Response Code (Chapter 13)

*PDF p.403-404 (printed 13-63 to 13-64)*

> Number: 83 Name: Response Code
>
> Purpose: For financial transactions, it identifies an approval with purchase/capture, an approval without purchase/capture, or a decline.

*PDF p.404 (printed 13-64):*

> 0 Approved—Purchase/Capture
>
> 1 Approved—Communications Test Declined—All other transactions
>
> 2 Approved—Authorization only

<a id="x-el84"></a>

### [EL84] Element 84 Segment Length (Chapter 13)

*PDF p.406-407 (printed 13-66 to 13-67)*

> Number: 84 Name: Segment Length
>
> Character Type: N Maximum Length: 4 bytes
>
> Representation: Variable length of three or four digits
>
> Purpose: Identifies the length of the segment in which it appears.
>
> Processing Rules: This figure is calculated using the lengths of all data elements in the segment plus all Field Separators/Product Data Field Delimiters related to those elements.
>
> Note: Segment Length can only have a length of 4 digits when transmitting the following Data Segments. It cannot have a length of 4 digits when sending any other segment.

*PDF p.407 (printed 13-67):*

> 001–218 Standard Message Data Segment (No. 100)
>
> 001–999 Variable Information Data Segment (No. 111)

<a id="x-el85"></a>

### [EL85] Element 85 Segment Type (Chapter 13)

*PDF p.408 (printed 13-68)*

> Number: 85 Name: Segment Type
>
> Character Type: N Maximum Length: 3 bytes
>
> Representation: Fixed length of three digits
>
> 100 Data Segment No. 100, Standard Message Data Segment
>
> 111 Data Segment No. 111, Variable Information Data Segment

<a id="x-el86"></a>

### [EL86] Element 86 Sequence Number (Chapter 13)

*PDF p.409 (printed 13-69)*

> Number: 86 Name: Sequence Number
>
> Character Type: N Maximum Length: 6 bytes
>
> Representation: Fixed length of six digits
>
> Purpose: Note: Identifies a transaction for the life of the transaction. Sequence Number must persist in all the subsequent transactions that are associated with the initial authorization request.
>
> Processing Rules: Each transaction has a unique Sequence Number. It is included on all transaction types, and originates at the device.
>
> In the case of a purchase reversal/void or time-out reversal transaction, the Sequence Number must be the same as in the original transaction request.
>
> Valid Codes/Values: 000001–999999

<a id="x-el102"></a>

### [EL102] Element 102 Terminal Identifier (Chapter 13)

*PDF p.417-418 (printed 13-77 to 13-78)*

> Number: 102 Name: Terminal Identifier
>
> Character Type: AN Maximum Length: 22 bytes
>
> Representation: Variable length up to 22 alphanumeric characters
>
> Purpose: Identifies the transaction device by Device Type, State Code (ANSI® Code), BUYPASS Merchant Number, and Device Number.
>
> Processing Rules: Required for all transactions and messages.
>
> The Terminal Identifier must be assigned by and set up at BUYPASS.
>
> Valid Codes/Values: Device Type (Pos. Nos. 1–2) Any valid 2-character Device Type assigned by BUYPASS personnel.
>
> State Code (Pos. Nos. 3–4) Any valid 2-character State Code (ANSI® Code). Please see Appendix D. Valid State Codes, for a list of valid ANSI® Code entries.
>
> BUYPASS Merchant Number (Starts immediately in Pos. No. 5.) Any valid 6- to 15-character BUYPASS Merchant Number assigned by BUYPASS personnel. The Device Number immediately follows the BUYPASS Merchant Number.
>
> Device Number (Starts immediately after the BUYPASS Merchant Number.)

*PDF p.418 (printed 13-78):*

> Any valid 3-character Device Number assigned by BUYPASS personnel.

<a id="x-el111"></a>

### [EL111] Element 111 Variable Information Indicator (Chapter 13)

*PDF p.422 (printed 13-82)*

> Number: 111 Name: Variable Information Indicator
>
> Character Type: AN Maximum Length: 3 bytes
>
> Representation: Fixed length of 3 alphanumeric characters
>
> Purpose: Identifies the type of variable information in a Variable Information Data Segment.

<a id="x-el121"></a>

### [EL121] Element 121 Partial Approval Indicator (Chapter 13)

*PDF p.440 (printed 13-100)*

> Number: 121 Name: Partial Approval Indicator
>
> Character Type: N Maximum Length: 1 byte
>
> Representation: Fixed length of 1 digit
>
> Processing Rules: Required on all transactions.
>
> 0 Not specified (default)/Not supported
>
> 1 Supported This value indicates that the Merchant supports credit/debit/fleet Partial Approval transactions.
>
> If the Merchant transmits this value with a transaction—and the corresponding network supports credit/debit/fleet Partial Approval transactions—the network can approve an amount that is less than the amount in the Authorization request; and BUYPASS will send a Partial Approval response.
>
> 5 This value indicates that the Merchant only supports the receipt of the card balance, not Partial Approval transaction processing.
>
> Note: This value is only supported for American Express prepaid cards.

<a id="x-app-d"></a>

### [APP-D] Appendix D. Valid State Codes

*PDF p.514-515 (printed Appendix D-1 to Appendix D-2)*

> The ANSI® State Codes are used in the following data element:<br>• Terminal Identifier (No. 102)
>
> The following table contains a list of valid State Codes for the states of the United States of America:

| State | Alphabetical Code | ANSI® Code | PDF p. |
|---|---|---|---|
| Oregon | OR | 41 | 515 |

<a id="x-app-e"></a>

### [APP-E] Appendix E. Valid Card Type Codes

*PDF p.521 (printed Appendix E-4)*

> The following table contains Card Type codes sent by the device to the host as part of the 4-character Prompt Code used in financial transaction processing:
>
> Note: These codes are preceded by a valid Transaction Type to create a valid Prompt Code. (See Appendix G. Valid Transaction Type Codes.)

| Code | Card Type | Card Type Description | PDF p. |
|---|---|---|---|
| 020 | Credit | Credit | 521 |

<a id="x-app-g"></a>

### [APP-G] Appendix G. Valid Transaction Type Codes

*PDF p.545-546 (printed Appendix G-1 to Appendix G-2)*

> Prompt Codes are transmitted by a device at the time a transaction is initiated. A valid Prompt Code (Element No. 78) is composed of a Transaction Type code and a Card Type code.

| Code | Transaction Type | Transaction Description | PDF p. |
|---|---|---|---|
| 0 | POS Purchase/Capture | Point-of-sale purchase/preauthorized completion | 545 |
| 3 | POS Authorization Only | Point-of-sale authorization only (no draft capture) | 545 |
| 5 | Customer-activated Authorization Only | Customer-activated authorization only (no draft capture) | 545 |
| 8 | Purchase reversal | Purchase reversal/void | 546 |
| S | Cancellation | Cancels a stored value card, credit Authorization Only transaction, and debit Authorization Only transaction. | 546 |
| Z | Time-out Reversal | Time-out reversal | 546 |

<a id="x-app-j"></a>

### [APP-J] Appendix J. Valid Point-of-Service Entry Mode Codes

*PDF p.638-639 (printed Appendix J-1 to Appendix J-2)*

> This appendix lists valid entries for Variable Information (Element No. 113).
>
> A valid 3-digit Point-of-Service Entry Mode code has the following components:<br>• 2-digit PAN Entry Mode code in position nos. 1–2<br>• 1-digit Terminal Capability Mode code in position no. 3
>
> Note: The POS Entry Mode values listed below must persist throughout the lifecycle of the transactions, except as noted below the Valid PAN Entry Mode Codes table.

| Pos. Nos. 1–2 | Description | PDF p. |
|---|---|---|
| 01 | Manual/keyed | 638 |

> Due to credit authorizer (American Express, Diners Club®, Discover® Network, JCB®, MasterCard®, MasterCard® Fleet, Visa®, and Visa® Fleet) and debit authorizer regulatory requirements regarding storage of full track data, previously authorized credit and debit transactions (Voids and Completions) can only pass the account number and expiration date to BUYPASS. These transactions will use the same PAN Entry Mode code as their corresponding original Purchase or Authorization transaction, with one exception: They will use a PAN Entry Mode code 02 when referencing an original Purchase or Authorization transaction in which a PAN Entry Mode code 90 was used.

| Position 3 | Description | PDF p. |
|---|---|---|
| 0 | Unspecified | 639 |
| 1 | PIN entry capability (including both EMV Contact and Contactless) | 639 |
| 2 | No PIN entry capability (including both EMV Contact and Contactless) | 639 |
| 8 | Contactless Magnetic Stripe Read Capability | 639 |

> If more than one valid Terminal Capability Mode code exists for a POS device, the following hierarchy logic should be followed:<br>If a Contactless MSR is attached to the POS device and it has no chip capability, then all transactions will use Terminal PIN Entry Capability Mode code 8; but<br>For EMV Contact and Contactless the valid PIN Entry Capability Mode code is 1 and not 8. The PIN Entry Capability Mode code 8 is reserved only for Contactless MSR; or<br>If no Contactless MSR is attached, and the POS device has the PIN debit feature enabled, then all transactions will use Terminal PIN Entry Capability Mode code 1; or<br>If no Contactless MSR is attached, and the POS device has the PIN debit feature disabled, then all transactions will use Terminal PIN Entry Capability Mode code 2.

<a id="s12"></a>

## 12. Sign-off

| Area | AI result | Your result | Comment |
|---|---|---|---|
| Field checks (section 4) |  | ☐ Agree ☐ Disagree | |
| Links (section 6) | n/a | ☐ Agree ☐ Disagree | |
| Responses (section 7) | 1 PASS, 1 REVIEW | ☐ Agree ☐ Disagree | |
| Citations (section 8) | 3 PASS | ☐ Agree ☐ Disagree | |
| Findings (section 9) | 4 Test data defect, 1 Test case issue to correct, 8 Awaiting client input / run-time value, 2 To confirm with BUYPASS / SME, 1 Test case defect | ☐ Agree ☐ Disagree | |
| **Overall** | **FAIL** - No - fix the defects first | ☐ Agree ☐ Disagree | |

Reviewed by: ____________________    Date: ____________

