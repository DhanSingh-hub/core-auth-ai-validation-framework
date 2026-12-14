# 17Brs_14_Dec - interlink_pinless_debit (BR12 BUYPASS ATL105 Interlink PINless POS Debit): Defect Sheet - confirmed request-level defects (Spec BUYPASS_Platform_ATL105_Message 2026-5)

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

[17Brs_14_Dec/interlink_pinless_debit](<../../../17Brs_14_Dec/interlink_pinless_debit>) - BR `interlink_pinless_debit` (BR12 BUYPASS ATL105 Interlink PINless POS Debit, build `pinless-cardtype-fix-10b8b55f17`), validated only from this run's own files

</td>
</tr>
<tr>
<td align="left" valign="top">

Test cases / test data

</td>
<td align="left" valign="top">

121 TCs (107 positive / 14 negative; 41 multi-step) · 177 test data files · 75 scenarios · 1 BR

</td>
</tr>
<tr>
<td align="left" valign="top">

DEV status of the test cases

</td>
<td align="left" valign="top">

Every test case was validated, whatever its DEV status. **status:** `pending_sme` 121; **status_reasons:** `pending_sme` 121 · `needs_client_input` 96 · `requires_review` 115 (of 121 test cases). A DEV status is not itself reported as a defect; the defects in this sheet are in 81 of these test cases (status_reasons: `pending_sme` 81 · `needs_client_input` 61 · `requires_review` 75).

</td>
</tr>
<tr>
<td align="left" valign="top">

Specification

</td>
<td align="left" valign="top">

**Spec BUYPASS_Platform_ATL105_Message** - BUYPASS Platform ATL105 Message Format Specifications **2026-5** (November 06, 2026; SHA-256 `660DB85A28B4DE4CC7FFF9288A1E1D45BA7D26967BD436C5D713252535CCD43F`); every quoted sentence below was found word for word on the cited PDF page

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

Rules on 100%: 177/177 test data files and 121/121 test cases evaluated by 142 rules; AI review: 12/12 failure patterns reviewed

</td>
</tr>
<tr>
<td align="left" valign="top">

Result

</td>
<td align="left" valign="top">

**7 defects** (5 test data · 2 test design · 0 BR / scenario) in 81 test cases and 100 test data files; High 3 · Medium 2 · Low 2. The `D-` numbers are the same in the consolidated sheet, where a defect found in several BRs is listed once

</td>
</tr>
<tr>
<td align="left" valign="top">

Signs used in the examples

</td>
<td align="left" valign="top">

❌ = the actual value in the test data that breaks the rule · ✅ = the value ATL105 2026-5 requires (written as a comment on the same line) · 🎯 = declared negative-test target (never reported) · bold TC = the worked example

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
<th align="left" valign="top">Test cases</th>
<th align="left" valign="top">Test data files</th>
</tr>
</thead>
<tbody>
<tr><td>1</td><td><code>D-EMV-003</code> EMV Chip Data Length must equal the byte length of EMV Chip Data</td><td>Test data defect</td><td>High</td><td>55</td><td>59</td></tr>
<tr><td>2</td><td><code>D-EMV-008</code> EMV Chip Data must include tag 9F06 (AID) or tag 84</td><td>Test data defect</td><td>High</td><td>55</td><td>59</td></tr>
<tr><td>3</td><td><code>D-PRG-010</code> Transaction type not supported for PINless POS Debit card processing</td><td>Test design defect</td><td>High</td><td>4</td><td>0</td></tr>
<tr><td>4</td><td><code>D-VI-034</code> Fraud Enhanced Data (Table 039) is not a valid DDMMCCYY date</td><td>Test data defect</td><td>Medium</td><td>5</td><td>5</td></tr>
<tr><td>5</td><td><code>D-VI-054</code> Universal Unique Identifier (Table 029) sent on a transaction that never received one</td><td>Test data defect</td><td>Medium</td><td>5</td><td>5</td></tr>
<tr><td>6</td><td><code>D-LIF-016</code> Time-out reversal does not carry the terminal local date and time</td><td>Test data defect</td><td>Low</td><td>25</td><td>35</td></tr>
<tr><td>7</td><td><code>D-DSN-002</code> Step message label does not match the transaction actually sent</td><td>Test design defect</td><td>Low</td><td>1</td><td>0</td></tr>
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

**55 test cases · 59 test data files** (48 positive / 7 negative)<br>**DEV status of these test cases:** `pending_sme` 55 · `needs_client_input` 55 · `requires_review` 49<br>**Example:** **TC-052438**<br>**Test case IDs:** TC-052438..TC-052458, TC-052460..TC-052481, TC-052483..TC-052484, TC-052559..TC-052560, TC-052562..TC-052563, TC-052575..TC-052578, TC-052580..TC-052581<br>

<details><summary>All 55 test cases (ID - name)</summary>

• **TC-052438** (BR12_TS1_TC4) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved (to confirm)<br>• TC-052439 (BR12_TS1_TC5) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved<br>• TC-052440 (BR12_TS1_TC6) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Currency Code Information → approved<br>• TC-052441 (BR12_TS1_TC7) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-052442 (BR12_TS1_TC8) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Customer Name → approved<br>• TC-052443 (BR12_TS1_TC9) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Terminal Capability Codes → approved<br>• TC-052444 (BR12_TS1_TC10) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-052445 (BR12_TS1_TC11) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Cardholder Language → approved<br>• TC-052446 (BR12_TS1_TC12) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture via the alternate path for Clerk ID → approved<br>• TC-052447 (BR12_TS1_TC13) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture via the alternate path for Sub Table ID "18" → approved<br>• TC-052448 (BR12_TS1_TC14) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture via the alternate path for Moneris Day End Bath Close Segment Format (Request) → approved<br>• TC-052449 (BR12_TS1_TC15) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (final-amount transaction with the table sent) → issuer_decides<br>• TC-052450 (BR12_TS1_TC16) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved<br>• TC-052451 (BR12_TS1_TC17) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow]<br>• TC-052452 (BR12_TS1_TC18) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-052453 (BR12_TS1_TC19) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-052454 (BR12_TS1_TC20) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-052455 (BR12_TS1_TC21) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery]<br>• TC-052456 (BR12_TS1_TC22) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-052457 (BR12_TS1_TC23) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-052458 (BR12_TS1_TC24) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (EMV Response Data Segment returned) → approved<br>• TC-052460 (BR12_TS1_TC25) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-052461 (BR12_TS1_TC26) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-052462 (BR12_TS2_TC3) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture → approved (to confirm)<br>• TC-052463 (BR12_TS2_TC4) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved<br>• TC-052464 (BR12_TS2_TC5) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Currency Code Information → approved<br>• TC-052465 (BR12_TS2_TC6) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-052466 (BR12_TS2_TC7) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Customer Name → approved<br>• TC-052467 (BR12_TS2_TC8) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Point-of-Service Terminal Capability Codes → approved<br>• TC-052468 (BR12_TS2_TC9) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-052469 (BR12_TS2_TC10) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Cardholder Language → approved<br>• TC-052470 (BR12_TS2_TC11) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture via the alternate path for Clerk ID → approved<br>• TC-052471 (BR12_TS2_TC12) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture via the alternate path for Sub Table ID "18" → approved<br>• TC-052472 (BR12_TS2_TC13) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture via the alternate path for Moneris Day End Bath Close Segment Format (Request) → approved<br>• TC-052473 (BR12_TS2_TC14) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved<br>• TC-052474 (BR12_TS2_TC15) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow]<br>• TC-052475 (BR12_TS2_TC16) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-052476 (BR12_TS2_TC17) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-052477 (BR12_TS2_TC18) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-052478 (BR12_TS2_TC19) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery]<br>• TC-052479 (BR12_TS2_TC20) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-052480 (BR12_TS2_TC21) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-052481 (BR12_TS2_TC22) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (EMV Response Data Segment returned) → approved<br>• TC-052483 (BR12_TS2_TC23) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-052484 (BR12_TS2_TC24) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-052559 (BR12_TS6_TC1) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return → approved (to confirm)<br>• TC-052560 (BR12_TS6_TC2) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-052562 (BR12_TS7_TC3) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return → approved (to confirm)<br>• TC-052563 (BR12_TS7_TC4) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-052575 (BR12_TS7_TC2) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return Prompt Code one byte over its documented maximum length (4) → declined<br>• TC-052576 (BR12_TS2_TC2) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture Required field Terminal Identifier sent empty → declined<br>• TC-052577 (BR12_TS1_TC1) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture Terminal Identifier one byte over its documented maximum length (22) → declined<br>• TC-052578 (BR12_TS7_TC1) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return Required field Terminal Identifier omitted → declined<br>• TC-052580 (BR12_TS1_TC2) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture Approval Number contains a character outside its character type (AN) → declined<br>• TC-052581 (BR12_TS2_TC1) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture Local Date and Local Time one byte over its documented maximum length (10) → declined

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 130 EMV data)<br>`D-EMV-003` · High

