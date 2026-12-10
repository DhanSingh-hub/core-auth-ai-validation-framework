# Mastercard Credit 20-11: Scope-Corrected Defect Report

**Audience:** Development, QA, Business Analysis, BUYPASS/SME  
**Source run:** `Dhan_Singh_run_set_20-11`, Mastercard Credit build generated 19 November 2026  
**Baseline in source review:** BUYPASS ATL105 2026-4  
**Source evidence:** [MasterCard Credit defect demo sheet](../../../Downloads/MasterCard_Credit_Defect_Demo_Sheet%202.md)

## 1. Scope correction

This report applies the clarified ownership boundary:

> The generator is responsible for producing a structurally correct test case and test-data template with the required fields, tables, relationships, and valid possible values. Client configuration and execution supply or replace merchant-specific values such as terminal identifiers, card data, device versions, AVS details, and real EMV/token data.

Therefore, a value is **not a generator defect merely because it is mock, synthetic, or awaiting client configuration**. The report does not ask Development to invent real client data or certify that mock cryptograms/cards will work at a host.

The generator is still responsible for:

- Including the field/table/segment that the case says it is testing.
- Using a valid value shape and an allowed value domain for the scenario.
- Keeping request fields, transaction type, card-entry mode, channel, and test objective consistent.
- Keeping related steps linked (for example, a reversal refers to its original) through a documented runtime binding.
- Making lengths and totals internally consistent with the final values after configuration/runtime substitution.
- Stating a justified expected outcome and citing the applicable rule.

The source sheet’s 34 finding types are consequently separated into:

| Classification | Finding types | Treatment here |
|---|---:|---|
| In-scope generator/test-case structure or behavior | #1, #2, #3, #6, #7, #9, #12, #13 (Information Byte only), #18, #25, #32, #34 | Explained below as actionable findings |
| Needs BA/SME/BUYPASS decision | #11, #14, #17, #19, #23, #24, #28, #30, #31, #33 | Listed separately; do not guess a correction |
| Client configuration/runtime values | #4, #5, #8, #10, #13 (PIN-block length input), #15, #16, #20, #21, #22, #26, #27, #29 | Not reported as defects merely because mock/configurable values are present |

Some source findings contain both a structural issue and a client-value issue; those are split above. The identifiers and case counts come from the source sheet, not a new validation run. A test case can occur under more than one finding. The source sheet contains the complete impacted-case lists and original data paths. No new host execution or independent re-run of the validator was performed for this scope correction.

## 2. In-scope findings to fix or revalidate

### Finding 1 — The test claims GST, but the request has no tax/product segments

