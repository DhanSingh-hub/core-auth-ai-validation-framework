# 17Brs_14_Dec: total_Consildated_BR_Defect - 8 unique defects (Spec BUYPASS_Platform_ATL105_Message 2026-5)

<table>
<thead>
<tr>
<th align="left" valign="top">Item</th>
<th align="left" valign="top">Value</th>
</tr>
</thead>
<tbody>
<tr>
<td align="left" valign="top">

Run

</td>
<td align="left" valign="top">

17Brs_14_Dec - 1 BRs, each validated separately from only this run's own files

</td>
</tr>
<tr>
<td align="left" valign="top">

Test cases / test data

</td>
<td align="left" valign="top">

305 TCs across the 1 BRs; 518 test data files

</td>
</tr>
<tr>
<td align="left" valign="top">

DEV status of the test cases

</td>
<td align="left" valign="top">

Every test case was validated, whatever its DEV status. **status:** `pending_sme` 304 · `blocked_no_test_data` 1; **status_reasons:** `pending_sme` 305 · `needs_client_input` 211 · `requires_review` 302 · `blocked_no_test_data` 1 (of 305 test cases). A DEV status is not itself reported as a defect; the defects in this sheet are in 162 of these test cases (status_reasons: `pending_sme` 162 · `needs_client_input` 125 · `requires_review` 159).

</td>
</tr>
<tr>
<td align="left" valign="top">

Specification

</td>
<td align="left" valign="top">

**Spec BUYPASS_Platform_ATL105_Message** - BUYPASS Platform ATL105 Message Format Specifications **2026-5**; every quoted sentence below was found word for word on the cited PDF page

</td>
</tr>
<tr>
<td align="left" valign="top">

Not used

</td>
<td align="left" valign="top">

ATL105 Reference Compendium; other ATL105 versions (2026-3, 2026-4) and addenda (incl. TransArmor); network, EMV and other product guides (incl. IIN, Petroleum, Conexxus, InComm); earlier defect reports and earlier runs; MANIFEST.json, build_manifest.json, run_set.json, DELIVERY_CONTRACT.md, coverage\, reports\, test_data_meta\ and the generator's own validation/coverage/readiness files

</td>
</tr>
<tr>
<td align="left" valign="top">

Scope

</td>
<td align="left" valign="top">

Request level only: BR, scenarios, test cases and test data JSON. Not in scope: response codes and expected responses, wire conversion by the Provo converter, coverage gaps, the generator's open questions (open items, fact tickets) and a readiness status as a defect in itself (pending/blocked status, awaiting inputs, test cases without test data). Test cases and values that carry a DEV readiness status (pending_sme, needs_client_input, requires_review, blocked_verification) are validated like all others and their defects are reported.

</td>
</tr>
<tr>
<td align="left" valign="top">

How the defects were found

</td>
<td align="left" valign="top">

Deterministic rules on 100% of every BR's test data files and test cases; every failure pattern AI-reviewed against the cited page; rejected patterns are listed per BR under "Not defects" and not counted

</td>
</tr>
<tr>
<td align="left" valign="top">

Result

</td>
<td align="left" valign="top">

**8 unique defects** (7 test data · 1 test design · 0 BR / scenario); High 5 · Medium 2 · Low 1. A defect that repeats in several BRs is listed once here (Scope "Common - k of 1 BRs"); the per-BR sheets hold **8 BR-level defect entries** (1 BRs with defects, 0 without); 162 test cases affected. See "Defects per BR" below

</td>
</tr>
<tr>
<td align="left" valign="top">

Per-BR defect sheets (all defects)

</td>
<td align="left" valign="top">

[star_signature_debit_signature_debit](<star_signature_debit_signature_debit/Defect_Report.md>)

</td>
</tr>
<tr>
<td align="left" valign="top">

Signs used in the examples

</td>
<td align="left" valign="top">

❌ = actual value that breaks the rule · ✅ = the value ATL105 2026-5 requires (comment on the same line) · bold TC = the worked example

</td>
</tr>
</tbody>
</table>

**How to read the example test data:** a test-data file is the request message sent to BUYPASS. It is built from **segments** (Segment 100 Standard Message, Segment 102 Product Code, Segment 105 Totals, Segment 111 Variable Information, Segment 130 EMV, ...). Segment 111 holds small **tables** (Table ID, Length, Data). The **Prompt Code** in Segment 100 is the **Transaction Type** (Appendix G) plus the 3-digit **Card Type** (Appendix E). Every worked example below shows the **complete test data** of the example test case exactly as delivered; the line with the defect carries a comment: ❌ the actual value → ✅ the value ATL105 2026-5 requires.

**Confirmation gates (a candidate is reported only if it passes all of them):**

1. **Spec only** - the rule is a sentence or table row of the ATL105 2026-5 PDF, quoted word for word and machine-verified on the cited page.
2. **Program-aware** - the rule applies only to the card programs, message types, transaction types and step roles it names.
3. **Not an intended violation** - a negative test's own target is never reported.
4. **DEV status does not exempt** - test cases with the DEV status pending_sme, needs_client_input, requires_review or blocked_verification are validated like every other test case. Stand-in values (card number, track, PIN block, EMV data, terminal ID) are judged on format; where ATL105 lists the allowed codes (for example EMVYES / EMVNOT, Card Label) the list is the format. Runtime-linked values (filled from a response at execution) are judged on format and linkage; a relation between amounts is still reported when they provably cancel out (same declared response value on both sides). A placeholder is reported when ATL105 and the message itself determine the value (for example a length); only a placeholder whose value can come from the client alone is listed under "Not defects".
5. **Deterministic and complete** - the same exact condition was evaluated by code on every test case and every test data file.
6. **AI review** - every failure pattern was opened and checked against the cited page; patterns judged false were removed and are listed under "Not defects".

## Defect numbers in this sheet

