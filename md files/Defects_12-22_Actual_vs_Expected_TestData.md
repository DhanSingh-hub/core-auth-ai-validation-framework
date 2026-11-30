# Defects 12-22: actual vs expected test data (JSON)

Companion to [MasterCard_Credit_Defect_Demo_Sheet 3.md](./MasterCard_Credit_Defect_Demo_Sheet%203.md).

| Item | Value |
|---|---|
| Run | `run_set_19-11` (build `buypass-atl105-mastercard-credit-generated-42c2d5f6ba`) |
| Test data folder | `C:\Users\F5H46GZ\Downloads\run_set_19-11\test_data\` |
| Test cases | `C:\Users\F5H46GZ\Downloads\run_set_19-11\test_cases\test_cases.jsonl` |
| Specification | BUYPASS ATL105 Message Format Specifications, release 2026-4 |

**How to read this sheet**

- **Actual** = copied exactly from the test data file (only the segments that matter are shown).
- **Expected** = the corrected version. `// <-` comments mark every changed line.
- `<...>` = a value that must come from the client, BUYPASS or the run-time response - it cannot be invented.
- **Segment 111 length** = `9 + sum of (6 + data length)` for each table. This formula was checked against 1,562 test data files of the run.

---

## Defect 12 - Segment 111 value breaks an ATL105 rule (D-11)

### TC-076423 - Credential on File Purchase/Capture (Merchant Advice Code) - `TD-TC-076423.json`

**Problem:** Table 005 = `101` (entry mode 10 = Credential on File) and Table 032 = `08001C` (subsequent COF), but Table 049 carries only sub-table `07`. Sub-table `02` (Transaction Initiation Indicator) is required for all subsequent COF transactions (Appendix I-40, PDF p.589).

**Actual**

```json
"Variable Information Data Segment": {
  "SegmentType": "111",
  "SegmentLength": "078",
  "VariableInformationSection": [
    { "VariableInformationIndicator": "005", "VariableInformationLength": "003", "VariableInformation": "101" },
    { "VariableInformationIndicator": "031", "VariableInformationLength": "002", "VariableInformation": "12" },
    { "VariableInformationIndicator": "030", "VariableInformationLength": "010", "VariableInformation": "0100100004" },
    { "VariableInformationIndicator": "032", "VariableInformationLength": "006", "VariableInformation": "08001C" },
    { "VariableInformationIndicator": "049", "VariableInformationLength": "004", "VariableInformation": "071Y" },
    { "VariableInformationIndicator": "056", "VariableInformationLength": "008", "VariableInformation": "0904C101" }
  ]
}
```

**Expected**

```jsonc
"Variable Information Data Segment": {
  "SegmentType": "111",
  "SegmentLength": "082",                    // <- 078 + 4 (sub-table 02 adds "021C")
  "VariableInformationSection": [
    { "VariableInformationIndicator": "005", "VariableInformationLength": "003", "VariableInformation": "101" },
    { "VariableInformationIndicator": "031", "VariableInformationLength": "002", "VariableInformation": "12" },
    { "VariableInformationIndicator": "030", "VariableInformationLength": "010", "VariableInformation": "0100100004" },
    { "VariableInformationIndicator": "032", "VariableInformationLength": "006", "VariableInformation": "08001C" },
    { "VariableInformationIndicator": "049", "VariableInformationLength": "008",   // <- was 004
      "VariableInformation": "021C071Y" },   // <- added 02/1/C (cardholder-initiated, matches Table 056 category C101); 07/1/Y kept
    { "VariableInformationIndicator": "056", "VariableInformationLength": "008", "VariableInformation": "0904C101" }
  ]
}
```

### TC-077185 - Magnetic Stripe Balance Inquiry (Merchant Trace ID max length) - `TD-TC-077185.json`

**Problem:** this is an original stripe read, but Table 005 = `021` (entry mode 02 = partial track). Per Appendix J footnote 1, `02` is meant for follow-on transactions of a `90` original. An original stripe read sends `90` with full track data. The card data `0232` is only an expiry date (same pattern as Defect 7).

**Actual**