</td>
<td align="left" valign="top">

**EMV Chip Data Length is three digits and equals the number of bytes in EMV Chip Data, including its 2-byte table length. In the JSON hex rendering that is the number of hex characters divided by two.**<br><br>**Why this is a defect:** 2026-5 defines EMV Chip Data Length as the length of the following field, EMV Chip Data, which holds at most 999 bytes and is binary after its table length; each byte appears as two hex characters in the JSON.<br><br>**Effect:** The host reads as many bytes as the length announces. A length counting hex characters makes it read past the chip data into the next fields, so the EMV request cannot be parsed.<br><br>**Fix:** Set EMV Chip Data Length to the byte count of EMV Chip Data (hex characters divided by two) as three digits.<br><br>**Review:** ❌ confirmed - EMV Chip Data Length carries the hex character count instead of the byte length of the binary chip data (Elements 189/190, pp.477-478).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.477 (13-137)**, 13.2 Element 189 EMV Chip Data Length: "Identifies the length of the following field, EMV Chip Data, in an EMV transaction request and response." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=477>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.477 (13-137)**, 13.2 Element 189 EMV Chip Data Length: "Number: 189 Name: EMV Chip Data Length Character Type: N Maximum Length: 3 bytes Representation: Fixed length of three digits" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=477>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.478 (13-138)**, 13.2 Element 190 EMV Chip Data: "Character Type: ANSB Maximum Length: 999 bytes Representation: Variable length of 999 characters, preceded by three digit length indicator All fields after the table length are in binary format." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=478>)

</td>
<td align="left" valign="top">

**Worked example - TC-052438** (BR12_TS1_TC4) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / EMV_CONTACT; step 1 purchase (Transaction Type 0, entry mode 05) → EMV Financial Transaction Request<br>**Step 1 - purchase - EMV Financial Transaction Request** ([TD-TC-052438.json](<../../../17Brs_14_Dec/interlink_pinless_debit/test_data/TD-TC-052438.json>))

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
        "CardType": "011"
      },
      "AccountNumber": "9999993596700625",
      "CardDiscretionaryBlockData": "281020192367155",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "524381",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "049",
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
          "VariableInformationIndicator": "021",
          "VariableInformationLength": "001",
          "VariableInformation": "1"
        }
      ]
    },
    "EMV Request Data Segment": {
      "SegmentType": "130",
      "SegmentLength": "0178",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "",
      "EMVChipDataLength": "248",  // ❌ ACTUAL "248" → ✅ EXPECTED: 124  [D-EMV-003]
      "EMVChipData": "01225F2A02084082025800950580000480009A032601279C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608BAFB44B54A7B79F99F2701809F3303E0F0C89F34035E03029F3501229F3602DF199F370475A0873B9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

**What is wrong:** Step 1 **EMV Request Data Segment → EMVChipDataLength**<br>• **Actual** = `248` ❌<br>• **Expected** = 124 ✅<br>• **Corrected value** = `124`<br>• **Note**: EMV Chip Data has 248 hex characters = 124 bytes<br><br>**Check by hand:** [TD-TC-052438.json](<../../../17Brs_14_Dec/interlink_pinless_debit/test_data/TD-TC-052438.json>) → `/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipDataLength` → [PDF p.477](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=477>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 59 occurrences of D-EMV-003 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipDataLength</code></td><td><code>248</code></td><td>124</td><td>59</td><td>TC-052438, TC-052439, TC-052440, TC-052441, TC-052442, TC-052443, TC-052444, TC-052445, TC-052446, TC-052447, TC-052448, TC-052449, TC-052450, TC-052451, TC-052452, TC-052453, TC-052453 (step 2), TC-052454, TC-052454 (step 3), TC-052455, TC-052456, TC-052457, TC-052458, TC-052460, TC-052461, TC-052462, TC-052463, TC-052464, TC-052465, TC-052466, TC-052467, TC-052468, TC-052469, TC-052470, TC-052471, TC-052472, TC-052473, TC-052474, TC-052475, TC-052476, TC-052476 (step 2), TC-052477, TC-052477 (step 3), TC-052478, TC-052479, TC-052480, TC-052481, TC-052483, TC-052484, TC-052559, TC-052560, TC-052562, TC-052563, TC-052575, TC-052576, TC-052577, TC-052578, TC-052580, TC-052581</td></tr></tbody></table>

</details>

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

**55 test cases · 59 test data files** (48 positive / 7 negative)<br>**DEV status of these test cases:** `pending_sme` 55 · `needs_client_input` 55 · `requires_review` 49<br>**Example:** **TC-052438**<br>**Test case IDs:** TC-052438..TC-052458, TC-052460..TC-052481, TC-052483..TC-052484, TC-052559..TC-052560, TC-052562..TC-052563, TC-052575..TC-052578, TC-052580..TC-052581<br>

<details><summary>All 55 test cases (ID - name)</summary>

• **TC-052438** (BR12_TS1_TC4) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved (to confirm)<br>• TC-052439 (BR12_TS1_TC5) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved<br>• TC-052440 (BR12_TS1_TC6) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Currency Code Information → approved<br>• TC-052441 (BR12_TS1_TC7) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-052442 (BR12_TS1_TC8) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Customer Name → approved<br>• TC-052443 (BR12_TS1_TC9) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Terminal Capability Codes → approved<br>• TC-052444 (BR12_TS1_TC10) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-052445 (BR12_TS1_TC11) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Cardholder Language → approved<br>• TC-052446 (BR12_TS1_TC12) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture via the alternate path for Clerk ID → approved<br>• TC-052447 (BR12_TS1_TC13) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture via the alternate path for Sub Table ID "18" → approved<br>• TC-052448 (BR12_TS1_TC14) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture via the alternate path for Moneris Day End Bath Close Segment Format (Request) → approved<br>• TC-052449 (BR12_TS1_TC15) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (final-amount transaction with the table sent) → issuer_decides<br>• TC-052450 (BR12_TS1_TC16) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved<br>• TC-052451 (BR12_TS1_TC17) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow]<br>• TC-052452 (BR12_TS1_TC18) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-052453 (BR12_TS1_TC19) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-052454 (BR12_TS1_TC20) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-052455 (BR12_TS1_TC21) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery]<br>• TC-052456 (BR12_TS1_TC22) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-052457 (BR12_TS1_TC23) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-052458 (BR12_TS1_TC24) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (EMV Response Data Segment returned) → approved<br>• TC-052460 (BR12_TS1_TC25) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-052461 (BR12_TS1_TC26) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-052462 (BR12_TS2_TC3) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture → approved (to confirm)<br>• TC-052463 (BR12_TS2_TC4) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved<br>• TC-052464 (BR12_TS2_TC5) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Currency Code Information → approved<br>• TC-052465 (BR12_TS2_TC6) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-052466 (BR12_TS2_TC7) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Customer Name → approved<br>• TC-052467 (BR12_TS2_TC8) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Point-of-Service Terminal Capability Codes → approved<br>• TC-052468 (BR12_TS2_TC9) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-052469 (BR12_TS2_TC10) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Cardholder Language → approved<br>• TC-052470 (BR12_TS2_TC11) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture via the alternate path for Clerk ID → approved<br>• TC-052471 (BR12_TS2_TC12) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture via the alternate path for Sub Table ID "18" → approved<br>• TC-052472 (BR12_TS2_TC13) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture via the alternate path for Moneris Day End Bath Close Segment Format (Request) → approved<br>• TC-052473 (BR12_TS2_TC14) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved<br>• TC-052474 (BR12_TS2_TC15) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow]<br>• TC-052475 (BR12_TS2_TC16) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-052476 (BR12_TS2_TC17) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-052477 (BR12_TS2_TC18) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-052478 (BR12_TS2_TC19) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery]<br>• TC-052479 (BR12_TS2_TC20) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-052480 (BR12_TS2_TC21) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-052481 (BR12_TS2_TC22) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (EMV Response Data Segment returned) → approved<br>• TC-052483 (BR12_TS2_TC23) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-052484 (BR12_TS2_TC24) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-052559 (BR12_TS6_TC1) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return → approved (to confirm)<br>• TC-052560 (BR12_TS6_TC2) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-052562 (BR12_TS7_TC3) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return → approved (to confirm)<br>• TC-052563 (BR12_TS7_TC4) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-052575 (BR12_TS7_TC2) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return Prompt Code one byte over its documented maximum length (4) → declined<br>• TC-052576 (BR12_TS2_TC2) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture Required field Terminal Identifier sent empty → declined<br>• TC-052577 (BR12_TS1_TC1) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture Terminal Identifier one byte over its documented maximum length (22) → declined<br>• TC-052578 (BR12_TS7_TC1) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return Required field Terminal Identifier omitted → declined<br>• TC-052580 (BR12_TS1_TC2) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture Approval Number contains a character outside its character type (AN) → declined<br>• TC-052581 (BR12_TS2_TC1) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture Local Date and Local Time one byte over its documented maximum length (10) → declined

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 130 EMV data)<br>`D-EMV-008` · High

