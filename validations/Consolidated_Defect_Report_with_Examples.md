# ATL105 Interlink Debit – Consolidated Defect Report with Examples

| Item | Summary |
|---|---|
| Product / program | BUYPASS ATL105 – Interlink Debit |
| Primary specification | BUYPASS Platform ATL105 Message Format Specifications 2026-4 |
| Primary review scope | Full catalog review across Purchase/Capture, Authorization Only, and Merchandise Return |
| Primary review result | 249 of 278 test cases failed validation; 29 require review. The 2026-4 full-catalog review identified 13 defect classes. |
| Supplemental findings | Two additional findings came from an earlier 2026-3 Purchase/Capture sample review. They are included below, but must be confirmed against 2026-4 before closure. |

Each defect below includes a representative observed value and the expected value or behavior. Examples are concise field-level excerpts rather than full test-data records. Any placeholder shown for PAN, PIN, or terminal configuration is intentionally not a real value. D-13 and D-14 are supplemental findings and should be treated as provisional pending confirmation against the current specification and data.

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

## Detailed defects

<a id="d-01"></a>

### D-01 – EMV Card Sequence Number has the wrong width

**Affected field:** Element 188, EMV Card Sequence Number.

ATL105 defines this as a fixed-width, three-character value, right-aligned and padded with zeroes. The generated value is derived from EMV Tag 5F34 but is not padded to the required width. This makes the field malformed and also causes the declared Segment 130 length to be short.

**Observed test-data example**

```json
{
  "EMVCardSequenceNumber": "01",
  "SegmentLength": "1181"
}
```

**Expected example**

```json
{
  "EMVCardSequenceNumber": "001",
  "SegmentLength": "1182"
}
```

The length shown is illustrative of the one-character increase when only this width correction is applied. Recalculate the segment length after all Segment 130 corrections.

**Required correction:** Right-align and zero-pad the card sequence number to three characters. Use the specified space representation when Tag 5F34 is absent.

<a id="d-02"></a>

### D-02 – EMV Additional Information does not contain valid EMV Table Data

**Affected fields:** Element 118 and its related indicator and length fields.

When the EMV Additional Information Indicator is `001`, Element 118 represents EMV Table Data. Instead, the generator supplies arbitrary filler text, which is not an allowed representation of that data. The length field can therefore accurately describe the filler while still violating the field's defined content.

**Observed test-data example**

```json
{
  "EMVAdditionalInformationIndicator": "001",
  "EMVAdditionalInformationLength": "984",
  "EMVAdditionalInformation": "XTV641IPVR6UAAXEE82D...AYJLZN1D"
}
```

The example omits the middle of the generated filler; the reported field length is 984 characters.

**Expected example**

```json
{
  "EMVAdditionalInformationIndicator": "001",
  "EMVAdditionalInformationLength": "006",
  "EMVAdditionalInformation": "EMVYES"
}
```

`EMVNOT` is also allowed when it accurately describes the device. Confirm whether the Table ID and Table Length framing are included in the field value before finalizing the encoded length.

**Required correction:** Use the Appendix T values `EMVYES` or `EMVNOT`, set the associated length to match the confirmed format, and recalculate Segment 130 length.

<a id="d-03"></a>

### D-03 – Credential on File indicators are missing

**Affected fields:** Element 113, including Tables 032, 049, and, where applicable, 056.

The Credential on File entry mode identifies transactions that use stored credentials, but the required credential indicators are absent. Without these values, the host cannot distinguish credential establishment from subsequent stored-credential use or identify the transaction initiation category.

**Observed test-data example**

```text
Element 113 tables present: 005, 031
Table 032 / Sub-Table 08: absent
Table 049 / Sub-Table 02: absent
```

**Expected example — subsequent COF transaction**

```text
Table 032 / Sub-Table 08 = C
Table 049 / Sub-Table 02 = C or M, as applicable
Table 056 / Sub-Table 09 = applicable MIT/CIT category, when required
```

For the transaction that establishes the credential, Table 032 / Sub-Table 08 should be `I` instead of `C`.

**Required correction:** Apply the COF indicators to every applicable request, using the initial/subsequent value appropriate to the step.

<a id="d-04"></a>

### D-04 – POS Condition Code Table 030 is missing where required

**Affected field:** Element 113, Table 030 (POS Condition Code).

Table 030 is required for EMV and Credential on File transactions, as well as other transaction types specified by ATL105. It carries terminal and point-of-service condition information. Omitting it leaves required transaction context unavailable to the host.

**Observed test-data example**

```text
Element 113 tables present: 005, 031
Table 030: absent
```

**Expected example**

```text
Table 030 = <approved 10-digit POS Condition Code for the certified terminal>
```

The placeholder above is not a literal value to send. Use the value approved for the terminal from the applicable ATL105 code definitions.

**Required correction:** Add the approved ten-digit Table 030 value to each applicable EMV and COF request.

<a id="d-05"></a>

### D-05 – Follow-on transaction amount is invalid or inconsistent with the original approval