**Source finding:** #1 / C-10 · 8 cases.  
**Examples:** TC-075654 — `TD-TC-075654.json`; TC-075755 — `TD-TC-075755.json`.  
**Evidence:** [Source detail](../../../Downloads/MasterCard_Credit_Defect_Demo_Sheet%202.md#d1).

- **Generated structure:** The objective says “Tax Type 1 = GST”; the request contains Segments 100, 111, and 130, but not Product Code Segment 102 or Tax by Product Segment 143.
- **Should be generated:** If this test is in scope and Segment 143 is approved for the merchant, include the required product/tax segment structure with valid *example* values. The exact product and tax amounts may be supplied or overridden through configuration. Recalculate segment count and lengths after configuration.
- **Why it is a defect:** Without those segments, the generated request does not exercise the GST condition in its own objective.
- **Plain explanation:** “The test says GST is being tested, but the GST-related fields are not in the request.”
- **BA decision:** Confirm GST is applicable to the merchant/profile. If not, re-scope or remove the test rather than generating an unsupported combination.

### Finding 2 — The test claims Table 001, but the table is absent

**Source finding:** #2 / C-10 · 8 cases.  
**Examples:** TC-075656 — `TD-TC-075656.json`; TC-075757 — `TD-TC-075757.json`.  
**Evidence:** [Source detail](../../../Downloads/MasterCard_Credit_Defect_Demo_Sheet%202.md#d2).

- **Generated structure:** The request has Segment 111, but no Variable Information Indicator `001`.
- **Should be generated:** Include the Table 001 entry with a correctly shaped example/configurable value. Calculate its table length and Segment 111 length after the configured value is inserted.
- **Why it is a defect:** A table that is named in the objective but absent from the message cannot be tested.
- **Plain explanation:** “The test claims to send Table 001, but the generated request does not contain Table 001.”

### Finding 3 — Follow-on expiry uses the wrong format for the transaction role

**Source finding:** #3 / D-16 · 122 cases.  
**Examples:** TC-076166 — `TD-TC-076166.step2.reversal.json`; TC-076167 — `TD-TC-076167.step2.reversal.json`; TC-076168 — `TD-TC-076168.step2.timeout-reversal.json`.  
**Evidence:** [Source detail](../../../Downloads/MasterCard_Credit_Defect_Demo_Sheet%202.md#d3).

- **Generated structure/example:** The original keyed expiry `0928` (MMYY) is copied unchanged to the follow-on.
- **Should be generated:** Render the same example date in the follow-on’s required YYMM format: `0928` → `2809`. This illustrates a format conversion; it is not a request to hard-code this date. Client/config values may replace the example date, but the role-specific formatting must still be applied.
- **Why it is a defect:** The follow-on interprets the same four characters in a different order. Copying them unchanged can create an invalid month and make the reversal fail for the wrong reason.
- **Plain explanation:** “Use the configured card date, but format it for the follow-on message instead of copying the original text.”

### Finding 6 — Negative tests contain extra structural or scenario faults

**Source finding:** #6 / D-09 · 8 cases.  
**Examples:** TC-077181 — `TD-TC-077181.json`; TC-077186 — `TD-TC-077186.json`; TC-077193 — `TD-TC-077193.json`; TC-077219 — `TD-TC-077219.json`.  
**Evidence:** [Source detail](../../../Downloads/MasterCard_Credit_Defect_Demo_Sheet%202.md#d6).

- **Generated structure/examples:**
  - TC-077181 is a stored-credential scenario but omits required COF context tables, in addition to the stated negative mutation.
  - TC-077186 targets EMV Chip Data Length but the enclosing S130 length is reported as `0054`; the source calculation says `0201`.
  - TC-077193 uses entry mode `02` in a magnetic-stripe scenario for which the source expects entry mode `90`.
  - TC-077219 targets a too-long table value but declares an empty table length.
- **Should be generated:** Make the request valid for its scenario in every non-target field; include required context tables; use the matching entry-mode code; and compute all enclosing lengths from the final data. Keep only the declared negative condition invalid.
- **Why it is a defect:** If a negative request has multiple faults, a decline cannot be attributed to the condition the case claims to test.
- **Plain explanation:** “A negative test should break one rule, not several unrelated rules at once.”
- **Mock-value boundary:** Example contents can be mock/configurable. Correct field presence, field shape, and lengths are still required.

### Finding 7 — Read-card entry mode is paired with keyed-expiry-only data

**Source finding:** #7 / D-13 · 39 cases.  
**Examples:** TC-077186 — `TD-TC-077186.json`; TC-077193 — `TD-TC-077193.json`; TC-077219 — `TD-TC-077219.json`.  
**Evidence:** [Source detail](../../../Downloads/MasterCard_Credit_Defect_Demo_Sheet%202.md#d7).

- **Generated structure/example:** A chip/stripe-read profile contains only a four-character expiry value in Card Discretionary Block Data (for example, `0427`).
- **Should be generated:** For a read-card scenario, use a correctly shaped Track 2 example/template after the `=` (expiry YYMM, service code, and discretionary data), with client values configurable. If the intended test is keyed entry, use the keyed-entry mode instead.
- **Why it is a defect:** The request says the card was read, but its credential field has the shape of an expiry-only keyed transaction.
- **Plain explanation:** “The entry-mode field and the card-data field describe two different ways the card was entered.”

### Finding 9 — A negative-test premise is not supported by the cited ATL105 rule

**Source finding:** #9 / C-02 · 21 cases.  
**Examples:** TC-075650 — `TD-TC-075650.json`; TC-075751 — `TD-TC-075751.json`.  
**Evidence:** [Source detail](../../../Downloads/MasterCard_Credit_Defect_Demo_Sheet%202.md#d9).

- **Generated test case:** The objective says Payment Tender Type is sent where ATL105 forbids it and expects a decline.
- **Should be generated:** Base the negative on a rule ATL105 actually states for that scenario, and cite that rule accurately. The source review says Payment Tender Type is required when Segment 108 is sent; it does not support this blanket “field forbidden” premise.
- **Why it is a defect:** An unsupported premise can produce an incorrect expected decline even when the request is valid.
- **Plain explanation:** “The test cannot claim a field is forbidden unless the specification says it is forbidden.”
- **Test-data impact:** The request file may not need a value change; the test objective/oracle may need correction or the case may need removal.

### Finding 12 — Required COF context or entry mode does not match the scenario

**Source finding:** #12 / D-11 · 3 cases.  
**Examples:** TC-076423 — `TD-TC-076423.json`; TC-077185 — `TD-TC-077185.json`.  
**Evidence:** [Source detail](../../../Downloads/MasterCard_Credit_Defect_Demo_Sheet%202.md#d12).

- **Generated structure/examples:** TC-076423 is a stored-credential request whose table list lacks the required transaction-initiation context. TC-077185 is titled as a magnetic-stripe scenario but its Table 005 entry mode is `02`.
- **Should be generated:** Include the required COF table/subtable with an allowed example value (`C` or `M` as applicable and approved); choose an entry-mode value compatible with the scenario and terminal profile.
- **Why it is a defect:** The generated message either omits required transaction context or describes a different card-entry method than the test case.
- **Plain explanation:** “The scenario and the fields sent need to tell the same story.”
- **Mock-value boundary:** The particular COF code may be configurable. The required table and valid code domain must be represented.

### Finding 13 — Boundary tests need a valid value of the stated size/domain

**Source finding:** #13 / D-15 · one in-scope value-domain issue; the PIN-block boundary input is handled in Section 4.  
**Examples:** TC-077206 — `TD-TC-077206.json`; TC-077218 — `TD-TC-077218.json`.  
**Evidence:** [Source detail](../../../Downloads/MasterCard_Credit_Defect_Demo_Sheet%202.md#d13).

- **Generated example:** TC-077218 uses Information Byte `A`, which the source review says is not an allowed code.
- **Should be generated:** Use an allowed Information Byte (`?`, `0`, or `1`) for a positive boundary test; use `A` only for an invalid-code negative.
- **Why it is a defect:** A positive test using an invalid code can fail for the wrong reason.
- **Plain explanation:** “Use a valid example at the edge of the limit; don’t confuse an invalid value with a length test.”
- **Mock-value boundary:** TC-077206’s exact PIN block is client/runtime data. Its 36-character requirement is a configuration-time constraint, not a defect solely because the current mock placeholder is shorter.

### Finding 18 — Test objective describes a different transaction than the case

**Source finding:** #18 / C-05 · 2 cases.  
**Example:** TC-076723 — `TD-TC-076723.json`.  
**Evidence:** [Source detail](../../../Downloads/MasterCard_Credit_Defect_Demo_Sheet%202.md#d18).

- **Generated:** The test name/request describe Mail/Phone Authorization Only, while the objective says generic Authorization Only.
- **Should be generated:** Align the objective with the actual transaction (or change the scenario/request if the generic authorization was intended).
- **Why it is a defect:** Coverage reports and reviewers may classify the case under the wrong business flow.
- **Plain explanation:** “The request does one thing, but the test objective labels it as another.”

### Finding 25 — Expected response is missing or too broad

**Source finding:** #25 / C-04 · 256 cases.  
**Examples:** TC-076596 has a null expected response for a step; TC-075667 accepts `0` or `2`.  
**Evidence:** [Source detail](../../../Downloads/MasterCard_Credit_Defect_Demo_Sheet%202.md#d25).

- **Generated test case:** Some steps have no expected response code; others accept multiple codes without a stated condition.
- **Should be generated:** State the expected response for each step based on the approved transaction/profile. If more than one is genuinely valid, document the condition for each branch and assert the matching branch explicitly.
- **Why it is a defect:** A blank or overly broad oracle can let an unexpected result pass.
- **Plain explanation:** “The test needs a clear answer key.”

### Finding 32 — A host test case has no generated test-data file

**Source finding:** #32 / I-08 · 2 cases.  
**Example:** TC-077179 has `test_data_file = null`; it is marked `blocked_no_test_data`.  
**Evidence:** [Source detail](../../../Downloads/MasterCard_Credit_Defect_Demo_Sheet%202.md#d32).

- **Generated:** The test case describes an EMV Financial Transaction Request with Segment 100 omitted, but no request-data file exists.
- **Should be generated:** Create a fixture that omits only Segment 100 while keeping the other scenario details valid. Keep it excluded from execution until required config values are supplied.
- **Why it is a defect:** There is no request file to execute or inspect.
- **Plain explanation:** “The case describes a request, but the generator did not create the request data.”

### Finding 34 — ATL105 references are inaccurate or not verifiable

**Source finding:** #34 / Q-01–Q-04 · 831 citation findings.  
**Examples:** TC-076166 and TC-076167; citations are in the test-case definitions.  
**Evidence:** [Source detail](../../../Downloads/MasterCard_Credit_Defect_Demo_Sheet%202.md#d34).

- **Generated test case:** Some citations use the wrong page, quote non-ATL105 planning text as if it were the specification, are not word-for-word, or refer to a different context.
- **Should be generated:** Cite the correct ATL105 2026-4 section/page and use accurate quotation/context. Label internal generator notes as notes, not specification quotations.
- **Why it is a defect:** A reviewer cannot confirm the test premise if the supporting rule cannot be found.
- **Plain explanation:** “The test’s reference is its evidence; the team needs a correct page and rule to validate it.”
- **Test-data impact:** No request-data value needs changing unless correcting the citation also changes the approved test premise.

## 3. Items requiring BA/SME/BUYPASS decision—not confirmed defects

Do not silently edit these values or declare them wrong until the rule owner confirms the expected behavior.

| Source finding | Example(s) | Decision required |
|---|---|---|
| #11 Time-out Reversal flow | TC-076168, TC-075667 | Confirm timeout trigger, no-response harness behavior, and when the reversal is sent. |
| #14 Table 048 on POS | TC-075618 | Confirm whether Table 048 is permitted/meaningful for this POS profile. |
| #17 Mail/Phone Authorization Only completion code | TC-076725 | Confirm whether the completion uses transaction type `6` or `0`. |
| #19 Segment 153 network-token layout | TC-076658 | Confirm indicator semantics, field placement, separator/length rules, and profile applicability. Mock token contents are not a defect by themselves. |
| #23 Expiry format for stored credentials | TC-077181, TC-076423 | Confirm the entry-mode-10 expiry format; do not apply the manual/keyed conversion without a rule. |
| #24 Segment 123 / EMV data applicability | TC-077181, TC-076597 | Confirm whether tokenization data is required for the stated non-token request and whether completion needs EMV data. |
| #28 Duplicate requests | TC-075810 vs TC-075801 | Confirm whether the device/response-side distinction is intentional; if not, consolidate or make the objective distinct. |
| #30 AO bucket after completion | TC-076597 | Confirm how the AO bucket should appear after authorization completion. |
| #31 Totals after return | TC-076780 | Confirm BUYPASS’s sign/net representation for return totals; ATL105 text cited by the source does not settle it. |
| #33 Fleet Segment 101 in Mastercard Credit | TC-077203 | Confirm whether this Mastercard Credit/Petroleum profile is allowed to carry Fleet Data Segment 101. |

For these cases, the request may use mock values. The open question is which field/table/behavior is appropriate for the approved profile.

## 4. Removed from the defect list: client configuration or runtime values

These items from the source demo are not defects in generated test data merely because the files contain placeholders, sample values, or values that the client must supply. They remain execution prerequisites. The generator must still provide the correct field locations, formats, and runtime bindings.

| Source finding | Example(s) | Correct treatment |
|---|---|---|
| #4 Follow-on issuer-decline account | TC-075685 | Do not flag the account number as wrong because it is awaiting/configured. Preserve a binding to the original transaction’s account and use an approved issuer/simulator decline setup. |
| #5 “No original” terminal | TC-075670 | Do not flag a placeholder terminal as a generator defect if configuration replaces it. Ensure the fixture has the terminal field and that execution uses a registered terminal. |
| #8 Totals amount/count values | TC-076596, TC-076597 | Do not flag sample totals as wrong solely because their mock numbers differ from final client values. The configured runner should derive totals from the configured transaction sequence; only a reproducible calculation/layout failure after substitution is a defect. |
| #10 Placeholder terminal identifiers | TC-076120 and many others | Do not treat the mock terminal value itself as a defect. Client configuration supplies the real value; execution must recalculate dependent lengths if its size changes. Do not claim host execution with an unconfigured placeholder. |
| #13 PIN-block boundary input | TC-077206 | The PIN block is client/runtime data. The fixture should carry a 36-character boundary constraint or binding; the placeholder’s current character count is not by itself a generator defect. |
| #15 AVS table values | TC-075699, TC-075657 | Table 003 is present and awaits client data. Fill it from config and recalculate table/Segment 111 lengths before sending. |
| #16 Second terminal for “different terminal” cases | TC-076167, TC-076168 | Second-terminal identity is client/BUYPASS setup. Use a configured terminal or keep the test blocked. |
| #20 Follow-on values from earlier responses | TC-076166, TC-076167 | Placeholder text is acceptable only if the harness has an explicit runtime binding that substitutes the earlier response value and recalculates lengths; otherwise it is an execution/template defect, not a request to hard-code the value. |
| #21 EMV sample data | TC-075618 | Synthetic EMV data is acceptable for generated mock fixtures. Do not claim a real-card/cryptographic host test unless client/simulator/HSM data is supplied and validated. |
| #22 Awaited Segment 100 values | TC-075685, TC-077193 | Client values may replace placeholders. Keep dependent tests blocked until configured; maintain the correct field shape and cross-step binding. |
| #26 Totals device versions | TC-076596 | Device versions come from client/device configuration. Do not classify a mock value as a defect if it is replaced before execution. |
| #27 Awaited Segment 111 values | TC-075601 | Client table content may be configured at execution. The harness must recalculate table and enclosing segment lengths after substitution. |
| #29 Issuer decline trigger | TC-075855 vs TC-075853 | Issuer/decline profile is client or simulator configuration. Do not call the mock PAN/value a defect; ensure the case has a configured trigger before claiming decline coverage. |

## 5. Revalidation rules for the next generation

1. **Validate the template, not the client’s exact data:** verify required fields, tables, and segments are present with valid possible formats and allowed values.
2. **Preserve runtime configurability:** use configuration parameters or explicit runtime bindings for client-specific values. Never mistake a mock value for the final host value.
3. **Recalculate after substitution:** update field/table/segment lengths whenever configured or response-derived values change.
4. **Validate related legs together:** an original and its reversal/completion must share the correct runtime-linked account/reference/amount/terminal context; values can be supplied dynamically.
5. **Keep negatives single-fault:** the named violation is intentional; every unrelated field, scenario property, and length remains valid.
6. **Keep test objectives and payloads aligned:** a named feature/table/transaction must be represented in the generated request structure.
7. **Separate generator readiness from execution readiness:** a structurally valid configurable fixture can be generated before client setup, but it must not be reported as host-executed or client-ready until configuration is supplied.
8. **Record unresolved decisions:** for all items in Section 3, capture the BA/SME/BUYPASS decision and then update the rule mapping and regression checks.

### Meeting-ready explanation

> “We are not reporting mock card numbers, terminal IDs, AVS values, EMV examples, device versions, or sample totals as defects just because they are not the client’s final values. Those belong in client configuration. We are reporting cases where the generated template is missing a required field/table, uses a value shape or transaction context that does not match its own scenario, cannot isolate its intended negative condition, or lacks a usable test objective/oracle. Once the client values are substituted, the runner must recalculate lengths and derive totals from the configured flow before execution.”

