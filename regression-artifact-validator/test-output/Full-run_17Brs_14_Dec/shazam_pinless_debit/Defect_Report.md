# 17Brs_14_Dec - shazam_pinless_debit (BR13 BUYPASS ATL105 Shazam PINless POS Debit): Defect Sheet - confirmed request-level defects (Spec BUYPASS_Platform_ATL105_Message 2026-5)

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

[17Brs_14_Dec/shazam_pinless_debit](<../../../17Brs_14_Dec/shazam_pinless_debit>) - BR `shazam_pinless_debit` (BR13 BUYPASS ATL105 Shazam PINless POS Debit, build `pinless-cardtype-fix-72556e3979`), validated only from this run's own files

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

**55 test cases · 59 test data files** (48 positive / 7 negative)<br>**DEV status of these test cases:** `pending_sme` 55 · `needs_client_input` 55 · `requires_review` 49<br>**Example:** **TC-052582**<br>**Test case IDs:** TC-052582..TC-052602, TC-052604..TC-052625, TC-052627..TC-052628, TC-052703..TC-052704, TC-052706..TC-052707, TC-052719..TC-052722, TC-052724..TC-052725<br>

<details><summary>All 55 test cases (ID - name)</summary>

• **TC-052582** (BR13_TS1_TC4) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved (to confirm)<br>• TC-052583 (BR13_TS1_TC5) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved<br>• TC-052584 (BR13_TS1_TC6) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Currency Code Information → approved<br>• TC-052585 (BR13_TS1_TC7) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-052586 (BR13_TS1_TC8) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Customer Name → approved<br>• TC-052587 (BR13_TS1_TC9) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Terminal Capability Codes → approved<br>• TC-052588 (BR13_TS1_TC10) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-052589 (BR13_TS1_TC11) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Cardholder Language → approved<br>• TC-052590 (BR13_TS1_TC12) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture via the alternate path for Clerk ID → approved<br>• TC-052591 (BR13_TS1_TC13) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture via the alternate path for Sub Table ID "18" → approved<br>• TC-052592 (BR13_TS1_TC14) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture via the alternate path for Moneris Day End Bath Close Segment Format (Request) → approved<br>• TC-052593 (BR13_TS1_TC15) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (final-amount transaction with the table sent) → issuer_decides<br>• TC-052594 (BR13_TS1_TC16) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved<br>• TC-052595 (BR13_TS1_TC17) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow]<br>• TC-052596 (BR13_TS1_TC18) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-052597 (BR13_TS1_TC19) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-052598 (BR13_TS1_TC20) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-052599 (BR13_TS1_TC21) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery]<br>• TC-052600 (BR13_TS1_TC22) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-052601 (BR13_TS1_TC23) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-052602 (BR13_TS1_TC24) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (EMV Response Data Segment returned) → approved<br>• TC-052604 (BR13_TS1_TC25) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-052605 (BR13_TS1_TC26) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-052606 (BR13_TS2_TC3) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture → approved (to confirm)<br>• TC-052607 (BR13_TS2_TC4) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved<br>• TC-052608 (BR13_TS2_TC5) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Currency Code Information → approved<br>• TC-052609 (BR13_TS2_TC6) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-052610 (BR13_TS2_TC7) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Customer Name → approved<br>• TC-052611 (BR13_TS2_TC8) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Point-of-Service Terminal Capability Codes → approved<br>• TC-052612 (BR13_TS2_TC9) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-052613 (BR13_TS2_TC10) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Cardholder Language → approved<br>• TC-052614 (BR13_TS2_TC11) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture via the alternate path for Clerk ID → approved<br>• TC-052615 (BR13_TS2_TC12) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture via the alternate path for Sub Table ID "18" → approved<br>• TC-052616 (BR13_TS2_TC13) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture via the alternate path for Moneris Day End Bath Close Segment Format (Request) → approved<br>• TC-052617 (BR13_TS2_TC14) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved<br>• TC-052618 (BR13_TS2_TC15) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow]<br>• TC-052619 (BR13_TS2_TC16) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-052620 (BR13_TS2_TC17) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-052621 (BR13_TS2_TC18) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-052622 (BR13_TS2_TC19) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery]<br>• TC-052623 (BR13_TS2_TC20) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-052624 (BR13_TS2_TC21) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-052625 (BR13_TS2_TC22) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (EMV Response Data Segment returned) → approved<br>• TC-052627 (BR13_TS2_TC23) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-052628 (BR13_TS2_TC24) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-052703 (BR13_TS6_TC1) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return → approved (to confirm)<br>• TC-052704 (BR13_TS6_TC2) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-052706 (BR13_TS7_TC3) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return → approved (to confirm)<br>• TC-052707 (BR13_TS7_TC4) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-052719 (BR13_TS7_TC2) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return Prompt Code one byte over its documented maximum length (4) → declined<br>• TC-052720 (BR13_TS2_TC2) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture Required field Terminal Identifier sent empty → declined<br>• TC-052721 (BR13_TS1_TC1) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture Terminal Identifier one byte over its documented maximum length (22) → declined<br>• TC-052722 (BR13_TS7_TC1) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return Required field Terminal Identifier omitted → declined<br>• TC-052724 (BR13_TS1_TC2) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture Approval Number contains a character outside its character type (AN) → declined<br>• TC-052725 (BR13_TS2_TC1) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture Local Date and Local Time one byte over its documented maximum length (10) → declined

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 130 EMV data)<br>`D-EMV-003` · High

</td>
<td align="left" valign="top">