</td>
<td align="left" valign="top">

**The TLV items in EMV Chip Data include the Application Identifier (tag 9F06) or the Dedicated File Name (tag 84).**<br><br>**Why this is a defect:** 2026-5 states that, for the EMV transaction to be processed properly, the AID TLV (tag 9F06) or the Dedicated File Name (tag 84) must be included in EMV Chip Data.<br><br>**Effect:** Without an application identifier the host cannot process the EMV transaction properly, so the intended chip flow is not exercised.<br><br>**Fix:** Add a 9F06 or 84 TLV item for the card application to EMV Chip Data and update the lengths.<br><br>**Review:** ❌ confirmed - The PINless EMV request's EMV Chip Data has neither tag 9F06 nor tag 84; Element 190 (p.478) requires one of them for the EMV transaction to be processed properly, and 10.3.1 (p.106) makes POS PINless EMV transactions eligible only with the US Common Debit AID.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.478 (13-138)**, 13.2 Element 190 EMV Chip Data: "Note: For the EMV transaction to be processed properly, the Application ID (AID) TLV (tag 9F06) or Dedicated File Name (tag 84) must be included in Data Element No. 190 (EMV Chip Data)." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=478>)

</td>
<td align="left" valign="top">

**Worked example - TC-052438** (BR12_TS1_TC4) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / EMV_CONTACT; step 1 purchase (Transaction Type 0, entry mode 05) → EMV Financial Transaction Request<br>**Step 1 - purchase - EMV Financial Transaction Request** ([TD-TC-052438.json](<../../../17Brs_14_Dec/interlink_pinless_debit/test_data/TD-TC-052438.json>))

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
        "CardType": "011"
      },
      "AccountNumber": "9999993596700625",
      "CardDiscretionaryBlockData": "281020192367155",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "524381",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "049",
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
          "VariableInformationIndicator": "021",
          "VariableInformationLength": "001",
          "VariableInformation": "1"
        }
      ]
    },
    "EMV Request Data Segment": {
      "SegmentType": "130",
      "SegmentLength": "0178",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "",
      "EMVChipDataLength": "248",
      "EMVChipData": "01225F2A02084082025800950580000480009A032601279C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608BAFB44B54A7B79F99F2701809F3303E0F0C89F34035E03029F3501229F3602DF199F370475A0873B9F41030128509F530152",  // ❌ ACTUAL "01225F2A02084082025800950580000480009A032601279C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608BAFB44B54A7B79F99F2701809F3303E0F0C89F34035E03029F3501229F3602DF199F370475A0873B9F41030128509F530152" → ✅ EXPECTED: tag 9F06 or 84 present  [D-EMV-008]
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

**What is wrong:** Step 1 **EMV Request Data Segment → EMVChipData**<br>• **Actual** = `01225F2A02084082025800950580000480009A032601279C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608BAFB44B54A7B79F99F2701809F3303E0F0C89F34035E03029F3501229F3602DF199F370475A0873B9F41030128509F530152` ❌<br>• **Expected** = tag 9F06 or 84 present ✅<br>• **Note**: tags present: 5F2A,82,95,9A,9C,9F02,9F03,9F10,9F1A,9F1E,9F26,9F27,9F33,9F34,9F35,9F36,9F37,9F41,9F53<br><br>**Check by hand:** [TD-TC-052438.json](<../../../17Brs_14_Dec/interlink_pinless_debit/test_data/TD-TC-052438.json>) → `/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData` → [PDF p.478](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=478>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 59 occurrences of D-EMV-008 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601019C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260861A7ED5CB7E189D79F2701809F3303E0F0C89F34035E03029F3501229F3602625A9F3704F298EEF99F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-052458</td></tr><tr><td>2</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601029C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608258D21E6DF7CA11E9F2701809F3303E0F0C89F34035E03029F3501229F36026FEF9F3704BDFF62E79F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-052467</td></tr><tr><td>3</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601029C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26085D1A71670E703EF79F2701809F3303E0F0C89F34035E03029F3501229F3602630F9F37040C1272489F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-052444</td></tr><tr><td>4</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601029C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608D40537CEC951268F9F2701809F3303E0F0C89F34035E03029F3501229F3602F4BE9F370430E64E069F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-052451</td></tr><tr><td>5</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601029C01209F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608DE613F2FD0F996B49F2701809F3303E0F0C89F34035E03029F3501229F3602C6399F3704F44F855D9F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-052563</td></tr><tr><td>6</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601039C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26085C5DAF37B3AA2B219F2701809F3303E0F0C89F34035E03029F3501229F36024EE69F37049358B4559F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-052443</td></tr><tr><td>7</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601039C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26086EE7F040100EDF589F2701809F3303E0F0C89F34035E03029F3501229F3602C4BE9F3704B16DDCBE9F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-052446</td></tr><tr><td>8</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601049C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260804EA53EDABC0A4519F2701809F3303E0F0C89F34035E03029F3501229F36020CAA9F3704F1DD5E6F9F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-052576</td></tr><tr><td>9</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601049C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26080B4C21BEE3453DE19F2701809F3303E0F0C89F34035E03029F3501229F3602E2239F3704A54D9BD69F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-052471</td></tr><tr><td>10</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601049C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26084CCFF4A0EE4AFEA59F2701809F3303E0F0C89F34035E03029F3501229F360215649F3704B103A82C9F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-052480</td></tr><tr><td>11</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601049C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26088EB07D897B416C439F2701809F3303E0F0C89F34035E03029F3501229F3602A6E09F3704C541ACEF9F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-052464</td></tr><tr><td>12</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601059C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608656E133D79A5C74D9F2701809F3303E0F0C89F34035E03029F3501229F36026DAB9F3704860F40DC9F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-052578</td></tr><tr><td>13</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601069C01009F02060000000007509F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260838F3E39CD9B1EE869F2701809F3303E0F0C89F34035E03029F3501229F360233219F370406C96B449F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-052453 (step 2)</td></tr><tr><td>14</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601069C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260814938FA0ACD5E11D9F2701809F3303E0F0C89F34035E03029F3501229F3602B68F9F3704B26AA5759F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-052466</td></tr><tr><td>15</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601069C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26085509B404D5B320C99F2701809F3303E0F0C89F34035E03029F3501229F3602A60A9F37048033768B9F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-052472</td></tr><tr><td>16</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601079C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608BDACD652BDDFE44C9F2701809F3303E0F0C89F34035E03029F3501229F3602D68F9F3704F0B32BAA9F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-052484</td></tr><tr><td>17</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601089C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26084BE646F2F1DD96F59F2701809F3303E0F0C89F34035E03029F3501229F3602B04A9F37045EA53ACE9F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-052473</td></tr><tr><td>18</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601089C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608F1DDAEA7EEF557C49F2701809F3303E0F0C89F34035E03029F3501229F360251D29F3704A83C2BFC9F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-052453</td></tr><tr><td>19</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601099C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608ECF5475B6DA8AF2F9F2701809F3303E0F0C89F34035E03029F3501229F36023DF89F370457EDC2739F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-052462</td></tr><tr><td>20</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601109C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260894C4DDD51A2278299F2701809F3303E0F0C89F34035E03029F3501229F36025C309F3704C4D429889F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-052454</td></tr><tr><td>21</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601109C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608F3F99C31F6C52D539F2701809F3303E0F0C89F34035E03029F3501229F36023EE19F3704DE706D4B9F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-052474</td></tr><tr><td>22</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601109C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608FA758FABE78168539F2701809F3303E0F0C89F34035E03029F3501229F36029AC89F3704546E414E9F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-052479</td></tr><tr><td>23</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601129C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608817E4B3DC495A2609F2701809F3303E0F0C89F34035E03029F3501229F3602FD329F37040497BE8B9F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-052441</td></tr><tr><td>24</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601129C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608E9B6EAB3D58E87059F2701809F3303E0F0C89F34035E03029F3501229F3602F62D9F37049FC4BE609F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-052468</td></tr><tr><td>25</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601129C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608F461753C9CFAD93A9F2701809F3303E0F0C89F34035E03029F3501229F3602479F9F3704F40963E89F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-052470</td></tr><tr><td>26</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601139C01009F02060000000007509F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608D61E27FFE0DA68D59F2701809F3303E0F0C89F34035E03029F3501229F36026B5D9F3704593074659F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-052476 (step 2)</td></tr><tr><td>27</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601139C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608805D4C11CDFE99899F2701809F3303E0F0C89F34035E03029F3501229F3602A0539F370482420B769F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-052581</td></tr><tr><td>28</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601139C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26089DB95695019A88849F2701809F3303E0F0C89F34035E03029F3501229F3602764C9F37040CE08CDB9F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-052442</td></tr><tr><td>29</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601139C01209F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608A4DA6D2FB03185049F2701809F3303E0F0C89F34035E03029F3501229F36020FED9F370472A7B08D9F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-052560</td></tr><tr><td>30</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601149C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26087F6F5F83FBF0F07B9F2701809F3303E0F0C89F34035E03029F3501229F36020B7A9F370464157D0D9F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-052447</td></tr><tr><td>31</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601159C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26081A0B8CADF2C847D29F2701809F3303E0F0C89F34035E03029F3501229F36024BFE9F3704510AB3489F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-052449</td></tr><tr><td>32</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601159C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608BE2CFB192DA9E2A09F2701809F3303E0F0C89F34035E03029F3501229F3602C07E9F370430A55DC69F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-052456</td></tr><tr><td>33</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601159C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608F28CD65C382450809F2701809F3303E0F0C89F34035E03029F3501229F3602BBD29F3704649C816C9F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-052457</td></tr><tr><td>34</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601169C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608654A0F4E4FF6861C9F2701809F3303E0F0C89F34035E03029F3501229F36024D299F3704E22582FC9F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-052475</td></tr><tr><td>35</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601169C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608B321D83D1554F2C29F2701809F3303E0F0C89F34035E03029F3501229F36025DA49F37042F168DB99F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-052469</td></tr><tr><td>36</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601169C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608DA2A6483F051DAD59F2701809F3303E0F0C89F34035E03029F3501229F3602F3179F370453BBA1089F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-052477 (step 3)</td></tr><tr><td>37</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601179C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26087E5AD4B1DA6F70ED9F2701809F3303E0F0C89F34035E03029F3501229F3602B6199F37045F4E115C9F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-052575</td></tr><tr><td>38</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601189C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608DEEE07FCADE8AD299F2701809F3303E0F0C89F34035E03029F3501229F36020A5A9F37044D253F7B9F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-052448</td></tr><tr><td>39</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601199C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608A738F55B5BED280E9F2701809F3303E0F0C89F34035E03029F3501229F360291F99F3704D49017A19F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-052450</td></tr><tr><td>40</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601199C01209F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608AC09AEEC564FC5029F2701809F3303E0F0C89F34035E03029F3501229F3602B9249F37041A6B16A39F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-052559</td></tr><tr><td>41</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601209C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26083C5BE8CCEF5DF99D9F2701809F3303E0F0C89F34035E03029F3501229F360240C29F3704975141A59F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-052461</td></tr><tr><td>42</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601209C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608BEDD20C5BC7138239F2701809F3303E0F0C89F34035E03029F3501229F360263FC9F3704A7E532A89F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-052476</td></tr><tr><td>43</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601209C01209F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26080F648611BD7CA7989F2701809F3303E0F0C89F34035E03029F3501229F3602460E9F3704D3F132A29F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-052562</td></tr><tr><td>44</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601219C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260821C8E4E83A9406D69F2701809F3303E0F0C89F34035E03029F3501229F3602A8489F370450911F799F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-052454 (step 3)</td></tr><tr><td>45</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601219C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608A1D413468FD6384F9F2701809F3303E0F0C89F34035E03029F3501229F360218459F3704D12972419F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-052439</td></tr><tr><td>46</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601219C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608CCAB1A5FD29032F99F2701809F3303E0F0C89F34035E03029F3501229F3602D7549F3704C8598E809F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-052440</td></tr><tr><td>47</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601229C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608AEA52732F7A704B69F2701809F3303E0F0C89F34035E03029F3501229F360260F09F37048415DB019F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-052481</td></tr><tr><td>48</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601229C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608CE4888257FCDFD0D9F2701809F3303E0F0C89F34035E03029F3501229F36020FFA9F37047689E36A9F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-052478</td></tr><tr><td>49</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601239C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608513FB0045D9871959F2701809F3303E0F0C89F34035E03029F3501229F36022C7C9F3704EF1C33CE9F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-052580</td></tr><tr><td>50</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601249C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26081E515E93326C21F69F2701809F3303E0F0C89F34035E03029F3501229F3602888D9F3704B8A120819F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-052465</td></tr><tr><td>51</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601259C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26083BD7DBE06D737FD49F2701809F3303E0F0C89F34035E03029F3501229F360209049F3704D2EFBD4D9F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-052483</td></tr><tr><td>52</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601259C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608F5C12FD184F68FD69F2701809F3303E0F0C89F34035E03029F3501229F3602AEFA9F3704207E9FFB9F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-052445</td></tr><tr><td>53</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601269C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26086275D4A99E6936269F2701809F3303E0F0C89F34035E03029F3501229F3602C8B29F3704C8B7A40C9F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-052477</td></tr><tr><td>54</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601269C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608938B402E2C307EE99F2701809F3303E0F0C89F34035E03029F3501229F360208A09F3704F1AC61E19F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-052460</td></tr><tr><td>55</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601279C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260817BF9703EAD84D0B9F2701809F3303E0F0C89F34035E03029F3501229F3602FA269F37046C6737679F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-052577</td></tr><tr><td>56</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601279C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608801741B568D11DFD9F2701809F3303E0F0C89F34035E03029F3501229F3602B8E49F370487E3FA229F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-052455</td></tr><tr><td>57</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601279C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608BAFB44B54A7B79F99F2701809F3303E0F0C89F34035E03029F3501229F3602DF199F370475A0873B9F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-052438</td></tr><tr><td>58</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601279C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608DFD27E0A125CFD289F2701809F3303E0F0C89F34035E03029F3501229F36023A7A9F3704943190A19F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-052452</td></tr><tr><td>59</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601289C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26089B8D24CBA83D65859F2701809F3303E0F0C89F34035E03029F3501229F3602468E9F3704CD02F0879F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-052463</td></tr></tbody></table>

</details>

---

## Defect 3: Transaction type not supported for PINless POS Debit card processing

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

**4 test cases · 0 test data files** (4 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 4 · `requires_review` 4<br>**Example:** **TC-052511**<br>**Test case IDs:** TC-052511..TC-052514<br>

<details><summary>All 4 test cases (ID - name)</summary>

• **TC-052511** (BR12_TS3_TC21) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Magnetic Stripe Authorization Only (support to confirm) → outcome awaits SME<br>• TC-052512 (BR12_TS3_TC22) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-052513 (BR12_TS3_TC23) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry (support to confirm) → outcome awaits SME<br>• TC-052514 (BR12_TS3_TC24) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME

</details>

</td>
<td align="left" valign="top">

**Test design defect**<br>(Card program support)<br>`D-PRG-010` · High

</td>
<td align="left" valign="top">

**Test cases for PINless POS Debit card processing use only the transaction types 2026-5 lists as supported for it.**<br><br>**Why this is a defect:** 2026-5 lists the transaction types supported for PINless POS Debit card processing; the declared legs use a type outside that list.<br><br>**Effect:** The test case can never run as designed on the BUYPASS platform; its expected outcome cannot be verified.<br><br>**Fix:** Remove the test case or redesign it with a supported transaction type (or as a negative test that expects the decline).<br><br>**Review:** ❌ confirmed - The declared transaction type is not one that 10.3.2 (p.106) supports for PINless POS Debit card processing: Purchase, Merchandise Return/Refund and Time-out Reversal.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.106 (10-27)**, 10.3.2 Supported Transaction Types: "The following point-of-sale transactions are supported for PINless POS Debit card processing:" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=106>)

</td>
<td align="left" valign="top">

**Worked example - TC-052511** (BR12_TS3_TC21) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Magnetic Stripe Authorization Only (support to confirm) → outcome awaits SME*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 auth_only (Transaction Type 3, entry mode 90) → Financial Transaction Request<br>**Test case record (test_cases.jsonl → /tx_legs/0):**

```jsonc
{
  "step": 1,
  "category": "AUTH_ONLY",
  "category_label": "Authorization Only",
  "role": "auth_only",
  "message": "Financial Transaction Request",
  "code": "3",  // ❌ ACTUAL "3" → ✅ EXPECTED: a transaction type supported for PINless POS Debit card processing  [D-PRG-010]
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
    "page": 47,
    "sme_blocked": true,
    "note": "outcome to confirm: the spec's support list omits this transaction - SME-blocked, no approval expected"
  }
}
```

<br>**Step 1 - auth_only - Financial Transaction Request** ([TD-TC-052511.json](<../../../17Brs_14_Dec/interlink_pinless_debit/test_data/TD-TC-052511.json>))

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
        "TransactionType": "3",
        "CardType": "011"
      },
      "AccountNumber": "9999996754393885",
      "CardDiscretionaryBlockData": "310810173445165",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "525111",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "033",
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
        },
        {
          "VariableInformationIndicator": "021",
          "VariableInformationLength": "001",
          "VariableInformation": "1"
        }
      ]
    }
  }
}
```

**What is wrong:** `/tx_legs/0/code`<br>• **Actual** = `3` ❌<br>• **Expected** = a transaction type supported for PINless POS Debit card processing ✅<br>• **Note**: step 1 (auth_only): POS Authorization Only<br><br>**Check by hand:** [test_cases.jsonl](<../../../17Brs_14_Dec/interlink_pinless_debit/test_cases/test_cases.jsonl>) → `/tx_legs/0/code` → [PDF p.106](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=106>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 4 occurrences of D-PRG-010 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/tx_legs/0/code</code></td><td><code>3</code></td><td>a transaction type supported for PINless POS Debit card processing</td><td>1</td><td>TC-052511</td></tr><tr><td>2</td><td><code>/tx_legs/0/code</code></td><td><code>A</code></td><td>a transaction type supported for PINless POS Debit card processing</td><td>1</td><td>TC-052514</td></tr><tr><td>3</td><td><code>/tx_legs/0/code</code></td><td><code>B</code></td><td>a transaction type supported for PINless POS Debit card processing</td><td>1</td><td>TC-052512</td></tr><tr><td>4</td><td><code>/tx_legs/0/code</code></td><td><code>E</code></td><td>a transaction type supported for PINless POS Debit card processing</td><td>1</td><td>TC-052513</td></tr></tbody></table>

</details>

---

## Defect 4: Fraud Enhanced Data (Table 039) is not a valid DDMMCCYY date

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

**5 test cases · 5 test data files** (5 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 5 · `needs_client_input` 5 · `requires_review` 5<br>**Example:** **TC-052444**<br>**Test case IDs:** TC-052444, TC-052468, TC-052491, TC-052521, TC-052543<br>

<details><summary>All 5 test cases (ID - name)</summary>

• **TC-052444** (BR12_TS1_TC10) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-052468 (BR12_TS2_TC9) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-052491 (BR12_TS3_TC6) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-052521 (BR12_TS4_TC5) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-052543 (BR12_TS5_TC5) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-034` · Medium