```json
"Standard Message Data Segment": {
  "SegmentType": "100",
  "SegmentLength": "068",
  "TerminalIdentifier": "JX41894821001",
  "PromptCode": { "TransactionType": "E", "CardType": "020" },
  "AccountNumber": "5110138382451890",
  "CardDiscretionaryBlockData": "0232"
},
"Variable Information Data Segment": {
  "SegmentType": "111",
  "SegmentLength": "026",
  "VariableInformationSection": [
    { "VariableInformationIndicator": "005", "VariableInformationLength": "003", "VariableInformation": "021" },
    { "VariableInformationIndicator": "031", "VariableInformationLength": "002", "VariableInformation": "12" }
  ]
}
```

**Expected**

```jsonc
"Standard Message Data Segment": {
  "SegmentType": "100",
  "SegmentLength": "<068 - 4 + length of the Track 2 data after '='>",   // <- recalculate
  "TerminalIdentifier": "JX41894821001",
  "PromptCode": { "TransactionType": "E", "CardType": "020" },
  "AccountNumber": "<client MasterCard stripe test card>",
  "CardDiscretionaryBlockData": "<Track 2 data after '=' : YYMM + service code + discretionary data>"   // <- full track, not only expiry
},
"Variable Information Data Segment": {
  "SegmentType": "111",
  "SegmentLength": "026",                    // unchanged (same data length)
  "VariableInformationSection": [
    { "VariableInformationIndicator": "005", "VariableInformationLength": "003", "VariableInformation": "901" },   // <- 90 = stripe read, full track
    { "VariableInformationIndicator": "031", "VariableInformationLength": "002", "VariableInformation": "12" }
  ]
}
```

> Note: the demo sheet's "Expected behavior" for this test says `021` - that is a typo; it should be `90` (`901`).

---

## Defect 13 - Positive boundary test is not at the boundary or not valid (D-15)

### TC-077206 - Encrypted PIN Block Data at max length (36) - `TD-TC-077206.json`

**Problem:** the test should send exactly 36 characters, but the field holds a 32-character placeholder text, so the boundary is not tested.

**Actual**

```json
"Standard Message Data Segment": {
  "SegmentType": "100",
  "SegmentLength": "072",
  "AccountNumber": "5140924315113085",
  "CardDiscretionaryBlockData": "0927",
  "EncryptedPINBlockData": "<AWAITING:EncryptedPINBlockData>",
  "NonfuelAmount": "1500"
}
```

**Expected**

```jsonc
"Standard Message Data Segment": {
  "SegmentType": "100",
  "SegmentLength": "108",                    // <- 072 counts the PIN block as empty; + 36
  "AccountNumber": "5140924315113085",
  "CardDiscretionaryBlockData": "0927",
  "EncryptedPINBlockData": "<exactly 36 characters, produced by the client's HSM / PIN pad for this card>",   // <- real value, length 36
  "NonfuelAmount": "1500"
}
// If no valid 36-character PIN block can be approved for MasterCard, withdraw this positive boundary test.
```

### TC-077218 - Information Byte at max length (1) - `TD-TC-077218.json`

**Problem:** `A` is not a valid Information Byte (valid values: `?`, `0`, `1` - Element 44).

**Actual**

```json
"Standard Message Data Segment": {
  "SegmentType": "100",
  "SegmentLength": "068",
  "InformationByte": "A",
  "PromptCode": { "TransactionType": "E", "CardType": "020" }
}
```

**Expected**

```jsonc
"Standard Message Data Segment": {
  "SegmentType": "100",
  "SegmentLength": "068",                    // unchanged (1 character either way)
  "InformationByte": "0",                    // <- 0 = single-message transmission (Element 44)
  "PromptCode": { "TransactionType": "E", "CardType": "020" }
}
```

---

## Defect 14 - Table 048 (3-D Secure) sent on a POS purchase (C-12)

### TC-075618 - EMV Contact Chip Purchase with MasterCard Authentication Data - `TD-TC-075618.json`

**Problem:** Table 048 applies to e-commerce 3-D Secure transactions (Appendix I-37, PDF p.586). This is an in-store chip purchase (Table 005 = `051`). **BUYPASS must confirm** which option is correct.

**Actual**