**EMV Chip Data Length is three digits and equals the number of bytes in EMV Chip Data, including its 2-byte table length. In the JSON hex rendering that is the number of hex characters divided by two.**<br><br>**Why this is a defect:** 2026-5 defines EMV Chip Data Length as the length of the following field, EMV Chip Data, which holds at most 999 bytes and is binary after its table length; each byte appears as two hex characters in the JSON.<br><br>**Effect:** The host reads as many bytes as the length announces. A length counting hex characters makes it read past the chip data into the next fields, so the EMV request cannot be parsed.<br><br>**Fix:** Set EMV Chip Data Length to the byte count of EMV Chip Data (hex characters divided by two) as three digits.<br><br>**Review:** ❌ confirmed - EMV Chip Data Length carries the hex character count instead of the byte length of the binary chip data (Elements 189/190, pp.477-478).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.477 (13-137)**, 13.2 Element 189 EMV Chip Data Length: "Identifies the length of the following field, EMV Chip Data, in an EMV transaction request and response." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=477>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.477 (13-137)**, 13.2 Element 189 EMV Chip Data Length: "Number: 189 Name: EMV Chip Data Length Character Type: N Maximum Length: 3 bytes Representation: Fixed length of three digits" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=477>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.478 (13-138)**, 13.2 Element 190 EMV Chip Data: "Character Type: ANSB Maximum Length: 999 bytes Representation: Variable length of 999 characters, preceded by three digit length indicator All fields after the table length are in binary format." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=478>)

</td>
<td align="left" valign="top">

**Worked example - TC-052582** (BR13_TS1_TC4) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / EMV_CONTACT; step 1 purchase (Transaction Type 0, entry mode 05) → EMV Financial Transaction Request<br>**Step 1 - purchase - EMV Financial Transaction Request** ([TD-TC-052582.json](<../../../17Brs_14_Dec/shazam_pinless_debit/test_data/TD-TC-052582.json>))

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
      "AccountNumber": "9999998560186883",
      "CardDiscretionaryBlockData": "310320193438046",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "525821",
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
      "EMVChipData": "01225F2A02084082025800950580000480009A032601189C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608CEB38CEC60F675E69F2701809F3303E0F0C89F34035E03029F3501229F3602AB6D9F3704897B0F2F9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

**What is wrong:** Step 1 **EMV Request Data Segment → EMVChipDataLength**<br>• **Actual** = `248` ❌<br>• **Expected** = 124 ✅<br>• **Corrected value** = `124`<br>• **Note**: EMV Chip Data has 248 hex characters = 124 bytes<br><br>**Check by hand:** [TD-TC-052582.json](<../../../17Brs_14_Dec/shazam_pinless_debit/test_data/TD-TC-052582.json>) → `/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipDataLength` → [PDF p.477](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=477>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 59 occurrences of D-EMV-003 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipDataLength</code></td><td><code>248</code></td><td>124</td><td>59</td><td>TC-052582, TC-052583, TC-052584, TC-052585, TC-052586, TC-052587, TC-052588, TC-052589, TC-052590, TC-052591, TC-052592, TC-052593, TC-052594, TC-052595, TC-052596, TC-052597, TC-052597 (step 2), TC-052598, TC-052598 (step 3), TC-052599, TC-052600, TC-052601, TC-052602, TC-052604, TC-052605, TC-052606, TC-052607, TC-052608, TC-052609, TC-052610, TC-052611, TC-052612, TC-052613, TC-052614, TC-052615, TC-052616, TC-052617, TC-052618, TC-052619, TC-052620, TC-052620 (step 2), TC-052621, TC-052621 (step 3), TC-052622, TC-052623, TC-052624, TC-052625, TC-052627, TC-052628, TC-052703, TC-052704, TC-052706, TC-052707, TC-052719, TC-052720, TC-052721, TC-052722, TC-052724, TC-052725</td></tr></tbody></table>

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

**55 test cases · 59 test data files** (48 positive / 7 negative)<br>**DEV status of these test cases:** `pending_sme` 55 · `needs_client_input` 55 · `requires_review` 49<br>**Example:** **TC-052582**<br>**Test case IDs:** TC-052582..TC-052602, TC-052604..TC-052625, TC-052627..TC-052628, TC-052703..TC-052704, TC-052706..TC-052707, TC-052719..TC-052722, TC-052724..TC-052725<br>

<details><summary>All 55 test cases (ID - name)</summary>

• **TC-052582** (BR13_TS1_TC4) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved (to confirm)<br>• TC-052583 (BR13_TS1_TC5) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved<br>• TC-052584 (BR13_TS1_TC6) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Currency Code Information → approved<br>• TC-052585 (BR13_TS1_TC7) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-052586 (BR13_TS1_TC8) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Customer Name → approved<br>• TC-052587 (BR13_TS1_TC9) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Terminal Capability Codes → approved<br>• TC-052588 (BR13_TS1_TC10) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-052589 (BR13_TS1_TC11) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Cardholder Language → approved<br>• TC-052590 (BR13_TS1_TC12) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture via the alternate path for Clerk ID → approved<br>• TC-052591 (BR13_TS1_TC13) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture via the alternate path for Sub Table ID "18" → approved<br>• TC-052592 (BR13_TS1_TC14) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture via the alternate path for Moneris Day End Bath Close Segment Format (Request) → approved<br>• TC-052593 (BR13_TS1_TC15) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (final-amount transaction with the table sent) → issuer_decides<br>• TC-052594 (BR13_TS1_TC16) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved<br>• TC-052595 (BR13_TS1_TC17) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow]<br>• TC-052596 (BR13_TS1_TC18) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-052597 (BR13_TS1_TC19) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-052598 (BR13_TS1_TC20) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-052599 (BR13_TS1_TC21) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery]<br>• TC-052600 (BR13_TS1_TC22) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-052601 (BR13_TS1_TC23) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-052602 (BR13_TS1_TC24) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (EMV Response Data Segment returned) → approved<br>• TC-052604 (BR13_TS1_TC25) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-052605 (BR13_TS1_TC26) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-052606 (BR13_TS2_TC3) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture → approved (to confirm)<br>• TC-052607 (BR13_TS2_TC4) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved<br>• TC-052608 (BR13_TS2_TC5) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Currency Code Information → approved<br>• TC-052609 (BR13_TS2_TC6) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-052610 (BR13_TS2_TC7) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Customer Name → approved<br>• TC-052611 (BR13_TS2_TC8) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Point-of-Service Terminal Capability Codes → approved<br>• TC-052612 (BR13_TS2_TC9) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-052613 (BR13_TS2_TC10) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Cardholder Language → approved<br>• TC-052614 (BR13_TS2_TC11) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture via the alternate path for Clerk ID → approved<br>• TC-052615 (BR13_TS2_TC12) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture via the alternate path for Sub Table ID "18" → approved<br>• TC-052616 (BR13_TS2_TC13) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture via the alternate path for Moneris Day End Bath Close Segment Format (Request) → approved<br>• TC-052617 (BR13_TS2_TC14) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved<br>• TC-052618 (BR13_TS2_TC15) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow]<br>• TC-052619 (BR13_TS2_TC16) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-052620 (BR13_TS2_TC17) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-052621 (BR13_TS2_TC18) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-052622 (BR13_TS2_TC19) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery]<br>• TC-052623 (BR13_TS2_TC20) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-052624 (BR13_TS2_TC21) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-052625 (BR13_TS2_TC22) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (EMV Response Data Segment returned) → approved<br>• TC-052627 (BR13_TS2_TC23) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-052628 (BR13_TS2_TC24) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-052703 (BR13_TS6_TC1) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return → approved (to confirm)<br>• TC-052704 (BR13_TS6_TC2) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-052706 (BR13_TS7_TC3) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return → approved (to confirm)<br>• TC-052707 (BR13_TS7_TC4) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-052719 (BR13_TS7_TC2) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return Prompt Code one byte over its documented maximum length (4) → declined<br>• TC-052720 (BR13_TS2_TC2) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture Required field Terminal Identifier sent empty → declined<br>• TC-052721 (BR13_TS1_TC1) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture Terminal Identifier one byte over its documented maximum length (22) → declined<br>• TC-052722 (BR13_TS7_TC1) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return Required field Terminal Identifier omitted → declined<br>• TC-052724 (BR13_TS1_TC2) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture Approval Number contains a character outside its character type (AN) → declined<br>• TC-052725 (BR13_TS2_TC1) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture Local Date and Local Time one byte over its documented maximum length (10) → declined

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 130 EMV data)<br>`D-EMV-008` · High