<table>
<thead>
<tr>
<th align="left" valign="top">#</th>
<th align="left" valign="top">Defect</th>
<th align="left" valign="top">Defect type</th>
<th align="left" valign="top">Severity</th>
<th align="left" valign="top">Scope</th>
<th align="left" valign="top">Test cases</th>
</tr>
</thead>
<tbody>
<tr><td>1</td><td><code>D-EMV-003</code> EMV Chip Data Length must equal the byte length of EMV Chip Data</td><td>Test data defect</td><td>High</td><td>Unique - star_signature_debit_signature_debit</td><td>92</td></tr>
<tr><td>2</td><td><code>D-EMV-008</code> EMV Chip Data must include tag 9F06 (AID) or tag 84</td><td>Test data defect</td><td>High</td><td>Unique - star_signature_debit_signature_debit</td><td>92</td></tr>
<tr><td>3</td><td><code>D-MSG-007</code> Standard Message Data Segment length does not match its fields and separators</td><td>Test data defect</td><td>High</td><td>Unique - star_signature_debit_signature_debit</td><td>14</td></tr>
<tr><td>4</td><td><code>D-PRG-012</code> Transaction type not supported for Signature Debit card processing</td><td>Test design defect</td><td>High</td><td>Unique - star_signature_debit_signature_debit</td><td>5</td></tr>
<tr><td>5</td><td><code>D-TOT-008</code> Card Label is not a listed code of four characters</td><td>Test data defect</td><td>High</td><td>Unique - star_signature_debit_signature_debit</td><td>21</td></tr>
<tr><td>6</td><td><code>D-VI-034</code> Fraud Enhanced Data (Table 039) is not a valid DDMMCCYY date</td><td>Test data defect</td><td>Medium</td><td>Unique - star_signature_debit_signature_debit</td><td>7</td></tr>
<tr><td>7</td><td><code>D-VI-054</code> Universal Unique Identifier (Table 029) sent on a transaction that never received one</td><td>Test data defect</td><td>Medium</td><td>Unique - star_signature_debit_signature_debit</td><td>7</td></tr>
<tr><td>8</td><td><code>D-LIF-016</code> Time-out reversal does not carry the terminal local date and time</td><td>Test data defect</td><td>Low</td><td>Unique - star_signature_debit_signature_debit</td><td>42</td></tr>
</tbody>
</table>

## Defects per BR (how the unique defects add up to the per-BR sheets)

Each row is one BR: its number of defects and, in this sheet's numbering, every defect number; the BR link opens its per-BR sheet with all of them.

<table>
<thead>
<tr>
<th align="left" valign="top">#</th>
<th align="left" valign="top">BR</th>
<th align="left" valign="top">Program</th>
<th align="left" valign="top">Total defects</th>
<th align="left" valign="top">Defect numbers in this sheet</th>
<th align="left" valign="top">Test cases with defects</th>
</tr>
</thead>
<tbody>
<tr><td>1</td><td><a href="star_signature_debit_signature_debit/Defect_Report.md">star_signature_debit_signature_debit</a></td><td>SIGNATURE_DEBIT</td><td>8</td><td>1 <code>D-EMV-003</code> · 2 <code>D-EMV-008</code> · 3 <code>D-MSG-007</code> · 4 <code>D-PRG-012</code> · 5 <code>D-TOT-008</code> · 6 <code>D-VI-034</code> · 7 <code>D-VI-054</code> · 8 <code>D-LIF-016</code></td><td>162</td></tr>
<tr><td></td><td><b>Total (1 BRs)</b></td><td></td><td><b>8</b></td><td><b>8 unique defect numbers</b></td><td><b>162</b></td></tr>
</tbody>
</table>

---

## Defect 1: EMV Chip Data Length must equal the byte length of EMV Chip Data

<table>
<thead>
<tr>
<th align="left" valign="top">S.No</th>
<th align="left" valign="top">Test cases / test data included</th>
<th align="left" valign="top">Defect type</th>
<th align="left" valign="top">Description</th>
<th align="left" valign="top">Example test data</th>
</tr>
</thead>
<tbody>
<tr>
<td align="left" valign="top">

1

</td>
<td align="left" valign="top">

**Unique - star_signature_debit_signature_debit; 92 test cases (names in each BR sheet):**<br>**DEV status of these test cases:** `pending_sme` 92 · `needs_client_input` 92 · `requires_review` 89<br>• `star_signature_debit_signature_debit` - 92 TC / 96 TD: **TC-041286**..TC-041312, TC-041314..TC-041341, TC-041343..TC-041344, TC-041489..TC-041504, TC-041506..TC-041521, TC-041595..TC-041596, TC-041598 ([BR sheet](<star_signature_debit_signature_debit/Defect_Report.md>))

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 130 EMV data)<br>`D-EMV-003` · High

</td>
<td align="left" valign="top">