```json
"Variable Information Data Segment": {
  "SegmentType": "111",
  "SegmentLength": "049",
  "VariableInformationSection": [
    { "VariableInformationIndicator": "005", "VariableInformationLength": "003", "VariableInformation": "051" },
    { "VariableInformationIndicator": "031", "VariableInformationLength": "002", "VariableInformation": "12" },
    { "VariableInformationIndicator": "030", "VariableInformationLength": "010", "VariableInformation": "0100000004" },
    { "VariableInformationIndicator": "048", "VariableInformationLength": "001", "VariableInformation": "1" }
  ]
}
```

**Expected - option A (BUYPASS says Table 048 is not for POS): remove the table**

```jsonc
"Variable Information Data Segment": {
  "SegmentType": "111",
  "SegmentLength": "042",                    // <- 049 - 7 (Table 048 removed)
  "VariableInformationSection": [
    { "VariableInformationIndicator": "005", "VariableInformationLength": "003", "VariableInformation": "051" },
    { "VariableInformationIndicator": "031", "VariableInformationLength": "002", "VariableInformation": "12" },
    { "VariableInformationIndicator": "030", "VariableInformationLength": "010", "VariableInformation": "0100000004" }
    // <- Table 048 removed; move the Table 048 coverage to an e-commerce 3-D Secure test
  ]
}
```

**Expected - option B (BUYPASS accepts Table 048 on POS):** keep the actual data unchanged, and add an assertion on how BUYPASS treats Table 048 (not only "approved").

---

## Defect 15 - AVS Table 003 waits for the client's AVS data (I-03)

### TC-075699 - EMV Contact Chip Purchase with AVS - `TD-TC-075699.json`

**Problem:** this is not a bug. Table 003 is correctly waiting for client data and the test is `needs_client_input`. When the data arrives, fill it in and recalculate both lengths.

**Actual**

```json
"Variable Information Data Segment": {
  "SegmentType": "111",
  "SegmentLength": "045",
  "VariableInformationSection": [
    { "VariableInformationIndicator": "005", "VariableInformationLength": "003", "VariableInformation": "051" },
    { "VariableInformationIndicator": "031", "VariableInformationLength": "002", "VariableInformation": "12" },
    { "VariableInformationIndicator": "030", "VariableInformationLength": "010", "VariableInformation": "0100000004" },
    { "VariableInformationIndicator": "003",
      "VariableInformationLength": "<AWAITING:VariableInformationLength[4]>",
      "VariableInformation": "<AWAITING:VariableInformation[4]>" }
  ]
}
```