</td>
<td align="left" valign="top">

**The TLV items in EMV Chip Data include the Application Identifier (tag 9F06) or the Dedicated File Name (tag 84).**<br><br>**Why this is a defect:** 2026-5 states that, for the EMV transaction to be processed properly, the AID TLV (tag 9F06) or the Dedicated File Name (tag 84) must be included in EMV Chip Data.<br><br>**Effect:** Without an application identifier the host cannot process the EMV transaction properly, so the intended chip flow is not exercised.<br><br>**Fix:** Add a 9F06 or 84 TLV item for the card application to EMV Chip Data and update the lengths.<br><br>**Review:** ❌ confirmed - The PINless EMV request's EMV Chip Data has neither tag 9F06 nor tag 84; Element 190 (p.478) requires one of them for the EMV transaction to be processed properly, and 10.3.1 (p.106) makes POS PINless EMV transactions eligible only with the US Common Debit AID.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.478 (13-138)**, 13.2 Element 190 EMV Chip Data: "Note: For the EMV transaction to be processed properly, the Application ID (AID) TLV (tag 9F06) or Dedicated File Name (tag 84) must be included in Data Element No. 190 (EMV Chip Data)." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=478>)

</td>
<td align="left" valign="top">

**Worked example - TC-052582** (BR13_TS1_TC4) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / EMV_CONTACT; step 1 purchase (Transaction Type 0, entry mode 05) → EMV Financial Transaction Request<br>**Step 1 - purchase - EMV Financial Transaction Request** ([TD-TC-052582.json](<../../../17Brs_14_Dec/shazam_pinless_debit/test_data/TD-TC-052582.json>))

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
      "AccountNumber": "9999998560186883",
      "CardDiscretionaryBlockData": "310320193438046",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "525821",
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
      "EMVChipData": "01225F2A02084082025800950580000480009A032601189C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608CEB38CEC60F675E69F2701809F3303E0F0C89F34035E03029F3501229F3602AB6D9F3704897B0F2F9F41030128509F530152",  // ❌ ACTUAL "01225F2A02084082025800950580000480009A032601189C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608CEB38CEC60F675E69F2701809F3303E0F0C89F34035E03029F3501229F3602AB6D9F3704897B0F2F9F41030128509F530152" → ✅ EXPECTED: tag 9F06 or 84 present  [D-EMV-008]
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

