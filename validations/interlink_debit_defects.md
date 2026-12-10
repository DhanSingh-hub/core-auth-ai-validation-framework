# ATL105 Interlink Debit – Consolidated Defect Report

| Item | Summary |
|---|---|
| Product / program | BUYPASS ATL105 – Interlink Debit |
| Primary specification | BUYPASS Platform ATL105 Message Format Specifications 2026-4 |
| Primary review scope | Full catalog review across Purchase/Capture, Authorization Only, and Merchandise Return |
| Primary review result | 249 of 278 test cases failed validation; 29 require review. The 2026-4 full-catalog review identified 13 defect classes. |
| Supplemental findings | Two additional findings came from an earlier 2026-3 Purchase/Capture sample review. They are included below for consolidation, but must be confirmed against 2026-4 before closure. |

This report focuses on defect descriptions, why each issue matters, and the required correction. It intentionally omits per-test-case findings, file names, line references, and test-data listings.

## Defect summary

| ID | Defect |
|---|---|
| [D-01](#d-01) | EMV Card Sequence Number has the wrong width |
| [D-02](#d-02) | EMV Additional Information does not contain valid EMV Table Data |
| [D-03](#d-03) | Credential on File indicators are missing |
| [D-04](#d-04) | POS Condition Code Table 030 is missing where required |
| [D-05](#d-05) | Follow-on transaction amount is invalid or inconsistent with the original approval |
| [D-06](#d-06) | Account and card discretionary data are missing pending client input |
| [D-07](#d-07) | Required debit PIN block is missing pending client input |
| [D-08](#d-08) | A manual-entry mode is used for a debit transaction |
| [D-09](#d-09) | EMV cashback data does not represent the cashback amount |
| [D-10](#d-10) | Totals Request Card Label has the wrong width |
| [D-11](#d-11) | Totals Request Segment Length uses the wrong layout |
| [D-12](#d-12) | Totals do not reflect the transactions in the flow |
| [D-13](#d-13) | Contactless Magnetic Stripe capability code may be incorrect (supplemental) |
| [D-14](#d-14) | Expired-card scenario does not assert its expiry objective (supplemental) |
| [D-15](#d-15) | Generated values do not consistently match their source test-case requests |

## Detailed defect explanations

<a id="d-01"></a>

### D-01 – EMV Card Sequence Number has the wrong width

**Affected field:** Element 188, EMV Card Sequence Number.

ATL105 defines this as a fixed-width, three-character value, right-aligned and padded with zeroes. The generated value is derived from EMV Tag 5F34 but is not padded to the required width. This makes the field malformed and also causes the declared Segment 130 length to be short.

**Required correction:** Right-align and zero-pad the card sequence number to three characters (for example, `01` becomes `001`; use the specified space representation when the tag is absent). Recalculate Segment 130 length after correcting the value.

<a id="d-02"></a>

### D-02 – EMV Additional Information does not contain valid EMV Table Data

**Affected fields:** Element 118 and its related indicator and length fields.

When the EMV Additional Information Indicator is `001`, Element 118 represents EMV Table Data. Instead, the generator supplies arbitrary filler text, which is not an allowed representation of that data. The length field can therefore accurately describe the filler while still violating the field's defined content.

**Required correction:** Use the Appendix T values `EMVYES` or `EMVNOT`, as applicable, and set the associated length to match the confirmed format. Recalculate Segment 130 length. The exact framing and length should be confirmed with the specification owner because the cited layout does not fully resolve whether the table identifier and length are included in the field value.

<a id="d-03"></a>

### D-03 – Credential on File indicators are missing

**Affected fields:** Element 113, including Tables 032, 049, and, where applicable, 056.

The Credential on File entry mode identifies transactions that use stored credentials, but the required credential indicators are absent. Without these values, the host cannot distinguish credential establishment from subsequent stored-credential use or identify the transaction initiation category. The requirement applies to applicable COF steps, including follow-on transaction types.

**Required correction:** Include Table 032, Sub-Table 08, with `I` for the credential-storing transaction and `C` for subsequent COF transactions. Include Table 049, Sub-Table 02, with the appropriate transaction initiation indicator (`C` or `M`); include the applicable Table 056 indicator for Mastercard transactions. Apply the rules to every relevant COF request.

<a id="d-04"></a>

### D-04 – POS Condition Code Table 030 is missing where required

**Affected field:** Element 113, Table 030 (POS Condition Code).

Table 030 is required for EMV and Credential on File transactions, as well as other transaction types specified by ATL105. It carries terminal and point-of-service condition information. Omitting it leaves required transaction context unavailable to the host.

**Required correction:** Add the ten-digit Table 030 value for the certified terminal to each applicable request. Derive the value from the approved Appendix Q codes and apply the requirement consistently to EMV and COF transactions.

<a id="d-05"></a>

### D-05 – Follow-on transaction amount is invalid or inconsistent with the original approval

**Affected fields:** Element 58 Nonfuel Amount and Element 84 Segment Length in follow-on messages.

Some follow-on request definitions contain an amount longer than the permitted length for Interlink Debit and/or an amount that cannot be justified by the original transaction. This is especially important after partial approval: a reversal must use the approved amount from the original response, not an unrelated or larger provisional amount. Because the amount affects message width, an invalid amount also makes Segment Length incorrect.

**Required correction:** Resolve follow-on amounts from the original response at runtime. Ensure the value conforms to the applicable maximum length and does not exceed the approved amount. Recalculate Segment 100 length after substituting runtime values.

<a id="d-06"></a>

### D-06 – Account and card discretionary data are missing pending client input

**Affected fields:** Element 2 Account Number and Element 12 Card Discretionary Block Data.

The financial messages require card data, but the card profile is client-supplied and has not been provided. Empty values leave the messages unusable and can obscure whether the test is ready to run. The generator must not invent sensitive card data or silently treat an empty field as valid.

**Required correction:** Obtain the approved Interlink Debit test-card profile and populate the account and card data in the format appropriate to the entry mode and transaction step. Until the input is available, mark the test as blocked and use the project's explicit placeholder convention rather than an empty value.

<a id="d-07"></a>

### D-07 – Required debit PIN block is missing pending client input

**Affected field:** Element 33 Encrypted PIN Block Data.

ATL105 requires a PIN for debit transactions, except for the specified Purchase Reversal and follow-on cases. The required DUKPT-encrypted data cannot be generated without the client's test PIN and DUKPT key. Leaving Element 33 empty makes applicable debit requests incomplete.

**Required correction:** Obtain the approved test PIN and DUKPT key material through the authorized process, then generate the required Key Serial Number and encrypted PIN block for applicable requests. Until provisioned, mark affected tests as blocked and use an explicit placeholder; do not generate or expose real PIN data.

<a id="d-08"></a>

### D-08 – A manual-entry mode is used for a debit transaction

**Affected field:** Element 113, Table 005 (PAN Entry Mode).

The selected chip-fallback mode indicates fallback to manual card-number entry. ATL105 does not allow manual entry for debit. For a debit fallback, the transaction must use an allowed card-read path; otherwise the scenario should end without offering manual entry.

**Required correction:** Use the valid fallback-to-swipe mode when that is the intended scenario, or remove/rework the manual-entry debit scenario. Add a validation rule that rejects manual-entry modes for debit.

<a id="d-09"></a>

### D-09 – EMV cashback data does not represent the cashback amount

**Affected fields:** Element 190 EMV Chip Data, Tags 9F02, 9F03, and 9C.

For cashback purchases, the chip data must reflect the complete amount authorized, the cashback amount, and the transaction type. The current generator logic leaves the cashback out of the EMV values, so the chip data contradicts the request even when the separate message fields contain a cash amount.

**Required correction:** Generate the EMV tags from the full transaction: Tag 9F02 must include the purchase plus cashback total, Tag 9F03 must carry the cashback amount, and Tag 9C must identify the cashback transaction type. Keep the EMV data consistent with the transaction fields.

<a id="d-10"></a>

### D-10 – Totals Request Card Label has the wrong width

**Affected field:** Element 13 Card Label in Segment 105.

The Debit label is emitted as two characters, but ATL105 defines this as a fixed-width, four-character field, left-aligned and space-filled. A short label shifts subsequent values in the serialized segment and invalidates the message layout.

**Required correction:** Emit the Debit label as `DB` followed by two spaces. Recalculate Segment 105 length using the corrected four-character field.

<a id="d-11"></a>

### D-11 – Totals Request Segment Length uses the wrong layout

**Affected field:** Element 84 Segment Length in Segment 105.

The Totals Request length calculation incorrectly applies field separators to the Category Total Data fields. ATL105 separates fields 1–14, including a separator after field 14, but the Category Total Data fields 15–17 are contiguous. The wrong separator model produces an incorrect declared length; the short Card Label also contributes to the mismatch.

**Required correction:** Calculate the segment length as the lengths of fields 1–14, plus their 14 separators, plus the Category Total Data fields without separators. Use the fixed-width Card Label and recalculate after any field correction.

<a id="d-12"></a>

### D-12 – Totals do not reflect the transactions in the flow

**Affected fields:** Elements 16, 15, and 42 (Card Type Total Count, Card Type Total Amount, and Grand Total).

The generated totals do not consistently reflect the approved transactions that precede the Totals Request. Counts and amounts must be accumulated according to transaction outcome and type: approved purchases and completions add to totals, reversals reverse the corresponding approved transaction, and returns increase the count while reducing the amount. Authorization-only transactions are excluded from the grand total. A timed-out, unapproved purchase must not be counted merely because a reversal follows it.

**Required correction:** Derive totals from the complete preceding flow and response outcomes. Omit a category whose net totals do not qualify to be sent, and ensure the grand total follows the ATL105 rules.

<a id="d-13"></a>

### D-13 – Contactless Magnetic Stripe capability code may be incorrect (supplemental)

**Affected field:** Element 113, Table 005, Terminal PIN Entry Capability Mode.

An earlier sampled review reported that Contactless Magnetic Stripe transactions using entry mode `911` carry capability code `1`, although code `8` is reserved for Contactless Magnetic Stripe capability. Because this finding came from the 2026-3 review, it is not included in the 2026-4 full-catalog result and must be revalidated against the current specification and transaction data.

**Required correction:** Confirm the applicable Appendix J rule in ATL105 2026-4. If unchanged, use capability code `8` for Contactless Magnetic Stripe and validate the generator rule across the current population.

<a id="d-14"></a>

### D-14 – Expired-card scenario does not assert its expiry objective (supplemental)

**Affected area:** Expired-debit scenario definition and its validation rules.

An earlier sampled review found that the expired-card scenario does not assert evidence that distinguishes an expired card from a valid one, nor does it assert an agreed expiry-dependent outcome. For EMV, the reviewed sample also lacked the expiry-date tag. Without such assertions, supplying a non-expired card may not cause the test to fail. The card profile is client-supplied; its absence is not itself the design defect.

**Required correction:** Agree on the expiry evidence and expected behavior with the test owner and issuer, then add a rule that proves the stated objective. Do not assume a decline is required if the scenario intentionally leaves the decision to the issuer.

<a id="d-15"></a>

### D-15 – Generated values do not consistently match their source test-case requests

**Affected area:** Generated message fields and Totals Request values.

Some generated values differ from the request values defined by their source test cases. This breaks traceability between the test objective and the message that is actually executed; even a syntactically valid generated message may then test a different amount, identifier, or behavior than intended.

**Required correction:** Preserve source request values during generation, explicitly resolve only fields designed to be runtime-derived, and add a generation-fidelity check that compares each generated field with its source request before release.

## Supplemental finding status

D-13 and D-14 originate from the earlier 2026-3 sampled review. They are included to preserve the consolidated defect inventory, but should be treated as provisional until confirmed against ATL105 2026-4 and the current full population.