**Expected (format example - the real ZIP and street come from the client's AVS test card)**

```jsonc
"Variable Information Data Segment": {
  "SegmentType": "111",
  "SegmentLength": "068",                    // <- 42 + 6 + 20 (example data length); recalculate for the real value
  "VariableInformationSection": [
    { "VariableInformationIndicator": "005", "VariableInformationLength": "003", "VariableInformation": "051" },
    { "VariableInformationIndicator": "031", "VariableInformationLength": "002", "VariableInformation": "12" },
    { "VariableInformationIndicator": "030", "VariableInformationLength": "010", "VariableInformation": "0100000004" },
    { "VariableInformationIndicator": "003",
      "VariableInformationLength": "020",    // <- 9 (ZIP) + 11 (street) in this example
      "VariableInformation": "<ZIP 5 + 4 spaces, or ZIP+4 (9)><street address 0-20>" }   // e.g. "303281234" + "123 MAIN ST"
  ]
}
// Also assert the AVS result in the response (Segment 112, Table 003), not only the Response Code.
```

---

## Defect 16 - 'Different terminal' negative test uses an unknown terminal (C-07)

### TC-076167 - Keyed Purchase, then Reversal from a different terminal → declined - `TD-TC-076167.step2.reversal.json`

**Problem:** step 2 uses the made-up terminal `VS24671841985066391107`. The "different terminal" must be a second **real** terminal of the same merchant (Element 102: "must be assigned by and set up at BUYPASS"). The same file also has Defect 3 (expiry `0430` should be `3004`) and Defect 20 (approval number placeholder).

**Actual**

```json
"Standard Message Data Segment": {
  "SegmentType": "100",
  "SegmentLength": "087",
  "TerminalIdentifier": "VS24671841985066391107",
  "PromptCode": { "TransactionType": "8", "CardType": "020" },
  "AccountNumber": "5189638922468029",
  "CardDiscretionaryBlockData": "0430",
  "SequenceNumber": "761671",
  "ApprovalNumber": "<ApprovalNumber from step 1 response>"
}
```

**Expected**

```jsonc
"Standard Message Data Segment": {
  "SegmentType": "100",
  "SegmentLength": "<065 + length of the second Terminal Identifier>",   // <- recalculate
  "TerminalIdentifier": "<second real Terminal Identifier of the same merchant, assigned by BUYPASS - still different from step 1 'JX41894821001'>",   // <- C-07
  "PromptCode": { "TransactionType": "8", "CardType": "020" },
  "AccountNumber": "5189638922468029",
  "CardDiscretionaryBlockData": "3004",      // <- D-16: follow-on expiry as YYMM (original MMYY 0430)
  "SequenceNumber": "761671",
  "ApprovalNumber": "<6-character Approval Number from the step 1 response>"   // <- filled at run time (Defect 20)
}
```

> TC-077179 (listed under Defect 16 in the demo sheet) has **no test data files**. It belongs to Defect 32 ("No test data generated").

---

## Defect 17 - Mail/Phone Authorization Only completed with Transaction Type 6 (S-05)

### TC-076725 - Mail/Phone Authorization Only, then Mail/Phone Purchase - `TD-TC-076725.step2.completion.json`

**Problem:** step 1 = Type `B` (Mail/Phone Authorization Only). Step 2 completes it with Type `6` plus the approval number. ATL105 names completion codes only for POS (`0`) and customer-activated (`4`) purchases, so **BUYPASS must confirm** the code.

**Actual**

```json
"Standard Message Data Segment": {
  "SegmentType": "100",
  "SegmentLength": "078",
  "PromptCode": { "TransactionType": "6", "CardType": "020" },
  "AccountNumber": "5130868284295864",
  "CardDiscretionaryBlockData": "0427",
  "ApprovalNumber": "<ApprovalNumber from step 1 response>"
}
```

**Expected**

```jsonc
"Standard Message Data Segment": {
  "SegmentType": "100",
  "SegmentLength": "078",                    // unchanged (1-character Transaction Type either way)
  "PromptCode": {
    "TransactionType": "<6 or 0 - as confirmed by BUYPASS>",   // <- S-05: keep 6 only if BUYPASS confirms it
    "CardType": "020"
  },
  "AccountNumber": "5130868284295864",
  "CardDiscretionaryBlockData": "0427",
  "ApprovalNumber": "<6-character Approval Number from the step 1 response>"   // <- run time (Defect 20)
}
```

---

## Defect 18 - Test objective names a different transaction (C-05)

### TC-076723 - test case record (`test_cases.jsonl` line 1124)

**Problem:** the test data sends `TransactionType = "B"` (Mail/Phone Authorization Only) and the name says Mail/Phone, but the objective says just "Authorization Only". This is a test case fix only; the test data is correct.

**Actual**

```json
{
  "id": "TC-076723",
  "name": "BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only with Network Token Data Request sent → approved",
  "test_objective": "Decision table: Authorization Only with segment 153 sent (the rule's condition holds)",
  "status": "ready"
}
```

**Expected**

```jsonc
{
  "id": "TC-076723",
  "name": "BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only with Network Token Data Request sent → approved",
  "test_objective": "Decision table: Mail/Phone Authorization Only with segment 153 sent (the rule's condition holds)",   // <- C-05
  "status": "needs_client_input"             // <- Segment 153 token is synthesized (Defect 19)
}
```

---

## Defect 19 - Network token data (Segment 153) is synthesized; indicator and length to confirm (I-06, S-03, S-04)

### TC-076658 - Keyed Authorization Only with Network Token Data Request - `TD-TC-076658.json`

**Problem:** three problems in one segment.

- The token is made up by the generator.
- Table 004 = `Y` (network token) while Element 2 carries the clear card number `5140312601563116`.
- Length `051` assumes a Field Separator after every field. ATL105 p.310 reads as 049 or 050.

Decoded `NetworkTokenData`: table `001` len `019` = `6792841065376447834` (token) · table `002` len `004` = `2701` (token expiry) · table `004` len `001` = `Y`.

**Actual**

```json
"Standard Message Data Segment": {
  "PromptCode": { "TransactionType": "3", "CardType": "020" },
  "AccountNumber": "5140312601563116"
},
"Network Token Data Request": {
  "SegmentType": "153",
  "SegmentLengthIndicator": "051",
  "NetworkTokenData": "00101967928410653764478340020042701004001Y"
}
```

**Expected - option A (real network token, flag Y)**

```jsonc
"Standard Message Data Segment": {
  "PromptCode": { "TransactionType": "3", "CardType": "020" },
  "AccountNumber": "<as confirmed by BUYPASS for flag Y: the token or the PAN>"   // <- S-04: ATL105 does not say which field carries the token
},
"Network Token Data Request": {
  "SegmentType": "153",
  "SegmentLengthIndicator": "<049 / 050 / 051 - Field Separator rule confirmed by BUYPASS>",   // <- S-03
  "NetworkTokenData": "001<len><real provisioned token from client>002004<token expiry YYMM>004001Y"   // <- I-06: client data
}
```

**Expected - option B (clear PAN stays in Element 2)**

```jsonc
"Network Token Data Request": {
  "SegmentType": "153",
  "SegmentLengthIndicator": "<recalculate - Field Separator rule confirmed by BUYPASS>",
  "NetworkTokenData": "001<len><real provisioned token>002004<token expiry YYMM>004001N"   // <- N = Clear PAN (p.312)
}
// In both options the test stays out of 'ready' until the client supplies the token and BUYPASS confirms the rules.
```

---

## Defect 20 - Follow-on values are instruction text, filled in at run time (I-02)

### TC-075685 - EMV Purchase, then Reversal (issuer decline) - `TD-TC-075685.step2.reversal.json`

**Problem:** this is not a bug; it is expected for follow-on steps. The test harness must replace the instruction text with the real Approval Number from the step 1 response, then recalculate the Segment 100 length. This file also waits for client card data (Defect 22).

**Actual**

```json
"Standard Message Data Segment": {
  "SegmentType": "100",
  "SegmentLength": "058",
  "TerminalIdentifier": "JX41894821001",
  "PromptCode": { "TransactionType": "8", "CardType": "020" },
  "AccountNumber": "<AWAITING:AccountNumber>",
  "CardDiscretionaryBlockData": "<AWAITING:CardDiscretionaryBlockData>",
  "NonfuelAmount": "1500",
  "SequenceNumber": "756851",
  "ApprovalNumber": "<ApprovalNumber from step 1 response>"
}
```

**Expected (at send time)**

```jsonc
"Standard Message Data Segment": {
  "SegmentType": "100",
  "SegmentLength": "<recalculate after Account Number, Card Discretionary Block Data and Approval Number are filled in>",
  "TerminalIdentifier": "JX41894821001",
  "PromptCode": { "TransactionType": "8", "CardType": "020" },
  "AccountNumber": "<same card as step 1 - client test card>",        // <- Defect 22
  "CardDiscretionaryBlockData": "<step 1 expiry as YYMM>",           // <- follow-on format (Section 10.1.8.2)
  "NonfuelAmount": "1500",
  "SequenceNumber": "756851",
  "ApprovalNumber": "<6 characters from the step 1 response, e.g. 7IYI8R>"   // <- the test case's own example value
}
```

The same pattern applies to `TD-TC-076166.step2.reversal.json`, `TD-TC-076596.step2.cancellation.json`, `TD-TC-076613.step2.cancellation.json`, `TD-TC-076597.step2.completion.json` and `TD-TC-076725.step2.completion.json`.

---

## Defect 21 - EMV chip data is generated, not from a card or simulator (I-04)

### TC-075618 (and every chip test) - `TD-TC-075618.json`

**Problem:** the CA Public Key checksum is the same sample value in every chip test, and the cryptogram (9F26), ATC (9F36), unpredictable number (9F37) and TVR (95) are generated. The issuer cannot validate them (Element 190: "exact values that were present on the card to terminal interface").

**Actual**

```json
"EMV Request Data Segment": {
  "SegmentType": "130",
  "SegmentLength": "0204",
  "CAPublicKeyFileChecksum": "2012091700000100000102171",
  "EMVCardSequenceNumber": "001",
  "EMVChipDataLength": "147",
  "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601189C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260850652082A41781339F2701809F3303E0F0C89F34035E03029F3501229F3602187B9F370432556ADB9F41030128509F530152",
  "EMVAdditionalInformationIndicator": "001",
  "EMVAdditionalInformationLength": "006",
  "EMVAdditionalInformation": "EMVYES"
}
```

**Expected**

```jsonc
"EMV Request Data Segment": {
  "SegmentType": "130",
  "SegmentLength": "<recalculate for the real chip data>",
  "CAPublicKeyFileChecksum": "<25-digit checksum from this device's last CA Public Key File Load>",   // <- Element 187
  "EMVCardSequenceNumber": "<from the card, tag 5F34>",
  "EMVChipDataLength": "<length of the real chip data>",
  "EMVChipData": "<TLV captured from the client's MasterCard test card / simulator / HSM: real 9F26, 9F36, 9F37, 95, 9F10 ...>",   // <- Element 190
  "EMVAdditionalInformationIndicator": "001",
  "EMVAdditionalInformationLength": "006",
  "EMVAdditionalInformation": "EMVYES"
}
// Contactless tests (e.g. TC-075757) also need contactless-specific tags confirmed with an M/Chip kernel trace.
```

---

## Defect 22 - Segment 100 value awaited from the client (I-09)

### TC-077193 - `TD-TC-077193.json`

**Problem:** the Account Number is an `<AWAITING:...>` placeholder; the client must supply a MasterCard test card. Note: the **empty `PromptCode`** is intentional - this test is "Required field Prompt Code omitted" (the demo sheet lists it under "Not defects"), so keep it empty.

**Actual**

```json
"Standard Message Data Segment": {
  "SegmentType": "100",
  "SegmentLength": "054",
  "InformationByte": "0",
  "TerminalIdentifier": "VZ15598162001",
  "PromptCode": "",
  "AccountNumber": "<AWAITING:AccountNumber>",
  "CardDiscretionaryBlockData": "1030",
  "PumpLaneNumber": "01",
  "NonfuelAmount": "1500",
  "SequenceNumber": "771931"
}
```

**Expected**

```jsonc
"Standard Message Data Segment": {
  "SegmentType": "100",
  "SegmentLength": "<054 + length of the Account Number>",                     // <- recalculate
  "InformationByte": "0",
  "TerminalIdentifier": "VZ15598162001",
  "PromptCode": "",                                                               // intended violation of this negative test - keep
  "AccountNumber": "<client MasterCard test card number>",                        // <- I-09
  "CardDiscretionaryBlockData": "1030",
  "PumpLaneNumber": "01",
  "NonfuelAmount": "1500",
  "SequenceNumber": "771931"
}
```

### TC-075685 step 2 - `TD-TC-075685.step2.reversal.json`

See Defect 20: `AccountNumber` and `CardDiscretionaryBlockData` are `<AWAITING:...>` and must be the same card as step 1, with the expiry as YYMM.

---

## Summary

| Defect | Test case | What changes in the expected JSON | Who acts |
|---|---|---|---|
| 12 | TC-076423 | Table 049 `071Y` → `021C071Y`, length 004 → 008, Seg 111 078 → 082 | Generator team |
| 12 | TC-077185 | Table 005 `021` → `901`, full Track 2 data | Generator team + client card |
| 13 | TC-077206 | 36-character PIN block, Seg 100 072 → 108 (or withdraw) | Client / generator team |
| 13 | TC-077218 | InformationByte `A` → `0` | Generator team |
| 14 | TC-075618 | Remove Table 048 (Seg 111 049 → 042), or keep if BUYPASS agrees | BUYPASS |
| 15 | TC-075699 | Fill Table 003 with client AVS data, recalculate lengths | Client |
| 16 | TC-076167 | Second real terminal; expiry `0430` → `3004` | BUYPASS / client + generator team |
| 17 | TC-076725 | Transaction Type `6` or `0` | BUYPASS |
| 18 | TC-076723 | Objective → "Mail/Phone Authorization Only" | Generator team |
| 19 | TC-076658 | Real token; flag Y/N and length confirmed | Client + BUYPASS |
| 20 | TC-075685 etc. | Approval Number from the step 1 response at run time | Test harness |
| 21 | All chip tests | Real chip data + CA key checksum | Client simulator |
| 22 | TC-077193 | Client card number (empty Prompt Code is intentional - keep) | Client |