**What is wrong:** Step 1 **EMV Request Data Segment → EMVChipData**<br>• **Actual** = `01225F2A02084082025800950580000480009A032601189C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608CEB38CEC60F675E69F2701809F3303E0F0C89F34035E03029F3501229F3602AB6D9F3704897B0F2F9F41030128509F530152` ❌<br>• **Expected** = tag 9F06 or 84 present ✅<br>• **Note**: tags present: 5F2A,82,95,9A,9C,9F02,9F03,9F10,9F1A,9F1E,9F26,9F27,9F33,9F34,9F35,9F36,9F37,9F41,9F53<br><br>**Check by hand:** [TD-TC-052582.json](<../../../17Brs_14_Dec/shazam_pinless_debit/test_data/TD-TC-052582.json>) → `/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData` → [PDF p.478](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=478>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 59 occurrences of D-EMV-008 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601019C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608AD7064503B87186F9F2701809F3303E0F0C89F34035E03029F3501229F3602F9099F37044A2425079F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-052612</td></tr><tr><td>2</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601029C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608429B68234D9E58BD9F2701809F3303E0F0C89F34035E03029F3501229F360234889F3704424DEE409F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-052610</td></tr><tr><td>3</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601039C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608094D0C444F4891309F2701809F3303E0F0C89F34035E03029F3501229F360213099F37043AF811CC9F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-052595</td></tr><tr><td>4</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601039C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260809A50ABC2E6EE8F79F2701809F3303E0F0C89F34035E03029F3501229F360244FF9F370403A6BFE69F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-052624</td></tr><tr><td>5</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601039C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260870ED8D88D49803119F2701809F3303E0F0C89F34035E03029F3501229F36022F459F370450F251F09F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-052607</td></tr><tr><td>6</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601039C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26089AC944B20D55E4439F2701809F3303E0F0C89F34035E03029F3501229F36022A129F3704BD571C6B9F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-052583</td></tr><tr><td>7</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601039C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608D03A157AF14501DB9F2701809F3303E0F0C89F34035E03029F3501229F3602E3C19F3704B992EE3F9F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-052587</td></tr><tr><td>8</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601059C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260807D113CB2D042D9A9F2701809F3303E0F0C89F34035E03029F3501229F3602E5719F3704678FEE2C9F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-052606</td></tr><tr><td>9</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601059C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26083299CAD054371ABA9F2701809F3303E0F0C89F34035E03029F3501229F3602301E9F370432172D519F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-052724</td></tr><tr><td>10</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601059C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26085ED2EF6F3F373B069F2701809F3303E0F0C89F34035E03029F3501229F3602F0DA9F37042F3D3A389F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-052611</td></tr><tr><td>11</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601059C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26086E7595A4B58FCD019F2701809F3303E0F0C89F34035E03029F3501229F36024B4D9F37045624B4D89F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-052599</td></tr><tr><td>12</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601059C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26087F04BCFF2E409A739F2701809F3303E0F0C89F34035E03029F3501229F360290B19F3704A54796E09F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-052614</td></tr><tr><td>13</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601059C01209F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608B70E539E3EB308F39F2701809F3303E0F0C89F34035E03029F3501229F3602E4E19F370418ECD4379F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-052706</td></tr><tr><td>14</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601079C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26080F8898B6865702789F2701809F3303E0F0C89F34035E03029F3501229F3602C3469F37045F80A4E69F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-052608</td></tr><tr><td>15</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601099C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608345031F58B689BCA9F2701809F3303E0F0C89F34035E03029F3501229F3602ED189F3704548C45B69F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-052719</td></tr><tr><td>16</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601099C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26087E0F17200EEDC5F29F2701809F3303E0F0C89F34035E03029F3501229F3602BD999F3704EF36FB8E9F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-052725</td></tr><tr><td>17</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601109C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26080FDE829D5B8511D29F2701809F3303E0F0C89F34035E03029F3501229F360253FF9F3704265F2CCC9F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-052722</td></tr><tr><td>18</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601109C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608773993E7A28D4DE29F2701809F3303E0F0C89F34035E03029F3501229F3602EEE79F3704E90AFA1F9F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-052596</td></tr><tr><td>19</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601109C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26089D3603B31D32E11F9F2701809F3303E0F0C89F34035E03029F3501229F3602AD2D9F3704238A80FB9F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-052598 (step 3)</td></tr><tr><td>20</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601109C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608DA3FEFE60CD736299F2701809F3303E0F0C89F34035E03029F3501229F3602F7BF9F3704C1EDB8D89F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-052588</td></tr><tr><td>21</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601119C01009F02060000000007509F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26087FFBB24BC0CE0B409F2701809F3303E0F0C89F34035E03029F3501229F3602EB2A9F3704ED43E5779F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-052620 (step 2)</td></tr><tr><td>22</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601119C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260812BB058EA793695C9F2701809F3303E0F0C89F34035E03029F3501229F3602F7099F3704935447189F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-052602</td></tr><tr><td>23</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601119C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26084112FB32D756F6899F2701809F3303E0F0C89F34035E03029F3501229F3602E3BC9F370417A49F779F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-052616</td></tr><tr><td>24</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601119C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260861BEE0CC68D965479F2701809F3303E0F0C89F34035E03029F3501229F3602DBE79F37040E95EF179F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-052627</td></tr><tr><td>25</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601119C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608734942FC325C70F39F2701809F3303E0F0C89F34035E03029F3501229F36027A289F37043FA0AE8A9F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-052586</td></tr><tr><td>26</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601119C01209F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260809B149219550DDB59F2701809F3303E0F0C89F34035E03029F3501229F360281709F3704C60D10749F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-052703</td></tr><tr><td>27</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601129C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26081EB9DF88800A6AC09F2701809F3303E0F0C89F34035E03029F3501229F360237139F3704E7560E709F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-052600</td></tr><tr><td>28</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601129C01209F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26088F50BB18FA537C8F9F2701809F3303E0F0C89F34035E03029F3501229F36027D0D9F3704A06083FB9F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-052704</td></tr><tr><td>29</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601129C01209F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608EBB2B8773CE03F249F2701809F3303E0F0C89F34035E03029F3501229F3602DD449F3704536979C39F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-052707</td></tr><tr><td>30</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601139C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608110DCCCBD83D50889F2701809F3303E0F0C89F34035E03029F3501229F3602041A9F3704EF8E20229F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-052598</td></tr><tr><td>31</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601149C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608BFC6D0EDF468A2D59F2701809F3303E0F0C89F34035E03029F3501229F360219B49F37046029032B9F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-052625</td></tr><tr><td>32</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601159C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26080572A18FC179795E9F2701809F3303E0F0C89F34035E03029F3501229F3602DE7E9F370449F173D99F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-052585</td></tr><tr><td>33</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601159C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608B4D627998DDB27F39F2701809F3303E0F0C89F34035E03029F3501229F36023DEE9F370408DD60C89F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-052584</td></tr><tr><td>34</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601159C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608D3A299656E7277F39F2701809F3303E0F0C89F34035E03029F3501229F3602D70A9F3704B73A440B9F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-052619</td></tr><tr><td>35</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601169C01009F02060000000007509F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608A1F8E5775FF311919F2701809F3303E0F0C89F34035E03029F3501229F360216759F3704816056B89F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-052597 (step 2)</td></tr><tr><td>36</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601169C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26089014D3B787934CF89F2701809F3303E0F0C89F34035E03029F3501229F3602061B9F3704EB743C819F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-052721</td></tr><tr><td>37</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601169C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608E91F5F2D81A9A2B69F2701809F3303E0F0C89F34035E03029F3501229F3602D58F9F3704A4FB15819F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-052621 (step 3)</td></tr><tr><td>38</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601179C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608791270FD8382E1E29F2701809F3303E0F0C89F34035E03029F3501229F3602E9399F37047C7613C59F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-052620</td></tr><tr><td>39</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601189C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26089CFA2C778E0AFFB69F2701809F3303E0F0C89F34035E03029F3501229F3602B5789F3704A6578D0B9F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-052623</td></tr><tr><td>40</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601189C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608CEB38CEC60F675E69F2701809F3303E0F0C89F34035E03029F3501229F3602AB6D9F3704897B0F2F9F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-052582</td></tr><tr><td>41</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601199C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260809340CFCB5CA8F019F2701809F3303E0F0C89F34035E03029F3501229F3602CCE49F370404ED3BA39F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-052720</td></tr><tr><td>42</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601199C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260839612DDEF21440949F2701809F3303E0F0C89F34035E03029F3501229F3602DEF39F3704600A33F39F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-052591</td></tr><tr><td>43</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601199C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26089D530D43EFB7F9629F2701809F3303E0F0C89F34035E03029F3501229F3602538F9F37047BE9CF319F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-052617</td></tr><tr><td>44</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601209C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26081A65A7148228FB439F2701809F3303E0F0C89F34035E03029F3501229F360285039F37046437195C9F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-052622</td></tr><tr><td>45</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601209C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26086E2B9C720D3C14EF9F2701809F3303E0F0C89F34035E03029F3501229F360241169F3704EAB442269F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-052592</td></tr><tr><td>46</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601209C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608BC86F21738D26FAC9F2701809F3303E0F0C89F34035E03029F3501229F3602F3239F3704BF72843A9F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-052597</td></tr><tr><td>47</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601219C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608A2D566900654D0179F2701809F3303E0F0C89F34035E03029F3501229F360252959F3704EE5FDCB29F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-052615</td></tr><tr><td>48</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601219C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608BF1812A904C171499F2701809F3303E0F0C89F34035E03029F3501229F360236919F37045C8BCDD89F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-052618</td></tr><tr><td>49</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601239C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26087663A7ACB853B0FE9F2701809F3303E0F0C89F34035E03029F3501229F36024A219F37045921438D9F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-052609</td></tr><tr><td>50</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601239C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608AF62273C565DA83B9F2701809F3303E0F0C89F34035E03029F3501229F3602DB189F3704584577CD9F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-052590</td></tr><tr><td>51</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601249C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608389D2243DC615C889F2701809F3303E0F0C89F34035E03029F3501229F3602C34B9F37046944BFAA9F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-052604</td></tr><tr><td>52</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601249C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608E8FA924C3856DB199F2701809F3303E0F0C89F34035E03029F3501229F360272339F3704341E8C559F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-052593</td></tr><tr><td>53</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601259C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26087E3963F6AEDF95EA9F2701809F3303E0F0C89F34035E03029F3501229F36021ABB9F3704C621521B9F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-052613</td></tr><tr><td>54</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601259C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608A887E50BD5F68D7F9F2701809F3303E0F0C89F34035E03029F3501229F3602E03C9F3704614DFC369F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-052594</td></tr><tr><td>55</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601259C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608F8CB2D4E490B18D19F2701809F3303E0F0C89F34035E03029F3501229F360265659F370499AA68D69F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-052589</td></tr><tr><td>56</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601269C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608075D21FF70A3239B9F2701809F3303E0F0C89F34035E03029F3501229F3602847E9F3704DB26F1829F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-052628</td></tr><tr><td>57</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601269C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608ED28537D22F3EC179F2701809F3303E0F0C89F34035E03029F3501229F360292EB9F370407DBE4D09F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-052605</td></tr><tr><td>58</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601279C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26081A6E4441EEDEF8459F2701809F3303E0F0C89F34035E03029F3501229F36021DDE9F370482AC8B4B9F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-052621</td></tr><tr><td>59</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601289C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26084864F281DFCB22B79F2701809F3303E0F0C89F34035E03029F3501229F3602A8A49F37049748B6CB9F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-052601</td></tr></tbody></table>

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

**4 test cases · 0 test data files** (4 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 4 · `requires_review` 4<br>**Example:** **TC-052655**<br>**Test case IDs:** TC-052655..TC-052658<br>

<details><summary>All 4 test cases (ID - name)</summary>

• **TC-052655** (BR13_TS3_TC21) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Magnetic Stripe Authorization Only (support to confirm) → outcome awaits SME<br>• TC-052656 (BR13_TS3_TC22) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-052657 (BR13_TS3_TC23) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry (support to confirm) → outcome awaits SME<br>• TC-052658 (BR13_TS3_TC24) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME

</details>

</td>
<td align="left" valign="top">

**Test design defect**<br>(Card program support)<br>`D-PRG-010` · High

</td>
<td align="left" valign="top">

**Test cases for PINless POS Debit card processing use only the transaction types 2026-5 lists as supported for it.**<br><br>**Why this is a defect:** 2026-5 lists the transaction types supported for PINless POS Debit card processing; the declared legs use a type outside that list.<br><br>**Effect:** The test case can never run as designed on the BUYPASS platform; its expected outcome cannot be verified.<br><br>**Fix:** Remove the test case or redesign it with a supported transaction type (or as a negative test that expects the decline).<br><br>**Review:** ❌ confirmed - The declared transaction type is not one that 10.3.2 (p.106) supports for PINless POS Debit card processing: Purchase, Merchandise Return/Refund and Time-out Reversal.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.106 (10-27)**, 10.3.2 Supported Transaction Types: "The following point-of-sale transactions are supported for PINless POS Debit card processing:" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=106>)

</td>
<td align="left" valign="top">

**Worked example - TC-052655** (BR13_TS3_TC21) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Magnetic Stripe Authorization Only (support to confirm) → outcome awaits SME*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 auth_only (Transaction Type 3, entry mode 90) → Financial Transaction Request<br>**Test case record (test_cases.jsonl → /tx_legs/0):**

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

<br>**Step 1 - auth_only - Financial Transaction Request** ([TD-TC-052655.json](<../../../17Brs_14_Dec/shazam_pinless_debit/test_data/TD-TC-052655.json>))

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
      "AccountNumber": "9999996839090050",
      "CardDiscretionaryBlockData": "321210122491966",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "526551",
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

**What is wrong:** `/tx_legs/0/code`<br>• **Actual** = `3` ❌<br>• **Expected** = a transaction type supported for PINless POS Debit card processing ✅<br>• **Note**: step 1 (auth_only): POS Authorization Only<br><br>**Check by hand:** [test_cases.jsonl](<../../../17Brs_14_Dec/shazam_pinless_debit/test_cases/test_cases.jsonl>) → `/tx_legs/0/code` → [PDF p.106](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=106>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 4 occurrences of D-PRG-010 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/tx_legs/0/code</code></td><td><code>3</code></td><td>a transaction type supported for PINless POS Debit card processing</td><td>1</td><td>TC-052655</td></tr><tr><td>2</td><td><code>/tx_legs/0/code</code></td><td><code>A</code></td><td>a transaction type supported for PINless POS Debit card processing</td><td>1</td><td>TC-052658</td></tr><tr><td>3</td><td><code>/tx_legs/0/code</code></td><td><code>B</code></td><td>a transaction type supported for PINless POS Debit card processing</td><td>1</td><td>TC-052656</td></tr><tr><td>4</td><td><code>/tx_legs/0/code</code></td><td><code>E</code></td><td>a transaction type supported for PINless POS Debit card processing</td><td>1</td><td>TC-052657</td></tr></tbody></table>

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

**5 test cases · 5 test data files** (5 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 5 · `needs_client_input` 5 · `requires_review` 5<br>**Example:** **TC-052588**<br>**Test case IDs:** TC-052588, TC-052612, TC-052635, TC-052665, TC-052687<br>

<details><summary>All 5 test cases (ID - name)</summary>

• **TC-052588** (BR13_TS1_TC10) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-052612 (BR13_TS2_TC9) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-052635 (BR13_TS3_TC6) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-052665 (BR13_TS4_TC5) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-052687 (BR13_TS5_TC5) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-034` · Medium

</td>
<td align="left" valign="top">

**Table 039 data must be 8 digits forming a real calendar date in DDMMCCYY order.**<br><br>**Why this is a defect:** Appendix I defines Fraud Enhanced Data as an 8-byte field holding the last registered user profile change date and states that it must be in DDMMCCYY format.<br><br>**Effect:** A value that is not a valid date cannot be used for fraud scoring, so the network may reject the field.<br><br>**Fix:** Send a real date in DDMMCCYY form (for example 15012025) and keep Variable Information Length 008.<br><br>**Review:** ❌ confirmed - Table 039 value is not a valid DDMMCCYY date (p.583).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.582 (I-33)**, Appendix I Variable Information Data Layouts - Fraud Enhanced Data (Table 039): "Fixed length of 8 bytes." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=582>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.583 (I-34)**, Appendix I Variable Information Data Layouts - Fraud Enhanced Data (Table 039): "Last registered user profile change date. It must be in DDMMCCYY format." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=583>)

</td>
<td align="left" valign="top">

**Worked example - TC-052588** (BR13_TS1_TC10) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Fraud Enhanced Data → approved*<br>**Test case design:** PURCHASE / EMV_CONTACT; step 1 purchase (Transaction Type 0, entry mode 05) → EMV Financial Transaction Request<br>**Step 1 - purchase - EMV Financial Transaction Request** ([TD-TC-052588.json](<../../../17Brs_14_Dec/shazam_pinless_debit/test_data/TD-TC-052588.json>))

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
      "AccountNumber": "9999998560186883",
      "CardDiscretionaryBlockData": "310320193438046",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "525881",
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
          "VariableInformation": "34308673"  // ❌ ACTUAL "34308673" → ✅ EXPECTED: valid DDMMCCYY date  [D-VI-034]
        }
      ]
    },
    "EMV Request Data Segment": {
      "SegmentType": "130",
      "SegmentLength": "0178",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "",
      "EMVChipDataLength": "248",
      "EMVChipData": "01225F2A02084082025800950580000480009A032601109C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608DA3FEFE60CD736299F2701809F3303E0F0C89F34035E03029F3501229F3602F7BF9F3704C1EDB8D89F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformation**<br>• **Actual** = `34308673` ❌<br>• **Expected** = valid DDMMCCYY date ✅<br>• **Note**: Table 039: '34308673' is not a valid DDMMCCYY date<br><br>**Check by hand:** [TD-TC-052588.json](<../../../17Brs_14_Dec/shazam_pinless_debit/test_data/TD-TC-052588.json>) → `/EMV Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/4/VariableInformation` → [PDF p.582](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=582>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 5 occurrences of D-VI-034 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/EMV Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/4/VariableInformation</code></td><td><code>34308673</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-052588</td></tr><tr><td>2</td><td><code>/EMV Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/4/VariableInformation</code></td><td><code>52020128</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-052612</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/3/VariableInformation</code></td><td><code>27512400</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-052687</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/3/VariableInformation</code></td><td><code>52486877</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-052635</td></tr><tr><td>5</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/3/VariableInformation</code></td><td><code>92468779</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-052665</td></tr></tbody></table>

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

**5 test cases · 5 test data files** (5 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 5 · `needs_client_input` 2 · `requires_review` 5<br>**Example:** **TC-052604**<br>**Test case IDs:** TC-052604, TC-052627, TC-052652, TC-052679, TC-052701<br>

<details><summary>All 5 test cases (ID - name)</summary>

• **TC-052604** (BR13_TS1_TC25) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-052627 (BR13_TS2_TC23) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-052652 (BR13_TS3_TC18) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-052679 (BR13_TS4_TC15) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-052701 (BR13_TS5_TC15) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-054` · Medium

</td>
<td align="left" valign="top">

**Table 029 carries the UUID the host returned for the original transaction; it is sent only on subsequent transactions of such an original.**<br><br>**Why this is a defect:** 2026-5 allows Table 029 if, and only if, the original received a UUID, which the host returns only when the merchant sent Table 028 = Y.<br><br>**Effect:** The request quotes a UUID the host never issued (the same value in every BR), so the host cannot match it.<br><br>**Fix:** Remove Table 029 from initial requests; on a follow-up, send it only as a runtime link to the UUID returned for an original that sent Table 028 = Y.<br><br>**Review:** ❌ confirmed - Table 029 carries one constant UUID on initial transactions although p.567 allows it only on subsequent transactions whose original received a UUID (requested with Table 028 = Y).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.567 (I-18)**, Appendix I Universal Unique Identifier (Table 029): "This table must be sent on subsequent transactions if, and only if, the original transaction received a UUID in Segment 112, Table 027." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=567>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.567 (I-18)**, Appendix I Use Unique ID (Table 028): "The Universal Unique Identifier is returned in the response if a merchant sends the Use Unique Identifier with value ‘Y’." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=567>)

</td>
<td align="left" valign="top">

**Worked example - TC-052604** (BR13_TS1_TC25) · Positive · response_check<br>**Name:** *BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Universal Unique Identifier, response table checked → approved*<br>**Test case design:** PURCHASE / EMV_CONTACT; step 1 purchase (Transaction Type 0, entry mode 05) → EMV Financial Transaction Request<br>**Step 1 - purchase - EMV Financial Transaction Request** ([TD-TC-052604.json](<../../../17Brs_14_Dec/shazam_pinless_debit/test_data/TD-TC-052604.json>))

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
      "AccountNumber": "9999998560186883",
      "CardDiscretionaryBlockData": "310320193438046",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "526041",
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
      "EMVChipData": "01225F2A02084082025800950580000480009A032601249C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608389D2243DC615C889F2701809F3303E0F0C89F34035E03029F3501229F3602C34B9F37046944BFAA9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformation**<br>• **Actual** = `51TRQLSPF7KFX8TM9RTT5WJ2XSMRIT3ASMKCRB0OG` ❌<br>• **Expected** = no Table 029 - only on a subsequent transaction whose original received a UUID (requested with Table 028 = Y) ✅<br>• **Note**: step 1: no earlier step requested a UUID with Table 028<br><br>**Check by hand:** [TD-TC-052604.json](<../../../17Brs_14_Dec/shazam_pinless_debit/test_data/TD-TC-052604.json>) → `/EMV Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/4/VariableInformation` → [PDF p.567](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=567>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 5 occurrences of D-VI-054 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/EMV Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/4/VariableInformation</code></td><td><code>51TRQLSPF7KFX8TM9RTT5WJ2XSMRIT3ASMKCRB0OG</code></td><td>no Table 029 - only on a subsequent transaction whose original received a UUID (requested with Table 028 = Y)</td><td>2</td><td>TC-052604, TC-052627</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/3/VariableInformation</code></td><td><code>51TRQLSPF7KFX8TM9RTT5WJ2XSMRIT3ASMKCRB0OG</code></td><td>no Table 029 - only on a subsequent transaction whose original received a UUID (requested with Table 028 = Y)</td><td>3</td><td>TC-052652, TC-052679, TC-052701</td></tr></tbody></table>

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

**25 test cases · 35 test data files** (25 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 25 · `needs_client_input` 13 · `requires_review` 25<br>**Example:** **TC-052595**<br>**Test case IDs:** TC-052595..TC-052596, TC-052598..TC-052600, TC-052618..TC-052619, TC-052621..TC-052623, TC-052643..TC-052644, TC-052646..TC-052648, TC-052670..TC-052671, TC-052673..TC-052675, TC-052692..TC-052693, TC-052695..TC-052697<br>

<details><summary>All 25 test cases (ID - name)</summary>

• **TC-052595** (BR13_TS1_TC17) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow]<br>• TC-052596 (BR13_TS1_TC18) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-052598 (BR13_TS1_TC20) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-052599 (BR13_TS1_TC21) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery]<br>• TC-052600 (BR13_TS1_TC22) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-052618 (BR13_TS2_TC15) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow]<br>• TC-052619 (BR13_TS2_TC16) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-052621 (BR13_TS2_TC18) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-052622 (BR13_TS2_TC19) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery]<br>• TC-052623 (BR13_TS2_TC20) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-052643 (BR13_TS3_TC11) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow]<br>• TC-052644 (BR13_TS3_TC12) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-052646 (BR13_TS3_TC14) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-052647 (BR13_TS3_TC15) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery]<br>• TC-052648 (BR13_TS3_TC16) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-052670 (BR13_TS4_TC7) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] (support to confirm)<br>• TC-052671 (BR13_TS4_TC8) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-052673 (BR13_TS4_TC10) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-052674 (BR13_TS4_TC11) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] (support to confirm)<br>• TC-052675 (BR13_TS4_TC12) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-052692 (BR13_TS5_TC7) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] (support to confirm)<br>• TC-052693 (BR13_TS5_TC8) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-052695 (BR13_TS5_TC10) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-052696 (BR13_TS5_TC11) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] (support to confirm)<br>• TC-052697 (BR13_TS5_TC12) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Follow-on / lifecycle step)<br>`D-LIF-016` · Low