**EMV Chip Data Length is three digits and equals the number of bytes in EMV Chip Data, including its 2-byte table length. In the JSON hex rendering that is the number of hex characters divided by two.**<br><br>**Why this is a defect:** 2026-5 defines EMV Chip Data Length as the length of the following field, EMV Chip Data, which holds at most 999 bytes and is binary after its table length; each byte appears as two hex characters in the JSON.<br><br>**Effect:** The host reads as many bytes as the length announces. A length counting hex characters makes it read past the chip data into the next fields, so the EMV request cannot be parsed.<br><br>**Fix:** Set EMV Chip Data Length to the byte count of EMV Chip Data (hex characters divided by two) as three digits.<br><br>**Review:** ❌ confirmed - EMV Chip Data Length carries the hex character count instead of the byte length of the binary chip data (Elements 189/190, pp.477-478).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.477 (13-137)**, 13.2 Element 189 EMV Chip Data Length: "Identifies the length of the following field, EMV Chip Data, in an EMV transaction request and response." ✅ - [open PDF](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=477>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.477 (13-137)**, 13.2 Element 189 EMV Chip Data Length: "Number: 189 Name: EMV Chip Data Length Character Type: N Maximum Length: 3 bytes Representation: Fixed length of three digits" ✅ - [open PDF](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=477>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.478 (13-138)**, 13.2 Element 190 EMV Chip Data: "Character Type: ANSB Maximum Length: 999 bytes Representation: Variable length of 999 characters, preceded by three digit length indicator All fields after the table length are in binary format." ✅ - [open PDF](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=478>)

</td>
<td align="left" valign="top">

**BR `star_signature_debit_signature_debit`**<br>**Worked example - TC-041286** (BR1_TS1_TC2) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / EMV_CONTACT; step 1 purchase (Transaction Type 0, entry mode 05) → EMV Financial Transaction Request<br>**Step 1 - purchase - EMV Financial Transaction Request** ([TD-TC-041286.json](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/17Brs_14_Dec/star_signature_debit_signature_debit/test_data/TD-TC-041286.json>))

```jsonc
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
      "AccountNumber": "9999999084554986",
      "CardDiscretionaryBlockData": "310720104223712",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "412861",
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
      "SegmentLength": "0178",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "",
      "EMVChipDataLength": "248",  // ❌ ACTUAL "248" → ✅ EXPECTED: 124  [D-EMV-003]
      "EMVChipData": "01225F2A02084082025800950580000480009A032601039C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260861DB8B3228B66CAD9F2701809F3303E0F0C89F34035E03029F3501229F3602444B9F3704AAA30F7D9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

**What is wrong:** Step 1 **EMV Request Data Segment → EMVChipDataLength**<br>• **Actual** = `248` ❌<br>• **Expected** = 124 ✅<br>• **Corrected value** = `124`<br>• **Note**: EMV Chip Data has 248 hex characters = 124 bytes<br><br>**Check by hand:** [TD-TC-041286.json](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/17Brs_14_Dec/star_signature_debit_signature_debit/test_data/TD-TC-041286.json>) → `/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipDataLength` → [PDF p.477](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=477>)

</td>
</tr>
</tbody>
</table>

---

## Defect 2: EMV Chip Data must include tag 9F06 (AID) or tag 84

<table>
<thead>
<tr>
<th align="left" valign="top">S.No</th>
<th align="left" valign="top">Test cases / test data included</th>
<th align="left" valign="top">Defect type</th>
<th align="left" valign="top">Description</th>
<th align="left" valign="top">Example test data</th>
</tr>
</thead>
<tbody>
<tr>
<td align="left" valign="top">

2

</td>
<td align="left" valign="top">

**Unique - star_signature_debit_signature_debit; 92 test cases (names in each BR sheet):**<br>**DEV status of these test cases:** `pending_sme` 92 · `needs_client_input` 92 · `requires_review` 89<br>• `star_signature_debit_signature_debit` - 92 TC / 96 TD: **TC-041286**..TC-041312, TC-041314..TC-041341, TC-041343..TC-041344, TC-041489..TC-041504, TC-041506..TC-041521, TC-041595..TC-041596, TC-041598 ([BR sheet](<star_signature_debit_signature_debit/Defect_Report.md>))

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 130 EMV data)<br>`D-EMV-008` · High

</td>
<td align="left" valign="top">

**The TLV items in EMV Chip Data include the Application Identifier (tag 9F06) or the Dedicated File Name (tag 84).**<br><br>**Why this is a defect:** 2026-5 states that, for the EMV transaction to be processed properly, the AID TLV (tag 9F06) or the Dedicated File Name (tag 84) must be included in EMV Chip Data.<br><br>**Effect:** Without an application identifier the host cannot process the EMV transaction properly, so the intended chip flow is not exercised.<br><br>**Fix:** Add a 9F06 or 84 TLV item for the card application to EMV Chip Data and update the lengths.<br><br>**Review:** ❌ confirmed - The Signature Debit EMV request's EMV Chip Data has neither tag 9F06 nor tag 84; Element 190 (p.478) requires one of them for the EMV transaction to be processed properly, and 10.4.1 (p.108) and 10.14.2.3 (p.161) support contact and contactless chip for STAR Signature Debit.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.478 (13-138)**, 13.2 Element 190 EMV Chip Data: "Note: For the EMV transaction to be processed properly, the Application ID (AID) TLV (tag 9F06) or Dedicated File Name (tag 84) must be included in Data Element No. 190 (EMV Chip Data)." ✅ - [open PDF](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=478>)

</td>
<td align="left" valign="top">

**BR `star_signature_debit_signature_debit`**<br>**Worked example - TC-041286** (BR1_TS1_TC2) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / EMV_CONTACT; step 1 purchase (Transaction Type 0, entry mode 05) → EMV Financial Transaction Request<br>**Step 1 - purchase - EMV Financial Transaction Request** ([TD-TC-041286.json](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/17Brs_14_Dec/star_signature_debit_signature_debit/test_data/TD-TC-041286.json>))

```jsonc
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
      "AccountNumber": "9999999084554986",
      "CardDiscretionaryBlockData": "310720104223712",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "412861",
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
      "SegmentLength": "0178",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "",
      "EMVChipDataLength": "248",
      "EMVChipData": "01225F2A02084082025800950580000480009A032601039C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260861DB8B3228B66CAD9F2701809F3303E0F0C89F34035E03029F3501229F3602444B9F3704AAA30F7D9F41030128509F530152",  // ❌ ACTUAL "01225F2A02084082025800950580000480009A032601039C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260861DB8B3228B66CAD9F2701809F3303E0F0C89F34035E03029F3501229F3602444B9F3704AAA30F7D9F41030128509F530152" → ✅ EXPECTED: tag 9F06 or 84 present  [D-EMV-008]
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

**What is wrong:** Step 1 **EMV Request Data Segment → EMVChipData**<br>• **Actual** = `01225F2A02084082025800950580000480009A032601039C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260861DB8B3228B66CAD9F2701809F3303E0F0C89F34035E03029F3501229F3602444B9F3704AAA30F7D9F41030128509F530152` ❌<br>• **Expected** = tag 9F06 or 84 present ✅<br>• **Note**: tags present: 5F2A,82,95,9A,9C,9F02,9F03,9F10,9F1A,9F1E,9F26,9F27,9F33,9F34,9F35,9F36,9F37,9F41,9F53<br><br>**Check by hand:** [TD-TC-041286.json](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/17Brs_14_Dec/star_signature_debit_signature_debit/test_data/TD-TC-041286.json>) → `/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData` → [PDF p.478](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=478>)

</td>
</tr>
</tbody>
</table>

---

## Defect 3: Standard Message Data Segment length does not match its fields and separators

<table>
<thead>
<tr>
<th align="left" valign="top">S.No</th>
<th align="left" valign="top">Test cases / test data included</th>
<th align="left" valign="top">Defect type</th>
<th align="left" valign="top">Description</th>
<th align="left" valign="top">Example test data</th>
</tr>
</thead>
<tbody>
<tr>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

**Unique - star_signature_debit_signature_debit; 14 test cases (names in each BR sheet):**<br>**DEV status of these test cases:** `pending_sme` 14 · `needs_client_input` 6 · `requires_review` 14<br>• `star_signature_debit_signature_debit` - 14 TC / 14 TD: **TC-041298**, TC-041311, TC-041328, TC-041340, TC-041357, TC-041370, TC-041391, TC-041402, TC-041418, TC-041429, TC-041445, TC-041456, TC-041472, TC-041484 ([BR sheet](<star_signature_debit_signature_debit/Defect_Report.md>))

</td>
<td align="left" valign="top">

**Test data defect**<br>(Message structure / Segment Length)<br>`D-MSG-007` · High

</td>
<td align="left" valign="top">

**The Segment Length of Segment 100 must equal the length of every transmitted field, including Segment Type and Segment Length, plus one Field Separator after each field; empty fields still count their separator.**<br><br>**Why this is a defect:** 2026-5 defines Segment Length as the length of all data elements plus all Field Separators, including the Segment Type length, and requires a separator even for fields that are not populated.<br><br>**Effect:** The host reads the segment boundary from this value; a wrong length makes the message structurally invalid and the request may be rejected or misparsed.<br><br>**Fix:** Recompute Segment Length from the fields as sent: add each field's length plus one separator per field, including Segment Type, Segment Length and empty fields, and write it as three digits.<br><br>**Review:** ❌ confirmed - Segment 100 Segment Length excludes the Field Separators that Element 84 (p.406) and the Segment 100 table (p.223) count; same generator pattern in every program.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.406 (13-66)**, 13.2 Element 84 Segment Length: "This figure is calculated using the lengths of all data elements in the segment plus all Field Separators/Product Data Field Delimiters related to those elements." ✅ - [open PDF](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=406>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.223 (12-6)**, 12.1 Standard Message Data Segment: "Identifies the data segment's length, including Segment Type's length and Field Separators." ✅ - [open PDF](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=223>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.223 (12-6)**, 12.1 Standard Message Data Segment: "only three fields should be transmitted with the third field followed by a Field Separator. The following table illustrates the layout of the Standard Message Data Segment: Note: All fields are separated by a Field Separator. When a field is not populated, still send the Field Separator." ✅ - [open PDF](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=223>)

</td>
<td align="left" valign="top">

**BR `star_signature_debit_signature_debit`**<br>**Worked example - TC-041298** (BR1_TS1_TC14) · Positive · decision_table<br>**Name:** *BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with cvm = online_pin → approved*<br>**Test case design:** PURCHASE / EMV_CONTACT; step 1 purchase (Transaction Type 0, entry mode 05) → EMV Financial Transaction Request<br>**Step 1 - purchase - EMV Financial Transaction Request** ([TD-TC-041298.json](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/17Brs_14_Dec/star_signature_debit_signature_debit/test_data/TD-TC-041298.json>))

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "101",  // ❌ ACTUAL "101" → ✅ EXPECTED: 119  [D-MSG-007]
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "020"
      },
      "AccountNumber": "9999999084554986",
      "CardDiscretionaryBlockData": "310720104223712",
      "EncryptedPINBlockData": "6EB81A7E68259EC94ED958B0ECCD3A21C570",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "412981",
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
      "SegmentLength": "0178",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "",
      "EMVChipDataLength": "248",
      "EMVChipData": "01225F2A02084082025800950580000480009A032601209C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26081AF236CDE618353A9F2701809F3303E0F0C89F34035E03029F3501229F3602E4A59F37042D8668119F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

**What is wrong:** Step 1 **Standard Message Data Segment → SegmentLength**<br>• **Actual** = `101` ❌<br>• **Expected** = 119 ✅<br>• **Corrected value** = `119`<br>• **Note**: fields+separators=119; field data only=102<br><br>**Check by hand:** [TD-TC-041298.json](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/17Brs_14_Dec/star_signature_debit_signature_debit/test_data/TD-TC-041298.json>) → `/EMV Financial Transaction Request/Standard Message Data Segment/SegmentLength` → [PDF p.406](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=406>)

</td>
</tr>
</tbody>
</table>

---

## Defect 4: Transaction type not supported for Signature Debit card processing

<table>
<thead>
<tr>
<th align="left" valign="top">S.No</th>
<th align="left" valign="top">Test cases / test data included</th>
<th align="left" valign="top">Defect type</th>
<th align="left" valign="top">Description</th>
<th align="left" valign="top">Example test data</th>
</tr>
</thead>
<tbody>
<tr>
<td align="left" valign="top">

4

</td>
<td align="left" valign="top">

**Unique - star_signature_debit_signature_debit; 5 test cases (names in each BR sheet):**<br>**DEV status of these test cases:** `pending_sme` 5 · `requires_review` 5<br>• `star_signature_debit_signature_debit` - 5 TC / 0 TD: **TC-041375**..TC-041379 ([BR sheet](<star_signature_debit_signature_debit/Defect_Report.md>))

</td>
<td align="left" valign="top">

**Test design defect**<br>(Card program support)<br>`D-PRG-012` · High

</td>
<td align="left" valign="top">

**Test cases for Signature Debit card processing use only the transaction types 2026-5 lists as supported for it.**<br><br>**Why this is a defect:** 2026-5 lists the transaction types supported for Signature Debit card processing; the declared legs use a type outside that list.<br><br>**Effect:** The test case can never run as designed on the BUYPASS platform; its expected outcome cannot be verified.<br><br>**Fix:** Remove the test case or redesign it with a supported transaction type (or as a negative test that expects the decline).<br><br>**Review:** ❌ confirmed - Signature Debit test cases use Mail/Phone, Merchandise Return, Balance Inquiry and Account Verification, which 10.4.2 and 10.4.3 (p.108) do not support.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.108 (10-29)**, 10.4.2 Supported Transaction Types: "The following point-of-sale transactions are supported for Signature Debit card processing:" ✅ - [open PDF](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=108>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.108 (10-29)**, 10.4.3 Restrictions for Processing STAR Single and Dual Message: "Recharge, Activate, or Inquiry transactions are not supported" ✅ - [open PDF](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=108>)

</td>
<td align="left" valign="top">

**BR `star_signature_debit_signature_debit`**<br>**Worked example - TC-041375** (BR1_TS3_TC30) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 moto_purchase (Transaction Type 6, entry mode 90) → Financial Transaction Request<br>**Test case record (test_cases.jsonl → /tx_legs/0):**

```jsonc
{
  "step": 1,
  "category": "MOTO_PURCHASE",
  "category_label": "Mail/Phone Purchase",
  "role": "moto_purchase",
  "message": "Financial Transaction Request",
  "code": "6",  // ❌ ACTUAL "6" → ✅ EXPECTED: a transaction type supported for Signature Debit card processing  [D-PRG-012]
  "prompt_code": null,
  "entry_code": "90",
  "of": null,
  "links": null,
  "amount": null,
  "follow_on": false,
  "independent": false,
  "required_segments": [
    "100"
  ],
  "link_defs": [],
  "settings": {},
  "execution": [],
  "harness": null,
  "harness_directive": null,
  "generated_tables": {},
  "response_tables": [],
  "outcome_profile": null,
  "unmatched_reference": null,
  "requires_prior_outcome": null,
  "prior_outcome_basis": null,
  "subtype": null,
  "context": null,
  "element_parts": null,
  "expect": {
    "tier": "FLAG",
    "page": 39,
    "sme_blocked": true,
    "note": "outcome to confirm: the spec's support list omits this transaction - SME-blocked, no approval expected"
  }
}
```

<br>**Step 1 - moto_purchase - Financial Transaction Request** ([TD-TC-041375.json](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/17Brs_14_Dec/star_signature_debit_signature_debit/test_data/TD-TC-041375.json>))

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "083",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "6",
        "CardType": "020"
      },
      "AccountNumber": "9999997753982157",
      "CardDiscretionaryBlockData": "280410190233923",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "413751",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "026",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "901"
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

**What is wrong:** `/tx_legs/0/code`<br>• **Actual** = `6` ❌<br>• **Expected** = a transaction type supported for Signature Debit card processing ✅<br>• **Note**: step 1 (moto_purchase): Mail/Phone Purchase<br><br>**Check by hand:** [test_cases.jsonl](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/17Brs_14_Dec/star_signature_debit_signature_debit/test_cases/test_cases.jsonl>) → `/tx_legs/0/code` → [PDF p.108](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=108>)

</td>
</tr>
</tbody>
</table>

---

## Defect 5: Card Label is not a listed code of four characters

<table>
<thead>
<tr>
<th align="left" valign="top">S.No</th>
<th align="left" valign="top">Test cases / test data included</th>
<th align="left" valign="top">Defect type</th>
<th align="left" valign="top">Description</th>
<th align="left" valign="top">Example test data</th>
</tr>
</thead>
<tbody>
<tr>
<td align="left" valign="top">

5

</td>
<td align="left" valign="top">

**Unique - star_signature_debit_signature_debit; 21 test cases (names in each BR sheet):**<br>**DEV status of these test cases:** `pending_sme` 21 · `needs_client_input` 21 · `requires_review` 21<br>• `star_signature_debit_signature_debit` - 21 TC / 21 TD: **TC-041309**..TC-041310, TC-041338..TC-041339, TC-041368..TC-041369, TC-041400..TC-041401, TC-041427..TC-041428, TC-041454..TC-041455, TC-041482..TC-041483, TC-041501, TC-041518, TC-041533, TC-041547, TC-041561, TC-041575, TC-041589 ([BR sheet](<star_signature_debit_signature_debit/Defect_Report.md>))

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 105 Totals data)<br>`D-TOT-008` · High