**Affected fields:** Element 58 Nonfuel Amount and Element 84 Segment Length in follow-on messages.

Some follow-on request definitions contain an amount longer than the permitted length for Interlink Debit and/or an amount that cannot be justified by the original transaction. After a partial approval, a reversal must use the approved amount from the original response, not an unrelated or larger provisional amount. The invalid amount also makes Segment Length incorrect.

**Observed test-data example**

```json
{
  "NonfuelAmount": "37526954",
  "SegmentLength": "068"
}
```

The amount has eight digits, beyond the stated Interlink Debit maximum.

**Expected example**

```text
Original response Approved Amount: 000001000
Follow-on Nonfuel Amount:           1000
Segment Length after substitution:  064
```

This expected amount illustrates a flow where the approved amount is `000001000`; in execution, use the actual approved amount returned by the original request.

**Required correction:** Resolve follow-on amounts from the original response at runtime, enforce the applicable length and approval limit, and recalculate Segment 100 length after substitution.

<a id="d-06"></a>

### D-06 – Account and card discretionary data are missing pending client input

**Affected fields:** Element 2 Account Number and Element 12 Card Discretionary Block Data.

The financial messages require card data, but the card profile is client-supplied and has not been provided. Empty values leave the messages unusable. The generator must not invent sensitive card data or silently treat an empty field as valid.

**Observed test-data example**

```json
{
  "AccountNumber": "",
  "CardDiscretionaryBlockData": ""
}
```

**Expected example before client data is supplied**

```json
{
  "AccountNumber": "<CLIENT_CARD_PAN>",
  "CardDiscretionaryBlockData": "<CLIENT_CARD_DATA>",
  "testStatus": "BLOCKED - awaiting approved client test-card data"
}
```

The bracketed values are explicit placeholders only; they are not valid transaction values.

**Required correction:** Populate the fields from the approved test-card profile in the format appropriate to the entry mode and step. Until then, block the test and use an explicit placeholder rather than an empty value.

<a id="d-07"></a>

### D-07 – Required debit PIN block is missing pending client input

**Affected field:** Element 33 Encrypted PIN Block Data.

ATL105 requires PIN data for debit transactions except for the specified Purchase Reversal and follow-on cases. The required DUKPT-encrypted value cannot be generated without the client's test PIN and DUKPT key. Applicable requests with an empty Element 33 are incomplete.

**Observed test-data example**

```json
{
  "EncryptedPINBlockData": "",
  "EMVChipData": "... Tag 9F34 = 420300 ..."
}
```

The chip data indicates online PIN, while the corresponding encrypted PIN field is empty.

**Expected example before authorized PIN/key material is supplied**

```json
{
  "EncryptedPINBlockData": "<CLIENT_DUKPT_KSN_AND_ENCRYPTED_PIN_BLOCK>",
  "testStatus": "BLOCKED - awaiting authorized test PIN and DUKPT key"
}
```

The placeholder is not a PIN block or a value to send to a host. Do not include real PINs or key material in this report.

**Required correction:** Generate the approved DUKPT KSN and encrypted PIN block for applicable requests through the authorized process. Until provisioned, block the test and mark the field explicitly.

<a id="d-08"></a>

### D-08 – A manual-entry mode is used for a debit transaction

**Affected field:** Element 113, Table 005 (PAN Entry Mode).

The selected chip-fallback mode indicates fallback to manual card-number entry. ATL105 does not allow manual entry for debit. A debit fallback must use an allowed card-read path, or the test should terminate without offering manual entry.

**Observed test-data example**

```text
Table 005 PAN Entry Mode: 791
```

**Expected example for chip fallback to swipe**

```text
Table 005 PAN Entry Mode: 801
```

If the intended scenario is keyed fallback rather than swipe fallback, it must be removed or redesigned for debit.

**Required correction:** Use the valid fallback-to-swipe mode when appropriate, or remove/rework the manual-entry debit scenario. Add validation that rejects manual-entry modes for debit.

<a id="d-09"></a>

### D-09 – EMV cashback data does not represent the cashback amount

**Affected fields:** Element 190 EMV Chip Data, Tags 9F02, 9F03, and 9C.

For cashback purchases, chip data must reflect the complete amount authorized, the cashback amount, and the transaction type. The current generator logic leaves cashback out of the EMV values, contradicting the separate message fields.

**Observed test-data example**

```json
{
  "NonfuelAmount": "1500",
  "CashAmount": "500",
  "EMVChipData": {
    "9F02": "000000001500",
    "9F03": "000000000000",
    "9C": "00"
  }
}
```

**Expected example**

```json
{
  "NonfuelAmount": "1500",
  "CashAmount": "500",
  "EMVChipData": {
    "9F02": "000000002000",
    "9F03": "000000000500",
    "9C": "09"
  }
}
```

**Required correction:** Generate the EMV tags from the full transaction: Tag 9F02 includes purchase plus cashback, Tag 9F03 carries cashback, and Tag 9C identifies the cashback transaction type.

<a id="d-10"></a>

### D-10 – Totals Request Card Label has the wrong width