</td>
<td align="left" valign="top">

**A time-out reversal should carry the terminal Local Date and Local Time.**<br><br>**Why this is a defect:** ATL105 2026-5 Element 49 says merchants should also send terminal local date and time for Time-out Reversal transactions.<br><br>**Effect:** The host cannot pass the reversal's local date and time to the card association.<br><br>**Fix:** Populate Local Date and Local Time (MMDDYYHHMM) on the time-out reversal step.<br><br>**Review:** ❌ confirmed - The PINless time-out reversal leaves Local Date and Local Time empty; Element 49 (p.388) says merchants should also send the terminal local date and time for Time out Reversal transactions, as BUYPASS otherwise cannot send it to the associations, and 10.3.2 (p.106) lists the Time-out Reversal as a supported PINless POS Debit transaction.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.388 (13-48)**, 13.2 Element 49 Local Date and Local Time: "The local date and local time is only sent in a POS and CAT Capture transaction. Merchant should also send terminal local date and time for Debit Cancellation and Time out Reversal transactions." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=388>)

</td>
<td align="left" valign="top">

**Worked example - TC-052595** (BR13_TS1_TC17) · Positive · valid_flow<br>**Name:** *BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow]*<br>**Test case design:** PURCHASE / EMV_CONTACT; step 1 purchase (Transaction Type 0, entry mode 05) → EMV Financial Transaction Request; step 2 timeout_reversal (Transaction Type Z, entry mode 05) → Financial Transaction Request<br>**Step 1 - purchase - EMV Financial Transaction Request** ([TD-TC-052595.step1.purchase.json](<../../../17Brs_14_Dec/shazam_pinless_debit/test_data/TD-TC-052595.step1.purchase.json>))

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
      "AccountNumber": "9999997924388557",
      "CardDiscretionaryBlockData": "310420160456628",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "525951",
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
      "EMVChipData": "01225F2A02084082025800950580000480009A032601039C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608094D0C444F4891309F2701809F3303E0F0C89F34035E03029F3501229F360213099F37043AF811CC9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