</td>
<td align="left" valign="top">

**Each category total starts with a listed Card Label, left-aligned and space-filled to four characters.**<br><br>**Why this is a defect:** ATL105 2026-5 lists the Card Labels that identify the total buckets and defines Card Label as four alphanumeric characters, left-aligned and space-filled.<br><br>**Effect:** A wrong or mis-padded label shifts the category totals and the host cannot assign the totals to a bucket.<br><br>**Fix:** Use the listed Card Label of the bucket, padded with spaces on the right to four characters.<br><br>**Review:** ❌ confirmed - Card Label must be one of the Card Labels that identify the total buckets (p.237), four alphanumeric characters left-aligned and space-filled (Element 13, p.372); the DEV put a stand-in such as 5164, 9300 or 4506 (awaiting_client_value, marked CARD_LABEL_MISSING), which is not a listed label.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.372 (13-32)**, 13.2 Element 13 Card Label: "Fixed length of four alphanumeric characters; left-aligned and space-filled" ✅ - [open PDF](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=372>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.237 (12-20)**, 12.6 Totals Data Segment: "1. MasterCardÂ®/VisaÂ® (CC) 2. AmexÂ® (TE) 3. DiscoverÂ® Network, Diners ClubÂ®, JCBÂ® (DS) 4. Preauthorization (AO) 5. Debit (DB) 6. Fleet (FL) 7. Cash (CS) 8. Proprietary Card (PR) 9. Check (CK) 10. EBT Food Stamp (EF) 11. EBT Cash Benefit (EC) 12. Stored Value Card Activation/Deactivation (SV1) 13. Stored Value Card Purchase/Capture /Merchandise Return (SV2) 14. Stored Value Card Replacement (SV3) 15. Stored Value Card Recharge (SV4) 16. ECA/ TeleCheckÂ® service (ECA) 17. EBT version of WIC (EWIC) 18. EBT child care (EK)" ✅ - [open PDF](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=237>)

</td>
<td align="left" valign="top">

**BR `star_signature_debit_signature_debit`**<br>**Worked example - TC-041309** (BR1_TS1_TC25) · Positive · running_total<br>**Name:** *BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved*<br>**Test case design:** PURCHASE / EMV_CONTACT; step 1 purchase (Transaction Type 0, entry mode 05) → EMV Financial Transaction Request; step 2 reversal (Transaction Type 8, entry mode 05) → Financial Transaction Request; step 3 totals (Transaction Type None, entry mode None) → Totals Request<br>**Step 1 - purchase - EMV Financial Transaction Request** ([TD-TC-041309.step1.purchase.json](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/17Brs_14_Dec/star_signature_debit_signature_debit/test_data/TD-TC-041309.step1.purchase.json>))

```jsonc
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
      "AccountNumber": "9999995974913225",
      "CardDiscretionaryBlockData": "270320183092891",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "413091",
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
      "SegmentLength": "0178",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "",
      "EMVChipDataLength": "248",
      "EMVChipData": "01225F2A02084082025800950580000480009A032601039C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608AA5D79C0759589CF9F2701809F3303E0F0C89F34035E03029F3501229F3602949E9F37048C5C52429F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

<br>**Step 2 - reversal - Financial Transaction Request** ([TD-TC-041309.step2.reversal.json](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/17Brs_14_Dec/star_signature_debit_signature_debit/test_data/TD-TC-041309.step2.reversal.json>))

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "089",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "8",
        "CardType": "011"
      },
      "AccountNumber": "9999995974913225",
      "CardDiscretionaryBlockData": "270320183092891",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "413091",
      "ApprovalNumber": "EPDYUL",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "026",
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
        }
      ]
    }
  }
}
```

<br>**Step 3 - totals - Totals Request** ([TD-TC-041309.step3.totals.json](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/17Brs_14_Dec/star_signature_debit_signature_debit/test_data/TD-TC-041309.step3.totals.json>))

```jsonc
{
  "Totals Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "01",
    "Totals Data Segment": {
      "SegmentType": "105",
      "SegmentLength": "107",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": "990",
      "EmployeeNumber": "",
      "Password": "123456",
      "TotalsDate": "111111",
      "HardwareVersion": "SKR7F1P2",
      "SoftwareVersion": "175JOP6X",
      "FirmwareVersion": "DMOHSCIO",
      "SequenceNumber": "413092",
      "CurrencyCode": "840",
      "GrandTotal": "00000000",
      "CardLabel": "8818",  // ❌ ACTUAL "8818" → ✅ EXPECTED: one of CC/TE/DS/AO/DB/FL/CS/PR/CK/EF/EC/SV1/SV2/SV3/SV4/ECA/EWIC/EK, left-aligned, space-filled to 4  [D-TOT-008]
      "CardTypeTotalCount": "00001",
      "CardTypeTotalAmount": "00000000"
    }
  }
}
```

**What is wrong:** Step 3 **Totals Data Segment → CardLabel**<br>• **Actual** = `8818` ❌<br>• **Expected** = one of CC/TE/DS/AO/DB/FL/CS/PR/CK/EF/EC/SV1/SV2/SV3/SV4/ECA/EWIC/EK, left-aligned, space-filled to 4 ✅<br>• **Note**: category 1: '8818' is not a Card Label code<br><br>**Check by hand:** [TD-TC-041309.step3.totals.json](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/17Brs_14_Dec/star_signature_debit_signature_debit/test_data/TD-TC-041309.step3.totals.json>) → `/Totals Request/Totals Data Segment/CardLabel` → [PDF p.372](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=372>)

</td>
</tr>
</tbody>
</table>

---

## Defect 6: Fraud Enhanced Data (Table 039) is not a valid DDMMCCYY date

<table>
<thead>
<tr>
<th align="left" valign="top">S.No</th>
<th align="left" valign="top">Test cases / test data included</th>
<th align="left" valign="top">Defect type</th>
<th align="left" valign="top">Description</th>
<th align="left" valign="top">Example test data</th>
</tr>
</thead>
<tbody>
<tr>
<td align="left" valign="top">

6

</td>
<td align="left" valign="top">

**Unique - star_signature_debit_signature_debit; 7 test cases (names in each BR sheet):**<br>**DEV status of these test cases:** `pending_sme` 7 · `needs_client_input` 7 · `requires_review` 7<br>• `star_signature_debit_signature_debit` - 7 TC / 7 TD: **TC-041292**, TC-041322, TC-041351, TC-041386, TC-041413, TC-041440, TC-041467 ([BR sheet](<star_signature_debit_signature_debit/Defect_Report.md>))

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-034` · Medium

</td>
<td align="left" valign="top">

**Table 039 data must be 8 digits forming a real calendar date in DDMMCCYY order.**<br><br>**Why this is a defect:** Appendix I defines Fraud Enhanced Data as an 8-byte field holding the last registered user profile change date and states that it must be in DDMMCCYY format.<br><br>**Effect:** A value that is not a valid date cannot be used for fraud scoring, so the network may reject the field.<br><br>**Fix:** Send a real date in DDMMCCYY form (for example 15012025) and keep Variable Information Length 008.<br><br>**Review:** ❌ confirmed - Table 039 value is not a valid DDMMCCYY date (p.583).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.582 (I-33)**, Appendix I Variable Information Data Layouts - Fraud Enhanced Data (Table 039): "Fixed length of 8 bytes." ✅ - [open PDF](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=582>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.583 (I-34)**, Appendix I Variable Information Data Layouts - Fraud Enhanced Data (Table 039): "Last registered user profile change date. It must be in DDMMCCYY format." ✅ - [open PDF](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=583>)

</td>
<td align="left" valign="top">

**BR `star_signature_debit_signature_debit`**<br>**Worked example - TC-041292** (BR1_TS1_TC8) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Fraud Enhanced Data → approved*<br>**Test case design:** PURCHASE / EMV_CONTACT; step 1 purchase (Transaction Type 0, entry mode 05) → EMV Financial Transaction Request<br>**Step 1 - purchase - EMV Financial Transaction Request** ([TD-TC-041292.json](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/17Brs_14_Dec/star_signature_debit_signature_debit/test_data/TD-TC-041292.json>))

```jsonc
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
      "AccountNumber": "9999999084554986",
      "CardDiscretionaryBlockData": "310720104223712",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "412921",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "056",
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
        },
        {
          "VariableInformationIndicator": "039",
          "VariableInformationLength": "008",
          "VariableInformation": "26662749"  // ❌ ACTUAL "26662749" → ✅ EXPECTED: valid DDMMCCYY date  [D-VI-034]
        }
      ]
    },
    "EMV Request Data Segment": {
      "SegmentType": "130",
      "SegmentLength": "0178",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "",
      "EMVChipDataLength": "248",
      "EMVChipData": "01225F2A02084082025800950580000480009A032601199C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608DDF79F67366F27259F2701809F3303E0F0C89F34035E03029F3501229F3602BDA39F37044FC150449F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformation**<br>• **Actual** = `26662749` ❌<br>• **Expected** = valid DDMMCCYY date ✅<br>• **Note**: Table 039: '26662749' is not a valid DDMMCCYY date<br><br>**Check by hand:** [TD-TC-041292.json](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/17Brs_14_Dec/star_signature_debit_signature_debit/test_data/TD-TC-041292.json>) → `/EMV Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/3/VariableInformation` → [PDF p.582](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=582>)

</td>
</tr>
</tbody>
</table>

---

## Defect 7: Universal Unique Identifier (Table 029) sent on a transaction that never received one

<table>
<thead>
<tr>
<th align="left" valign="top">S.No</th>
<th align="left" valign="top">Test cases / test data included</th>
<th align="left" valign="top">Defect type</th>
<th align="left" valign="top">Description</th>
<th align="left" valign="top">Example test data</th>
</tr>
</thead>
<tbody>
<tr>
<td align="left" valign="top">

7

</td>
<td align="left" valign="top">

**Unique - star_signature_debit_signature_debit; 7 test cases (names in each BR sheet):**<br>**DEV status of these test cases:** `pending_sme` 7 · `needs_client_input` 3 · `requires_review` 7<br>• `star_signature_debit_signature_debit` - 7 TC / 7 TD: **TC-041314**, TC-041343, TC-041373, TC-041405, TC-041432, TC-041459, TC-041487 ([BR sheet](<star_signature_debit_signature_debit/Defect_Report.md>))

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-054` · Medium

</td>
<td align="left" valign="top">

**Table 029 carries the UUID the host returned for the original transaction; it is sent only on subsequent transactions of such an original.**<br><br>**Why this is a defect:** 2026-5 allows Table 029 if, and only if, the original received a UUID, which the host returns only when the merchant sent Table 028 = Y.<br><br>**Effect:** The request quotes a UUID the host never issued (the same value in every BR), so the host cannot match it.<br><br>**Fix:** Remove Table 029 from initial requests; on a follow-up, send it only as a runtime link to the UUID returned for an original that sent Table 028 = Y.<br><br>**Review:** ❌ confirmed - Table 029 carries one constant UUID on initial transactions although p.567 allows it only on subsequent transactions whose original received a UUID (requested with Table 028 = Y).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.567 (I-18)**, Appendix I Universal Unique Identifier (Table 029): "This table must be sent on subsequent transactions if, and only if, the original transaction received a UUID in Segment 112, Table 027." ✅ - [open PDF](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=567>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.567 (I-18)**, Appendix I Use Unique ID (Table 028): "The Universal Unique Identifier is returned in the response if a merchant sends the Use Unique Identifier with value ‘Y’." ✅ - [open PDF](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=567>)

</td>
<td align="left" valign="top">

**BR `star_signature_debit_signature_debit`**<br>**Worked example - TC-041314** (BR1_TS1_TC29) · Positive · response_check<br>**Name:** *BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Universal Unique Identifier, response table checked → approved*<br>**Test case design:** PURCHASE / EMV_CONTACT; step 1 purchase (Transaction Type 0, entry mode 05) → EMV Financial Transaction Request<br>**Step 1 - purchase - EMV Financial Transaction Request** ([TD-TC-041314.json](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/17Brs_14_Dec/star_signature_debit_signature_debit/test_data/TD-TC-041314.json>))

```jsonc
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
      "AccountNumber": "9999999084554986",
      "CardDiscretionaryBlockData": "310720104223712",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "413141",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "089",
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
        },
        {
          "VariableInformationIndicator": "029",
          "VariableInformationLength": "041",
          "VariableInformation": "51TRQLSPF7KFX8TM9RTT5WJ2XSMRIT3ASMKCRB0OG"  // ❌ ACTUAL "51TRQLSPF7KFX8TM9RTT5WJ2XSMRIT3ASMKCRB0OG" → ✅ EXPECTED: no Table 029 - only on a subsequent transaction whose original received a UUID (requested with Table 028 = Y)  [D-VI-054]
        }
      ]
    },
    "EMV Request Data Segment": {
      "SegmentType": "130",
      "SegmentLength": "0178",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "",
      "EMVChipDataLength": "248",
      "EMVChipData": "01225F2A02084082025800950580000480009A032601089C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608DC37FFF3B771AF169F2701809F3303E0F0C89F34035E03029F3501229F3602DC639F3704C8F30DA19F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformation**<br>• **Actual** = `51TRQLSPF7KFX8TM9RTT5WJ2XSMRIT3ASMKCRB0OG` ❌<br>• **Expected** = no Table 029 - only on a subsequent transaction whose original received a UUID (requested with Table 028 = Y) ✅<br>• **Note**: step 1: no earlier step requested a UUID with Table 028<br><br>**Check by hand:** [TD-TC-041314.json](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/17Brs_14_Dec/star_signature_debit_signature_debit/test_data/TD-TC-041314.json>) → `/EMV Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/3/VariableInformation` → [PDF p.567](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=567>)

</td>
</tr>
</tbody>
</table>

---

## Defect 8: Time-out reversal does not carry the terminal local date and time

<table>
<thead>
<tr>
<th align="left" valign="top">S.No</th>
<th align="left" valign="top">Test cases / test data included</th>
<th align="left" valign="top">Defect type</th>
<th align="left" valign="top">Description</th>
<th align="left" valign="top">Example test data</th>
</tr>
</thead>
<tbody>
<tr>
<td align="left" valign="top">

8

</td>
<td align="left" valign="top">

**Unique - star_signature_debit_signature_debit; 42 test cases (names in each BR sheet):**<br>**DEV status of these test cases:** `pending_sme` 42 · `needs_client_input` 22 · `requires_review` 42<br>• `star_signature_debit_signature_debit` - 42 TC / 56 TD: **TC-041302**, TC-041304, TC-041306..TC-041308, TC-041331, TC-041333, TC-041335..TC-041337, TC-041361, TC-041363, TC-041365..TC-041367, TC-041393, TC-041395, TC-041397..TC-041399, TC-041420, TC-041422, TC-041424..TC-041426, TC-041447, TC-041449, TC-041451..TC-041453, TC-041475, TC-041477, TC-041479..TC-041481, TC-041494, TC-041511, TC-041528, TC-041542, TC-041556, TC-041570, TC-041584 ([BR sheet](<star_signature_debit_signature_debit/Defect_Report.md>))

</td>
<td align="left" valign="top">

**Test data defect**<br>(Follow-on / lifecycle step)<br>`D-LIF-016` · Low

</td>
<td align="left" valign="top">

**A time-out reversal should carry the terminal Local Date and Local Time.**<br><br>**Why this is a defect:** ATL105 2026-5 Element 49 says merchants should also send terminal local date and time for Time-out Reversal transactions.<br><br>**Effect:** The host cannot pass the reversal's local date and time to the card association.<br><br>**Fix:** Populate Local Date and Local Time (MMDDYYHHMM) on the time-out reversal step.<br><br>**Review:** ❌ confirmed - The Signature Debit time-out reversal leaves Local Date and Local Time empty; Element 49 (p.388) says merchants should also send the terminal local date and time for Time out Reversal transactions, as BUYPASS otherwise cannot send it to the associations, and 10.4.2 (p.108) lists the Time-out Reversal as a supported Signature Debit transaction.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.388 (13-48)**, 13.2 Element 49 Local Date and Local Time: "The local date and local time is only sent in a POS and CAT Capture transaction. Merchant should also send terminal local date and time for Debit Cancellation and Time out Reversal transactions." ✅ - [open PDF](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=388>)

</td>
<td align="left" valign="top">

**BR `star_signature_debit_signature_debit`**<br>**Worked example - TC-041302** (BR1_TS1_TC18) · Positive · valid_flow<br>**Name:** *BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow]*<br>**Test case design:** PURCHASE / EMV_CONTACT; step 1 purchase (Transaction Type 0, entry mode 05) → EMV Financial Transaction Request; step 2 timeout_reversal (Transaction Type Z, entry mode 05) → Financial Transaction Request<br>**Step 1 - purchase - EMV Financial Transaction Request** ([TD-TC-041302.step1.purchase.json](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/17Brs_14_Dec/star_signature_debit_signature_debit/test_data/TD-TC-041302.step1.purchase.json>))