</td>
<td align="left" valign="top">

**Table 039 data must be 8 digits forming a real calendar date in DDMMCCYY order.**<br><br>**Why this is a defect:** Appendix I defines Fraud Enhanced Data as an 8-byte field holding the last registered user profile change date and states that it must be in DDMMCCYY format.<br><br>**Effect:** A value that is not a valid date cannot be used for fraud scoring, so the network may reject the field.<br><br>**Fix:** Send a real date in DDMMCCYY form (for example 15012025) and keep Variable Information Length 008.<br><br>**Review:** ❌ confirmed - Table 039 value is not a valid DDMMCCYY date (p.583).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.582 (I-33)**, Appendix I Variable Information Data Layouts - Fraud Enhanced Data (Table 039): "Fixed length of 8 bytes." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=582>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.583 (I-34)**, Appendix I Variable Information Data Layouts - Fraud Enhanced Data (Table 039): "Last registered user profile change date. It must be in DDMMCCYY format." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=583>)

</td>
<td align="left" valign="top">

**Worked example - TC-052444** (BR12_TS1_TC10) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Fraud Enhanced Data → approved*<br>**Test case design:** PURCHASE / EMV_CONTACT; step 1 purchase (Transaction Type 0, entry mode 05) → EMV Financial Transaction Request<br>**Step 1 - purchase - EMV Financial Transaction Request** ([TD-TC-052444.json](<../../../17Brs_14_Dec/interlink_pinless_debit/test_data/TD-TC-052444.json>))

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
        "CardType": "011"
      },
      "AccountNumber": "9999993596700625",
      "CardDiscretionaryBlockData": "281020192367155",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "524441",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "063",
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
          "VariableInformationIndicator": "021",
          "VariableInformationLength": "001",
          "VariableInformation": "1"
        },
        {
          "VariableInformationIndicator": "039",
          "VariableInformationLength": "008",
          "VariableInformation": "21578063"  // ❌ ACTUAL "21578063" → ✅ EXPECTED: valid DDMMCCYY date  [D-VI-034]
        }
      ]
    },
    "EMV Request Data Segment": {
      "SegmentType": "130",
      "SegmentLength": "0178",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "",
      "EMVChipDataLength": "248",
      "EMVChipData": "01225F2A02084082025800950580000480009A032601029C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26085D1A71670E703EF79F2701809F3303E0F0C89F34035E03029F3501229F3602630F9F37040C1272489F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformation**<br>• **Actual** = `21578063` ❌<br>• **Expected** = valid DDMMCCYY date ✅<br>• **Note**: Table 039: '21578063' is not a valid DDMMCCYY date<br><br>**Check by hand:** [TD-TC-052444.json](<../../../17Brs_14_Dec/interlink_pinless_debit/test_data/TD-TC-052444.json>) → `/EMV Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/4/VariableInformation` → [PDF p.582](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=582>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 5 occurrences of D-VI-034 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/EMV Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/4/VariableInformation</code></td><td><code>00912648</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-052468</td></tr><tr><td>2</td><td><code>/EMV Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/4/VariableInformation</code></td><td><code>21578063</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-052444</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/3/VariableInformation</code></td><td><code>47478611</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-052491</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/3/VariableInformation</code></td><td><code>75469437</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-052543</td></tr><tr><td>5</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/3/VariableInformation</code></td><td><code>78453342</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-052521</td></tr></tbody></table>

</details>

---

## Defect 5: Universal Unique Identifier (Table 029) sent on a transaction that never received one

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

**5 test cases · 5 test data files** (5 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 5 · `needs_client_input` 2 · `requires_review` 5<br>**Example:** **TC-052460**<br>**Test case IDs:** TC-052460, TC-052483, TC-052508, TC-052535, TC-052557<br>

<details><summary>All 5 test cases (ID - name)</summary>

• **TC-052460** (BR12_TS1_TC25) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-052483 (BR12_TS2_TC23) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-052508 (BR12_TS3_TC18) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-052535 (BR12_TS4_TC15) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-052557 (BR12_TS5_TC15) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-054` · Medium

</td>
<td align="left" valign="top">

**Table 029 carries the UUID the host returned for the original transaction; it is sent only on subsequent transactions of such an original.**<br><br>**Why this is a defect:** 2026-5 allows Table 029 if, and only if, the original received a UUID, which the host returns only when the merchant sent Table 028 = Y.<br><br>**Effect:** The request quotes a UUID the host never issued (the same value in every BR), so the host cannot match it.<br><br>**Fix:** Remove Table 029 from initial requests; on a follow-up, send it only as a runtime link to the UUID returned for an original that sent Table 028 = Y.<br><br>**Review:** ❌ confirmed - Table 029 carries one constant UUID on initial transactions although p.567 allows it only on subsequent transactions whose original received a UUID (requested with Table 028 = Y).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.567 (I-18)**, Appendix I Universal Unique Identifier (Table 029): "This table must be sent on subsequent transactions if, and only if, the original transaction received a UUID in Segment 112, Table 027." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=567>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.567 (I-18)**, Appendix I Use Unique ID (Table 028): "The Universal Unique Identifier is returned in the response if a merchant sends the Use Unique Identifier with value ‘Y’." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=567>)

</td>
<td align="left" valign="top">

**Worked example - TC-052460** (BR12_TS1_TC25) · Positive · response_check<br>**Name:** *BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Universal Unique Identifier, response table checked → approved*<br>**Test case design:** PURCHASE / EMV_CONTACT; step 1 purchase (Transaction Type 0, entry mode 05) → EMV Financial Transaction Request<br>**Step 1 - purchase - EMV Financial Transaction Request** ([TD-TC-052460.json](<../../../17Brs_14_Dec/interlink_pinless_debit/test_data/TD-TC-052460.json>))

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
        "CardType": "011"
      },
      "AccountNumber": "9999993596700625",
      "CardDiscretionaryBlockData": "281020192367155",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "524601",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "096",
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
          "VariableInformationIndicator": "021",
          "VariableInformationLength": "001",
          "VariableInformation": "1"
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
      "EMVChipData": "01225F2A02084082025800950580000480009A032601269C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608938B402E2C307EE99F2701809F3303E0F0C89F34035E03029F3501229F360208A09F3704F1AC61E19F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformation**<br>• **Actual** = `51TRQLSPF7KFX8TM9RTT5WJ2XSMRIT3ASMKCRB0OG` ❌<br>• **Expected** = no Table 029 - only on a subsequent transaction whose original received a UUID (requested with Table 028 = Y) ✅<br>• **Note**: step 1: no earlier step requested a UUID with Table 028<br><br>**Check by hand:** [TD-TC-052460.json](<../../../17Brs_14_Dec/interlink_pinless_debit/test_data/TD-TC-052460.json>) → `/EMV Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/4/VariableInformation` → [PDF p.567](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=567>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 5 occurrences of D-VI-054 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/EMV Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/4/VariableInformation</code></td><td><code>51TRQLSPF7KFX8TM9RTT5WJ2XSMRIT3ASMKCRB0OG</code></td><td>no Table 029 - only on a subsequent transaction whose original received a UUID (requested with Table 028 = Y)</td><td>2</td><td>TC-052460, TC-052483</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/3/VariableInformation</code></td><td><code>51TRQLSPF7KFX8TM9RTT5WJ2XSMRIT3ASMKCRB0OG</code></td><td>no Table 029 - only on a subsequent transaction whose original received a UUID (requested with Table 028 = Y)</td><td>3</td><td>TC-052508, TC-052535, TC-052557</td></tr></tbody></table>

</details>

---

## Defect 6: Time-out reversal does not carry the terminal local date and time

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

**25 test cases · 35 test data files** (25 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 25 · `needs_client_input` 13 · `requires_review` 25<br>**Example:** **TC-052451**<br>**Test case IDs:** TC-052451..TC-052452, TC-052454..TC-052456, TC-052474..TC-052475, TC-052477..TC-052479, TC-052499..TC-052500, TC-052502..TC-052504, TC-052526..TC-052527, TC-052529..TC-052531, TC-052548..TC-052549, TC-052551..TC-052553<br>

<details><summary>All 25 test cases (ID - name)</summary>

• **TC-052451** (BR12_TS1_TC17) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow]<br>• TC-052452 (BR12_TS1_TC18) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-052454 (BR12_TS1_TC20) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-052455 (BR12_TS1_TC21) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery]<br>• TC-052456 (BR12_TS1_TC22) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-052474 (BR12_TS2_TC15) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow]<br>• TC-052475 (BR12_TS2_TC16) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-052477 (BR12_TS2_TC18) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-052478 (BR12_TS2_TC19) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery]<br>• TC-052479 (BR12_TS2_TC20) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-052499 (BR12_TS3_TC11) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow]<br>• TC-052500 (BR12_TS3_TC12) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-052502 (BR12_TS3_TC14) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-052503 (BR12_TS3_TC15) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery]<br>• TC-052504 (BR12_TS3_TC16) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-052526 (BR12_TS4_TC7) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] (support to confirm)<br>• TC-052527 (BR12_TS4_TC8) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-052529 (BR12_TS4_TC10) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-052530 (BR12_TS4_TC11) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] (support to confirm)<br>• TC-052531 (BR12_TS4_TC12) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-052548 (BR12_TS5_TC7) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] (support to confirm)<br>• TC-052549 (BR12_TS5_TC8) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-052551 (BR12_TS5_TC10) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-052552 (BR12_TS5_TC11) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] (support to confirm)<br>• TC-052553 (BR12_TS5_TC12) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Follow-on / lifecycle step)<br>`D-LIF-016` · Low

</td>
<td align="left" valign="top">

**A time-out reversal should carry the terminal Local Date and Local Time.**<br><br>**Why this is a defect:** ATL105 2026-5 Element 49 says merchants should also send terminal local date and time for Time-out Reversal transactions.<br><br>**Effect:** The host cannot pass the reversal's local date and time to the card association.<br><br>**Fix:** Populate Local Date and Local Time (MMDDYYHHMM) on the time-out reversal step.<br><br>**Review:** ❌ confirmed - The PINless time-out reversal leaves Local Date and Local Time empty; Element 49 (p.388) says merchants should also send the terminal local date and time for Time out Reversal transactions, as BUYPASS otherwise cannot send it to the associations, and 10.3.2 (p.106) lists the Time-out Reversal as a supported PINless POS Debit transaction.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.388 (13-48)**, 13.2 Element 49 Local Date and Local Time: "The local date and local time is only sent in a POS and CAT Capture transaction. Merchant should also send terminal local date and time for Debit Cancellation and Time out Reversal transactions." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=388>)

</td>
<td align="left" valign="top">

**Worked example - TC-052451** (BR12_TS1_TC17) · Positive · valid_flow<br>**Name:** *BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow]*<br>**Test case design:** PURCHASE / EMV_CONTACT; step 1 purchase (Transaction Type 0, entry mode 05) → EMV Financial Transaction Request; step 2 timeout_reversal (Transaction Type Z, entry mode 05) → Financial Transaction Request<br>**Step 1 - purchase - EMV Financial Transaction Request** ([TD-TC-052451.step1.purchase.json](<../../../17Brs_14_Dec/interlink_pinless_debit/test_data/TD-TC-052451.step1.purchase.json>))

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
        "CardType": "011"
      },
      "AccountNumber": "9999993829323567",
      "CardDiscretionaryBlockData": "270420103554384",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "524511",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "049",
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
          "VariableInformationIndicator": "021",
          "VariableInformationLength": "001",
          "VariableInformation": "1"
        }
      ]
    },
    "EMV Request Data Segment": {
      "SegmentType": "130",
      "SegmentLength": "0178",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "",
      "EMVChipDataLength": "248",
      "EMVChipData": "01225F2A02084082025800950580000480009A032601029C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608D40537CEC951268F9F2701809F3303E0F0C89F34035E03029F3501229F3602F4BE9F370430E64E069F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

<br>**Step 2 - timeout_reversal - Financial Transaction Request** ([TD-TC-052451.step2.timeout-reversal.json](<../../../17Brs_14_Dec/interlink_pinless_debit/test_data/TD-TC-052451.step2.timeout-reversal.json>))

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
      "AccountNumber": "9999993829323567",
      "CardDiscretionaryBlockData": "270420103554384",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "524511",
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

**What is wrong:** Step 2 **Standard Message Data Segment → LocalDateandLocalTime**<br>• **Actual** = `(empty)` ❌<br>• **Expected** = the terminal local date and time (MMDDYYHHMM) ✅<br>• **Note**: time-out reversal at step 2<br><br>**Check by hand:** [TD-TC-052451.step2.timeout-reversal.json](<../../../17Brs_14_Dec/interlink_pinless_debit/test_data/TD-TC-052451.step2.timeout-reversal.json>) → `/Financial Transaction Request/Standard Message Data Segment/LocalDateandLocalTime` → [PDF p.388](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=388>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 35 occurrences of D-LIF-016 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/LocalDateandLocalTime</code></td><td><code>(empty)</code></td><td>the terminal local date and time (MMDDYYHHMM)</td><td>35</td><td>TC-052451 (step 2), TC-052452 (step 2), TC-052454 (step 2), TC-052455 (step 2), TC-052456 (step 2), TC-052456 (step 3), TC-052456 (step 4), TC-052474 (step 2), TC-052475 (step 2), TC-052477 (step 2), TC-052478 (step 2), TC-052479 (step 2), TC-052479 (step 3), TC-052479 (step 4), TC-052499 (step 2), TC-052500 (step 2), TC-052502 (step 2), TC-052503 (step 2), TC-052504 (step 2), TC-052504 (step 3), TC-052504 (step 4), TC-052526 (step 2), TC-052527 (step 2), TC-052529 (step 2), TC-052530 (step 2), TC-052531 (step 2), TC-052531 (step 3), TC-052531 (step 4), TC-052548 (step 2), TC-052549 (step 2), TC-052551 (step 2), TC-052552 (step 2), TC-052553 (step 2), TC-052553 (step 3), TC-052553 (step 4)</td></tr></tbody></table>

</details>

---

## Defect 7: Step message label does not match the transaction actually sent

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

**1 test cases · 0 test data files** (0 positive / 1 negative)<br>**DEV status of these test cases:** `pending_sme` 1 · `requires_review` 1<br>**Example:** **TC-052568**<br>**Test case IDs:** TC-052568<br>

<details><summary>All 1 test cases (ID - name)</summary>

• **TC-052568** (BR12_TS8_TC3) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return (not supported for this card) → declined (to confirm)

</details>

</td>
<td align="left" valign="top">

**Test design defect**<br>(Test case design)<br>`D-DSN-002` · Low

</td>
<td align="left" valign="top">

**A step's declared message (request name or Appendix G transaction type name) must match the message and Transaction Type code sent for that step.**<br><br>**Why this is a defect:** 2026-5 Appendix G gives each Transaction Type code one name; a step labelled with another code's name misdescribes the request.<br><br>**Effect:** Readers and reports describe the step as a different transaction from the one sent.<br><br>**Fix:** Rename the step's message to the request name or the Appendix G name of the Transaction Type code actually sent.<br><br>**Review:** ❌ confirmed - The step label names a different transaction than the Transaction Type actually sent (Appendix G, pp.545-546).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.545 (G-1)**, Appendix G Valid Transaction Type Codes: "The Transaction Type code (one character) identifies the type of transaction being processed." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=545>)

</td>
<td align="left" valign="top">

**Worked example - TC-052568** (BR12_TS8_TC3) · Negative · single_rule_broken · negative class business_rule<br>**Name:** *BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return (not supported for this card) → declined (to confirm)*<br>**Test case design:** RETURN / MAGSTRIPE; step 1 return (Transaction Type 7, entry mode 90) → Financial Transaction Request; step 2 void_return (Transaction Type U, entry mode 90) → Financial Transaction Request<br>**Test case record (test_cases.jsonl → /tx_legs/1):**

```jsonc
{
  "step": 2,
  "category": "VOID_RETURN",
  "category_label": "Void of a Merchandise Return",
  "role": "void_return",
  "message": "Purchase Reversal",  // ❌ ACTUAL "Purchase Reversal" → ✅ EXPECTED: Void of a Merchandise Return  [D-DSN-002]
  "code": "U",
  "prompt_code": null,
  "entry_code": "90",
  "of": 1,
  "links": "gen:RETURN>VOID_RETURN",
  "amount": null,
  "follow_on": true,
  "independent": false,
  "required_segments": [
    "100"
  ],
  "link_defs": [
    {
      "type": "carry_request_field",
      "element_name": "Sequence Number",
      "source_rule_id": "BR-84-9",
      "source_page": 84,
      "rule": "The Sequence Number must be the Sequence Number contained in the original transaction.",
      "source_rule_ids": [
        "BR-84-9",
        "BR-89-8",
        "BR-98-4",
        "BR-102-13"
      ],
      "from_step": 1
    },
    {
      "type": "carry_request_field",
      "element_name": "Terminal Identifier",
      "source_rule_id": "BR-40-5",
      "source_page": 40,
      "rule": "Plan v7 W2: a follow-on of the same transaction is sent by the same device as its original (stated for TOR p.40 'A TOR must be sent from the same device as the original financial transaction request'; applied to every follow-on for matching).",
      "source_rule_ids": [
        "BR-40-5",
        "BR-45-1"
      ],
      "from_step": 1
    },
    {
      "type": "amount_relation",
      "element_name": "Nonfuel Amount",
      "source_rule_id": "BR-84-6",
      "source_page": 84,
      "rule": "Plan v7 W2: p.84 'The amount in a Reversal (Void) request must be the amount approved in the original transaction response' (full approval: equal to the original requested amount).",
      "relation": "equal",
      "source_rule_ids": [
        "BR-84-6",
        "BR-89-7",
        "BR-98-2",
        "BR-102-7"
      ],
      "from_step": 1
    }
  ],
  "settings": {},
  "execution": [],
  "harness": null,
  "harness_directive": null,
  "generated_tables": {},
  "response_tables": [],
  "outcome_profile": null,
  "unmatched_reference": null,
  "requires_prior_outcome": "approved",
  "prior_outcome_basis": {
    "rule_id": "E5-APPROVAL-NUMBER-ON-REVERSALS",
    "page": 368,
    "quote": "Required on reversals for matching information to the original purchase.",
    "why": "needs Approval Number from the earlier response"
  },
  "subtype": null,
  "context": null,
  "element_parts": null,
  "expect": {
    "tier": "FLAG",
    "page": 403,
    "response_code": "1",
    "note": "Declined-All other transactions"
  }
}
```

<br>**Step 1 - return - Financial Transaction Request** ([TD-TC-052568.step1.return.json](<../../../17Brs_14_Dec/interlink_pinless_debit/test_data/TD-TC-052568.step1.return.json>))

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
        "TransactionType": "7",
        "CardType": "011"
      },
      "AccountNumber": "9999994662346517",
      "CardDiscretionaryBlockData": "310410197484119",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "525681",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "033",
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
        },
        {
          "VariableInformationIndicator": "021",
          "VariableInformationLength": "001",
          "VariableInformation": "1"
        }
      ]
    }
  }
}
```

<br>**Step 2 - void_return - Financial Transaction Request** ([TD-TC-052568.step2.void-return.json](<../../../17Brs_14_Dec/interlink_pinless_debit/test_data/TD-TC-052568.step2.void-return.json>))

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
        "TransactionType": "U",
        "CardType": "011"
      },
      "AccountNumber": "9999994662346517",
      "CardDiscretionaryBlockData": "310410197484119",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "525681",
      "ApprovalNumber": "ATJGGM",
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

**What is wrong:** `/tx_legs/1/message`<br>• **Actual** = `Purchase Reversal` ❌<br>• **Expected** = Void of a Merchandise Return ✅<br>• **Corrected value** = `Void of a Merchandise Return`<br>• **Note**: label names Appendix G code(s) 8 but the request sends U<br><br>**Check by hand:** [test_cases.jsonl](<../../../17Brs_14_Dec/interlink_pinless_debit/test_cases/test_cases.jsonl>) → `/tx_legs/1/message` → [PDF p.545](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=545>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 1 occurrences of D-DSN-002 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/tx_legs/1/message</code></td><td><code>Purchase Reversal</code></td><td>Void of a Merchandise Return</td><td>1</td><td>TC-052568 (step 2)</td></tr></tbody></table>

</details>

---

## Not defects (recorded, not counted)

• 1 candidate(s) not reported: intended violation of a negative test class<br>• 2 candidate(s) not reported: declared negative-test target (field)<br>• 1 candidate(s) not reported: declared negative-test target (segment)<br>• 59 candidate(s) not reported: stand-in or runtime-linked value judged on format only

Generated by atl105-request-validation 0.1.0 · rule book `EE63F5B207B0` · run `R20261214T144242Z` · 2026-12-14 14:51 UTC