<br>**Step 2 - timeout_reversal - Financial Transaction Request** ([TD-TC-052595.step2.timeout-reversal.json](<../../../17Brs_14_Dec/shazam_pinless_debit/test_data/TD-TC-052595.step2.timeout-reversal.json>))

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
      "AccountNumber": "9999997924388557",
      "CardDiscretionaryBlockData": "310420160456628",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "525951",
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

**What is wrong:** Step 2 **Standard Message Data Segment → LocalDateandLocalTime**<br>• **Actual** = `(empty)` ❌<br>• **Expected** = the terminal local date and time (MMDDYYHHMM) ✅<br>• **Note**: time-out reversal at step 2<br><br>**Check by hand:** [TD-TC-052595.step2.timeout-reversal.json](<../../../17Brs_14_Dec/shazam_pinless_debit/test_data/TD-TC-052595.step2.timeout-reversal.json>) → `/Financial Transaction Request/Standard Message Data Segment/LocalDateandLocalTime` → [PDF p.388](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=388>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 35 occurrences of D-LIF-016 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/LocalDateandLocalTime</code></td><td><code>(empty)</code></td><td>the terminal local date and time (MMDDYYHHMM)</td><td>35</td><td>TC-052595 (step 2), TC-052596 (step 2), TC-052598 (step 2), TC-052599 (step 2), TC-052600 (step 2), TC-052600 (step 3), TC-052600 (step 4), TC-052618 (step 2), TC-052619 (step 2), TC-052621 (step 2), TC-052622 (step 2), TC-052623 (step 2), TC-052623 (step 3), TC-052623 (step 4), TC-052643 (step 2), TC-052644 (step 2), TC-052646 (step 2), TC-052647 (step 2), TC-052648 (step 2), TC-052648 (step 3), TC-052648 (step 4), TC-052670 (step 2), TC-052671 (step 2), TC-052673 (step 2), TC-052674 (step 2), TC-052675 (step 2), TC-052675 (step 3), TC-052675 (step 4), TC-052692 (step 2), TC-052693 (step 2), TC-052695 (step 2), TC-052696 (step 2), TC-052697 (step 2), TC-052697 (step 3), TC-052697 (step 4)</td></tr></tbody></table>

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

**1 test cases · 0 test data files** (0 positive / 1 negative)<br>**DEV status of these test cases:** `pending_sme` 1 · `requires_review` 1<br>**Example:** **TC-052712**<br>**Test case IDs:** TC-052712<br>

<details><summary>All 1 test cases (ID - name)</summary>

• **TC-052712** (BR13_TS8_TC3) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return (not supported for this card) → declined (to confirm)

</details>

</td>
<td align="left" valign="top">

**Test design defect**<br>(Test case design)<br>`D-DSN-002` · Low

</td>
<td align="left" valign="top">

**A step's declared message (request name or Appendix G transaction type name) must match the message and Transaction Type code sent for that step.**<br><br>**Why this is a defect:** 2026-5 Appendix G gives each Transaction Type code one name; a step labelled with another code's name misdescribes the request.<br><br>**Effect:** Readers and reports describe the step as a different transaction from the one sent.<br><br>**Fix:** Rename the step's message to the request name or the Appendix G name of the Transaction Type code actually sent.<br><br>**Review:** ❌ confirmed - The step label names a different transaction than the Transaction Type actually sent (Appendix G, pp.545-546).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.545 (G-1)**, Appendix G Valid Transaction Type Codes: "The Transaction Type code (one character) identifies the type of transaction being processed." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=545>)

</td>
<td align="left" valign="top">

**Worked example - TC-052712** (BR13_TS8_TC3) · Negative · single_rule_broken · negative class business_rule<br>**Name:** *BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return (not supported for this card) → declined (to confirm)*<br>**Test case design:** RETURN / MAGSTRIPE; step 1 return (Transaction Type 7, entry mode 90) → Financial Transaction Request; step 2 void_return (Transaction Type U, entry mode 90) → Financial Transaction Request<br>**Test case record (test_cases.jsonl → /tx_legs/1):**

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

<br>**Step 1 - return - Financial Transaction Request** ([TD-TC-052712.step1.return.json](<../../../17Brs_14_Dec/shazam_pinless_debit/test_data/TD-TC-052712.step1.return.json>))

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
      "AccountNumber": "9999997428367719",
      "CardDiscretionaryBlockData": "270710113305198",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "527121",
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

<br>**Step 2 - void_return - Financial Transaction Request** ([TD-TC-052712.step2.void-return.json](<../../../17Brs_14_Dec/shazam_pinless_debit/test_data/TD-TC-052712.step2.void-return.json>))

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
      "AccountNumber": "9999997428367719",
      "CardDiscretionaryBlockData": "270710113305198",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "527121",
      "ApprovalNumber": "2D7HP9",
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

**What is wrong:** `/tx_legs/1/message`<br>• **Actual** = `Purchase Reversal` ❌<br>• **Expected** = Void of a Merchandise Return ✅<br>• **Corrected value** = `Void of a Merchandise Return`<br>• **Note**: label names Appendix G code(s) 8 but the request sends U<br><br>**Check by hand:** [test_cases.jsonl](<../../../17Brs_14_Dec/shazam_pinless_debit/test_cases/test_cases.jsonl>) → `/tx_legs/1/message` → [PDF p.545](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=545>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 1 occurrences of D-DSN-002 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/tx_legs/1/message</code></td><td><code>Purchase Reversal</code></td><td>Void of a Merchandise Return</td><td>1</td><td>TC-052712 (step 2)</td></tr></tbody></table>

</details>

---

## Not defects (recorded, not counted)

• 1 candidate(s) not reported: intended violation of a negative test class<br>• 2 candidate(s) not reported: declared negative-test target (field)<br>• 1 candidate(s) not reported: declared negative-test target (segment)<br>• 59 candidate(s) not reported: stand-in or runtime-linked value judged on format only

Generated by atl105-request-validation 0.1.0 · rule book `EE63F5B207B0` · run `R20261214T144247Z` · 2026-12-14 14:51 UTC