**Affected field:** Element 13 Card Label in Segment 105.

ATL105 defines this as a fixed-width, four-character field, left-aligned and space-filled. Emitting only two characters shifts subsequent values in the serialized segment.

**Observed test-data example**

```json
{
  "CardLabel": "DB"
}
```

**Expected example**

```json
{
  "CardLabel": "DB  "
}
```

The expected value contains two trailing spaces; they may not be visible in some editors.

**Required correction:** Emit `DB` followed by two spaces and recalculate Segment 105 length.

<a id="d-11"></a>

### D-11 – Totals Request Segment Length uses the wrong layout

**Affected field:** Element 84 Segment Length in Segment 105.

The length calculation incorrectly applies field separators to the Category Total Data fields. ATL105 separates fields 1–14, including a separator after field 14, but fields 15–17 are contiguous. The short Card Label also contributes to the mismatch.

**Observed test-data example**

```json
{
  "CardLabel": "DB",
  "SegmentLength": "108"
}
```

**Expected example after applying the specified 4-character Card Label and Segment 105 layout**

```json
{
  "CardLabel": "DB  ",
  "SegmentLength": "107"
}
```

**Required correction:** Calculate fields 1–14 plus their 14 separators, then add fields 15–17 without separators. Use the fixed-width Card Label.

<a id="d-12"></a>

### D-12 – Totals do not reflect the transactions in the flow

**Affected fields:** Elements 16, 15, and 42 (Card Type Total Count, Card Type Total Amount, and Grand Total).

Totals must be derived from approved transactions and their outcomes. A timed-out, unapproved purchase must not be counted merely because a reversal follows it. A reversal adjusts a previously approved transaction; it does not create an approval.

**Observed test-data example — timed-out purchase followed by reversal**

```json
{
  "CardTypeTotalCount": "00001",
  "CardTypeTotalAmount": "00000000",
  "GrandTotal": "00000000"
}
```

**Expected example for this flow**

```text
Debit category: omit (net count and amount are zero)
GrandTotal:     00000000
```

For other flows, totals must reflect all approved purchases, completions, reversals, returns, and authorization-only transactions according to ATL105.

**Required correction:** Derive the totals from the complete preceding flow and response outcomes, omit categories with no net activity when required, and compute the grand total per ATL105.

<a id="d-13"></a>

### D-13 – Contactless Magnetic Stripe capability code may be incorrect (supplemental)

**Affected field:** Element 113, Table 005, Terminal PIN Entry Capability Mode.

An earlier 2026-3 sampled review reported that Contactless Magnetic Stripe transactions using entry mode `911` carry capability code `1`, although code `8` is reserved for Contactless Magnetic Stripe capability. This finding was not included in the 2026-4 full-catalog result and must be revalidated.

**Observed example from the supplemental review**

```text
Table 005: 911
POS entry mode: 91
Terminal PIN Entry Capability Mode: 1
```

**Expected example if the 2026-4 rule is unchanged**

```text
Table 005: 918
POS entry mode: 91
Terminal PIN Entry Capability Mode: 8
```

**Required correction:** Confirm the rule in Appendix J of ATL105 2026-4. If unchanged, use capability code `8` and validate the current population.

<a id="d-14"></a>

### D-14 – Expired-card scenario does not assert its expiry objective (supplemental)

**Affected area:** Expired-debit scenario definition and its validation rules.

An earlier sampled review found that the expired-card scenario does not assert evidence that distinguishes an expired card from a valid one, nor does it assert an agreed expiry-dependent outcome. The reviewed EMV data also lacked the expiry-date tag. Without these assertions, the scenario may pass with a non-expired card.

**Observed example from the supplemental review**

```text
Scenario objective: expired debit card
Expiry-dependent rule check: absent
EMV Tag 5F24: absent in the reviewed EMV sample
```

**Expected test definition**

```text
Expiry date: <client-approved expiry date earlier than transaction date>
Rule check: expiry date is earlier than transaction date
Expected issuer/device outcome: <agreed expected behavior>
```

Use the approved card profile and agreed issuer behavior; do not assume the expected response must be a decline.

**Required correction:** Agree on expiry evidence and expected behavior with the test owner and issuer, then add a rule that proves the stated objective.

<a id="d-15"></a>

### D-15 – Generated values do not consistently match their source test-case requests

**Affected area:** Generated message fields and Totals Request values.

Some generated values differ from their source test-case requests. This breaks traceability: even a syntactically valid generated message may test a different amount, identifier, or behavior than intended.

**Observed comparison**

```text
Generated value:    029062
Source request:     029063
```

**Expected result**

```text
Generated value:    029063
Source request:     029063
```

This example shows the mismatch pattern; the affected field should be taken from its source request rather than inferred from the values above.

**Required correction:** Preserve source request values during generation, resolve only explicitly runtime-derived fields, and add a generation-fidelity check before release.

## Supplemental finding status

D-13 and D-14 originate from the earlier 2026-3 sampled review. Treat them as provisional until confirmed against ATL105 2026-4 and the current full population.