```jsonc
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
      "AccountNumber": "9999995588510888",
      "CardDiscretionaryBlockData": "290820165875737",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "413021",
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
      "SegmentLength": "0178",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "",
      "EMVChipDataLength": "248",
      "EMVChipData": "01225F2A02084082025800950580000480009A032601069C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608955F65E419ABE8839F2701809F3303E0F0C89F34035E03029F3501229F360229BA9F3704BD7E79619F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

<br>**Step 2 - timeout_reversal - Financial Transaction Request** ([TD-TC-041302.step2.timeout-reversal.json](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/17Brs_14_Dec/star_signature_debit_signature_debit/test_data/TD-TC-041302.step2.timeout-reversal.json>))

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "083",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "Z",
        "CardType": "011"
      },
      "AccountNumber": "9999995588510888",
      "CardDiscretionaryBlockData": "290820165875737",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "413021",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",  // ❌ ACTUAL "" → ✅ EXPECTED: the terminal local date and time (MMDDYYHHMM)  [D-LIF-016]
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "026",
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
        }
      ]
    }
  }
}
```

**What is wrong:** Step 2 **Standard Message Data Segment → LocalDateandLocalTime**<br>• **Actual** = `(empty)` ❌<br>• **Expected** = the terminal local date and time (MMDDYYHHMM) ✅<br>• **Note**: time-out reversal at step 2<br><br>**Check by hand:** [TD-TC-041302.step2.timeout-reversal.json](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/17Brs_14_Dec/star_signature_debit_signature_debit/test_data/TD-TC-041302.step2.timeout-reversal.json>) → `/Financial Transaction Request/Standard Message Data Segment/LocalDateandLocalTime` → [PDF p.388](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=388>)

</td>
</tr>
</tbody>
</table>

Generated by atl105-request-validation 0.1.0 · 2026-12-15 14:35 UTC
