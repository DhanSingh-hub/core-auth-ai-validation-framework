# 17Brs_14_Dec - accel_pinless_debit (BR3 BUYPASS ATL105 Accel PINless POS Debit): Defect Sheet - confirmed request-level defects (Spec BUYPASS_Platform_ATL105_Message 2026-5)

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

[17Brs_14_Dec/accel_pinless_debit](<../../../17Brs_14_Dec/accel_pinless_debit>) - BR `accel_pinless_debit` (BR3 BUYPASS ATL105 Accel PINless POS Debit, build `pinless-cardtype-fix-4d79f7fc6e`), validated only from this run's own files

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

**55 test cases · 59 test data files** (48 positive / 7 negative)<br>**DEV status of these test cases:** `pending_sme` 55 · `needs_client_input` 55 · `requires_review` 49<br>**Example:** **TC-051618**<br>**Test case IDs:** TC-051618..TC-051638, TC-051640..TC-051661, TC-051663..TC-051664, TC-051739..TC-051740, TC-051742..TC-051743, TC-051755..TC-051758, TC-051760..TC-051761<br>

<details><summary>All 55 test cases (ID - name)</summary>

• **TC-051618** (BR3_TS1_TC4) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved (to confirm)<br>• TC-051619 (BR3_TS1_TC5) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved<br>• TC-051620 (BR3_TS1_TC6) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Currency Code Information → approved<br>• TC-051621 (BR3_TS1_TC7) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-051622 (BR3_TS1_TC8) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Customer Name → approved<br>• TC-051623 (BR3_TS1_TC9) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Terminal Capability Codes → approved<br>• TC-051624 (BR3_TS1_TC10) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-051625 (BR3_TS1_TC11) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Cardholder Language → approved<br>• TC-051626 (BR3_TS1_TC12) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture via the alternate path for Clerk ID → approved<br>• TC-051627 (BR3_TS1_TC13) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture via the alternate path for Sub Table ID "18" → approved<br>• TC-051628 (BR3_TS1_TC14) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture via the alternate path for Moneris Day End Bath Close Segment Format (Request) → approved<br>• TC-051629 (BR3_TS1_TC15) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (final-amount transaction with the table sent) → issuer_decides<br>• TC-051630 (BR3_TS1_TC16) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved<br>• TC-051631 (BR3_TS1_TC17) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow]<br>• TC-051632 (BR3_TS1_TC18) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-051633 (BR3_TS1_TC19) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-051634 (BR3_TS1_TC20) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-051635 (BR3_TS1_TC21) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery]<br>• TC-051636 (BR3_TS1_TC22) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-051637 (BR3_TS1_TC23) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-051638 (BR3_TS1_TC24) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (EMV Response Data Segment returned) → approved<br>• TC-051640 (BR3_TS1_TC25) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-051641 (BR3_TS1_TC26) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-051642 (BR3_TS2_TC3) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture → approved (to confirm)<br>• TC-051643 (BR3_TS2_TC4) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved<br>• TC-051644 (BR3_TS2_TC5) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Currency Code Information → approved<br>• TC-051645 (BR3_TS2_TC6) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-051646 (BR3_TS2_TC7) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Customer Name → approved<br>• TC-051647 (BR3_TS2_TC8) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Point-of-Service Terminal Capability Codes → approved<br>• TC-051648 (BR3_TS2_TC9) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-051649 (BR3_TS2_TC10) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Cardholder Language → approved<br>• TC-051650 (BR3_TS2_TC11) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture via the alternate path for Clerk ID → approved<br>• TC-051651 (BR3_TS2_TC12) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture via the alternate path for Sub Table ID "18" → approved<br>• TC-051652 (BR3_TS2_TC13) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture via the alternate path for Moneris Day End Bath Close Segment Format (Request) → approved<br>• TC-051653 (BR3_TS2_TC14) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved<br>• TC-051654 (BR3_TS2_TC15) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow]<br>• TC-051655 (BR3_TS2_TC16) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-051656 (BR3_TS2_TC17) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-051657 (BR3_TS2_TC18) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-051658 (BR3_TS2_TC19) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery]<br>• TC-051659 (BR3_TS2_TC20) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-051660 (BR3_TS2_TC21) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-051661 (BR3_TS2_TC22) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (EMV Response Data Segment returned) → approved<br>• TC-051663 (BR3_TS2_TC23) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-051664 (BR3_TS2_TC24) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-051739 (BR3_TS6_TC1) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return → approved (to confirm)<br>• TC-051740 (BR3_TS6_TC2) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-051742 (BR3_TS7_TC3) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return → approved (to confirm)<br>• TC-051743 (BR3_TS7_TC4) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-051755 (BR3_TS7_TC2) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return Prompt Code one byte over its documented maximum length (4) → declined<br>• TC-051756 (BR3_TS2_TC2) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture Required field Terminal Identifier sent empty → declined<br>• TC-051757 (BR3_TS1_TC1) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture Terminal Identifier one byte over its documented maximum length (22) → declined<br>• TC-051758 (BR3_TS7_TC1) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return Required field Terminal Identifier omitted → declined<br>• TC-051760 (BR3_TS1_TC2) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture Approval Number contains a character outside its character type (AN) → declined<br>• TC-051761 (BR3_TS2_TC1) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture Local Date and Local Time one byte over its documented maximum length (10) → declined

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 130 EMV data)<br>`D-EMV-003` · High

</td>
<td align="left" valign="top">

**EMV Chip Data Length is three digits and equals the number of bytes in EMV Chip Data, including its 2-byte table length. In the JSON hex rendering that is the number of hex characters divided by two.**<br><br>**Why this is a defect:** 2026-5 defines EMV Chip Data Length as the length of the following field, EMV Chip Data, which holds at most 999 bytes and is binary after its table length; each byte appears as two hex characters in the JSON.<br><br>**Effect:** The host reads as many bytes as the length announces. A length counting hex characters makes it read past the chip data into the next fields, so the EMV request cannot be parsed.<br><br>**Fix:** Set EMV Chip Data Length to the byte count of EMV Chip Data (hex characters divided by two) as three digits.<br><br>**Review:** ❌ confirmed - EMV Chip Data Length carries the hex character count instead of the byte length of the binary chip data (Elements 189/190, pp.477-478).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.477 (13-137)**, 13.2 Element 189 EMV Chip Data Length: "Identifies the length of the following field, EMV Chip Data, in an EMV transaction request and response." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=477>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.477 (13-137)**, 13.2 Element 189 EMV Chip Data Length: "Number: 189 Name: EMV Chip Data Length Character Type: N Maximum Length: 3 bytes Representation: Fixed length of three digits" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=477>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.478 (13-138)**, 13.2 Element 190 EMV Chip Data: "Character Type: ANSB Maximum Length: 999 bytes Representation: Variable length of 999 characters, preceded by three digit length indicator All fields after the table length are in binary format." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=478>)

</td>
<td align="left" valign="top">

**Worked example - TC-051618** (BR3_TS1_TC4) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / EMV_CONTACT; step 1 purchase (Transaction Type 0, entry mode 05) → EMV Financial Transaction Request<br>**Step 1 - purchase - EMV Financial Transaction Request** ([TD-TC-051618.json](<../../../17Brs_14_Dec/accel_pinless_debit/test_data/TD-TC-051618.json>))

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
      "AccountNumber": "9999997000675794",
      "CardDiscretionaryBlockData": "270920142040616",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "516181",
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
      "EMVChipData": "01225F2A02084082025800950580000480009A032601119C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608ED55CCB08D08ED8C9F2701809F3303E0F0C89F34035E03029F3501229F3602DDC49F3704CA17D2269F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

**What is wrong:** Step 1 **EMV Request Data Segment → EMVChipDataLength**<br>• **Actual** = `248` ❌<br>• **Expected** = 124 ✅<br>• **Corrected value** = `124`<br>• **Note**: EMV Chip Data has 248 hex characters = 124 bytes<br><br>**Check by hand:** [TD-TC-051618.json](<../../../17Brs_14_Dec/accel_pinless_debit/test_data/TD-TC-051618.json>) → `/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipDataLength` → [PDF p.477](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=477>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 59 occurrences of D-EMV-003 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipDataLength</code></td><td><code>248</code></td><td>124</td><td>59</td><td>TC-051618, TC-051619, TC-051620, TC-051621, TC-051622, TC-051623, TC-051624, TC-051625, TC-051626, TC-051627, TC-051628, TC-051629, TC-051630, TC-051631, TC-051632, TC-051633, TC-051633 (step 2), TC-051634, TC-051634 (step 3), TC-051635, TC-051636, TC-051637, TC-051638, TC-051640, TC-051641, TC-051642, TC-051643, TC-051644, TC-051645, TC-051646, TC-051647, TC-051648, TC-051649, TC-051650, TC-051651, TC-051652, TC-051653, TC-051654, TC-051655, TC-051656, TC-051656 (step 2), TC-051657, TC-051657 (step 3), TC-051658, TC-051659, TC-051660, TC-051661, TC-051663, TC-051664, TC-051739, TC-051740, TC-051742, TC-051743, TC-051755, TC-051756, TC-051757, TC-051758, TC-051760, TC-051761</td></tr></tbody></table>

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

**55 test cases · 59 test data files** (48 positive / 7 negative)<br>**DEV status of these test cases:** `pending_sme` 55 · `needs_client_input` 55 · `requires_review` 49<br>**Example:** **TC-051618**<br>**Test case IDs:** TC-051618..TC-051638, TC-051640..TC-051661, TC-051663..TC-051664, TC-051739..TC-051740, TC-051742..TC-051743, TC-051755..TC-051758, TC-051760..TC-051761<br>

<details><summary>All 55 test cases (ID - name)</summary>

• **TC-051618** (BR3_TS1_TC4) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved (to confirm)<br>• TC-051619 (BR3_TS1_TC5) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved<br>• TC-051620 (BR3_TS1_TC6) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Currency Code Information → approved<br>• TC-051621 (BR3_TS1_TC7) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-051622 (BR3_TS1_TC8) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Customer Name → approved<br>• TC-051623 (BR3_TS1_TC9) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Terminal Capability Codes → approved<br>• TC-051624 (BR3_TS1_TC10) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-051625 (BR3_TS1_TC11) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Cardholder Language → approved<br>• TC-051626 (BR3_TS1_TC12) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture via the alternate path for Clerk ID → approved<br>• TC-051627 (BR3_TS1_TC13) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture via the alternate path for Sub Table ID "18" → approved<br>• TC-051628 (BR3_TS1_TC14) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture via the alternate path for Moneris Day End Bath Close Segment Format (Request) → approved<br>• TC-051629 (BR3_TS1_TC15) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (final-amount transaction with the table sent) → issuer_decides<br>• TC-051630 (BR3_TS1_TC16) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved<br>• TC-051631 (BR3_TS1_TC17) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow]<br>• TC-051632 (BR3_TS1_TC18) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-051633 (BR3_TS1_TC19) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-051634 (BR3_TS1_TC20) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-051635 (BR3_TS1_TC21) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery]<br>• TC-051636 (BR3_TS1_TC22) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-051637 (BR3_TS1_TC23) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-051638 (BR3_TS1_TC24) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (EMV Response Data Segment returned) → approved<br>• TC-051640 (BR3_TS1_TC25) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-051641 (BR3_TS1_TC26) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-051642 (BR3_TS2_TC3) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture → approved (to confirm)<br>• TC-051643 (BR3_TS2_TC4) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved<br>• TC-051644 (BR3_TS2_TC5) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Currency Code Information → approved<br>• TC-051645 (BR3_TS2_TC6) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-051646 (BR3_TS2_TC7) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Customer Name → approved<br>• TC-051647 (BR3_TS2_TC8) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Point-of-Service Terminal Capability Codes → approved<br>• TC-051648 (BR3_TS2_TC9) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-051649 (BR3_TS2_TC10) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Cardholder Language → approved<br>• TC-051650 (BR3_TS2_TC11) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture via the alternate path for Clerk ID → approved<br>• TC-051651 (BR3_TS2_TC12) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture via the alternate path for Sub Table ID "18" → approved<br>• TC-051652 (BR3_TS2_TC13) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture via the alternate path for Moneris Day End Bath Close Segment Format (Request) → approved<br>• TC-051653 (BR3_TS2_TC14) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved<br>• TC-051654 (BR3_TS2_TC15) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow]<br>• TC-051655 (BR3_TS2_TC16) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-051656 (BR3_TS2_TC17) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-051657 (BR3_TS2_TC18) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-051658 (BR3_TS2_TC19) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery]<br>• TC-051659 (BR3_TS2_TC20) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-051660 (BR3_TS2_TC21) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-051661 (BR3_TS2_TC22) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (EMV Response Data Segment returned) → approved<br>• TC-051663 (BR3_TS2_TC23) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-051664 (BR3_TS2_TC24) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-051739 (BR3_TS6_TC1) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return → approved (to confirm)<br>• TC-051740 (BR3_TS6_TC2) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-051742 (BR3_TS7_TC3) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return → approved (to confirm)<br>• TC-051743 (BR3_TS7_TC4) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-051755 (BR3_TS7_TC2) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return Prompt Code one byte over its documented maximum length (4) → declined<br>• TC-051756 (BR3_TS2_TC2) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture Required field Terminal Identifier sent empty → declined<br>• TC-051757 (BR3_TS1_TC1) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture Terminal Identifier one byte over its documented maximum length (22) → declined<br>• TC-051758 (BR3_TS7_TC1) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return Required field Terminal Identifier omitted → declined<br>• TC-051760 (BR3_TS1_TC2) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture Approval Number contains a character outside its character type (AN) → declined<br>• TC-051761 (BR3_TS2_TC1) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture Local Date and Local Time one byte over its documented maximum length (10) → declined

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 130 EMV data)<br>`D-EMV-008` · High

</td>
<td align="left" valign="top">

**The TLV items in EMV Chip Data include the Application Identifier (tag 9F06) or the Dedicated File Name (tag 84).**<br><br>**Why this is a defect:** 2026-5 states that, for the EMV transaction to be processed properly, the AID TLV (tag 9F06) or the Dedicated File Name (tag 84) must be included in EMV Chip Data.<br><br>**Effect:** Without an application identifier the host cannot process the EMV transaction properly, so the intended chip flow is not exercised.<br><br>**Fix:** Add a 9F06 or 84 TLV item for the card application to EMV Chip Data and update the lengths.<br><br>**Review:** ❌ confirmed - The PINless EMV request's EMV Chip Data has neither tag 9F06 nor tag 84; Element 190 (p.478) requires one of them for the EMV transaction to be processed properly, and 10.3.1 (p.106) makes POS PINless EMV transactions eligible only with the US Common Debit AID.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.478 (13-138)**, 13.2 Element 190 EMV Chip Data: "Note: For the EMV transaction to be processed properly, the Application ID (AID) TLV (tag 9F06) or Dedicated File Name (tag 84) must be included in Data Element No. 190 (EMV Chip Data)." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=478>)

</td>
<td align="left" valign="top">

**Worked example - TC-051618** (BR3_TS1_TC4) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / EMV_CONTACT; step 1 purchase (Transaction Type 0, entry mode 05) → EMV Financial Transaction Request<br>**Step 1 - purchase - EMV Financial Transaction Request** ([TD-TC-051618.json](<../../../17Brs_14_Dec/accel_pinless_debit/test_data/TD-TC-051618.json>))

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
      "AccountNumber": "9999997000675794",
      "CardDiscretionaryBlockData": "270920142040616",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "516181",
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
      "EMVChipData": "01225F2A02084082025800950580000480009A032601119C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608ED55CCB08D08ED8C9F2701809F3303E0F0C89F34035E03029F3501229F3602DDC49F3704CA17D2269F41030128509F530152",  // ❌ ACTUAL "01225F2A02084082025800950580000480009A032601119C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608ED55CCB08D08ED8C9F2701809F3303E0F0C89F34035E03029F3501229F3602DDC49F3704CA17D2269F41030128509F530152" → ✅ EXPECTED: tag 9F06 or 84 present  [D-EMV-008]
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

**What is wrong:** Step 1 **EMV Request Data Segment → EMVChipData**<br>• **Actual** = `01225F2A02084082025800950580000480009A032601119C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608ED55CCB08D08ED8C9F2701809F3303E0F0C89F34035E03029F3501229F3602DDC49F3704CA17D2269F41030128509F530152` ❌<br>• **Expected** = tag 9F06 or 84 present ✅<br>• **Note**: tags present: 5F2A,82,95,9A,9C,9F02,9F03,9F10,9F1A,9F1E,9F26,9F27,9F33,9F34,9F35,9F36,9F37,9F41,9F53<br><br>**Check by hand:** [TD-TC-051618.json](<../../../17Brs_14_Dec/accel_pinless_debit/test_data/TD-TC-051618.json>) → `/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData` → [PDF p.478](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=478>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 59 occurrences of D-EMV-008 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601019C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608E1DA761B7C6895539F2701809F3303E0F0C89F34035E03029F3501229F3602E6669F370458AC86639F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-051649</td></tr><tr><td>2</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601029C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260806202C7F0F5D04789F2701809F3303E0F0C89F34035E03029F3501229F360232F19F3704BE3BF0329F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-051632</td></tr><tr><td>3</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601029C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260849E07327A4EB9F689F2701809F3303E0F0C89F34035E03029F3501229F36028E5B9F370442A254449F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-051619</td></tr><tr><td>4</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601029C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608634B89E074F9D8B39F2701809F3303E0F0C89F34035E03029F3501229F3602B0E39F3704EC7A44539F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-051634 (step 3)</td></tr><tr><td>5</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601039C01009F02060000000007509F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260869613F66F01194F59F2701809F3303E0F0C89F34035E03029F3501229F36028EF69F3704DE4EDF7A9F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-051633 (step 2)</td></tr><tr><td>6</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601049C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608512E8F3E39517A749F2701809F3303E0F0C89F34035E03029F3501229F3602F2929F3704A675572B9F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-051627</td></tr><tr><td>7</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601059C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260825C559C4F75475629F2701809F3303E0F0C89F34035E03029F3501229F360277DD9F3704FF610E229F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-051634</td></tr><tr><td>8</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601059C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260859E982199A158A419F2701809F3303E0F0C89F34035E03029F3501229F360234469F37043C55CCBB9F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-051631</td></tr><tr><td>9</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601069C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260820C902672DDCBD9C9F2701809F3303E0F0C89F34035E03029F3501229F36020CB39F3704EA3055669F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-051660</td></tr><tr><td>10</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601069C01209F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26087E6426F873485B149F2701809F3303E0F0C89F34035E03029F3501229F360246D19F3704634EF0349F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-051743</td></tr><tr><td>11</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601079C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608CBD1A9D78F0F66279F2701809F3303E0F0C89F34035E03029F3501229F3602AAF29F37049D99BC999F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-051625</td></tr><tr><td>12</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601089C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26080BD4F3F8DF3AE9139F2701809F3303E0F0C89F34035E03029F3501229F36024D769F37040A0FD1729F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-051621</td></tr><tr><td>13</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601089C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26082F9563BD469099B29F2701809F3303E0F0C89F34035E03029F3501229F3602F2DD9F37043D7268789F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-051646</td></tr><tr><td>14</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601099C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26080BC23D35D80A2ADC9F2701809F3303E0F0C89F34035E03029F3501229F36029BA89F3704671CE0429F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-051663</td></tr><tr><td>15</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601099C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26081029B84E6FA698049F2701809F3303E0F0C89F34035E03029F3501229F3602FECC9F37045F3C89CB9F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-051659</td></tr><tr><td>16</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601099C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608105F15BC3F239DF09F2701809F3303E0F0C89F34035E03029F3501229F360295969F3704C36B55E09F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-051664</td></tr><tr><td>17</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601099C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26084B829DE209D11FF59F2701809F3303E0F0C89F34035E03029F3501229F360274B09F3704D36B78C19F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-051636</td></tr><tr><td>18</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601099C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260852E3DF4283A879D39F2701809F3303E0F0C89F34035E03029F3501229F3602F0819F370452AA2A439F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-051624</td></tr><tr><td>19</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601099C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260859CA4F68D54756759F2701809F3303E0F0C89F34035E03029F3501229F3602DB289F37046638CB7D9F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-051620</td></tr><tr><td>20</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601099C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608AE6D4B9A90A23DE69F2701809F3303E0F0C89F34035E03029F3501229F36020D6C9F3704A423FB5B9F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-051657 (step 3)</td></tr><tr><td>21</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601109C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260821EF861C862EA4A89F2701809F3303E0F0C89F34035E03029F3501229F360274BB9F3704ABA11AF89F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-051622</td></tr><tr><td>22</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601119C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26085523E860DB7BCC8C9F2701809F3303E0F0C89F34035E03029F3501229F3602C2F29F370403EFD2479F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-051629</td></tr><tr><td>23</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601119C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608ED55CCB08D08ED8C9F2701809F3303E0F0C89F34035E03029F3501229F3602DDC49F3704CA17D2269F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-051618</td></tr><tr><td>24</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601129C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260816B5944EC3BC4CF09F2701809F3303E0F0C89F34035E03029F3501229F36028F749F37047A756BB19F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-051641</td></tr><tr><td>25</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601129C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260841CCAE07D9371A729F2701809F3303E0F0C89F34035E03029F3501229F360229709F37047C36C7809F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-051644</td></tr><tr><td>26</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601139C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260883565C868D8FF3C29F2701809F3303E0F0C89F34035E03029F3501229F36029B9D9F370418D30A569F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-051760</td></tr><tr><td>27</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601139C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608B1200CA070E12C609F2701809F3303E0F0C89F34035E03029F3501229F36028FC89F37041CBDF5309F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-051756</td></tr><tr><td>28</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601139C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608B3AB362FFBF9D1299F2701809F3303E0F0C89F34035E03029F3501229F3602DB239F3704F155FD929F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-051623</td></tr><tr><td>29</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601139C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608CED50DC75F478DF59F2701809F3303E0F0C89F34035E03029F3501229F3602A4A89F3704E980E7369F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-051645</td></tr><tr><td>30</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601139C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608D11075BFC70986429F2701809F3303E0F0C89F34035E03029F3501229F36022D399F3704AA5826069F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-051628</td></tr><tr><td>31</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601149C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260812549F902C468ADD9F2701809F3303E0F0C89F34035E03029F3501229F360242309F3704F78D9AE89F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-051657</td></tr><tr><td>32</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601159C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608468C7DD20A51746E9F2701809F3303E0F0C89F34035E03029F3501229F3602B9C29F370401BDCCC89F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-051758</td></tr><tr><td>33</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601159C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608CE751546142A4A1D9F2701809F3303E0F0C89F34035E03029F3501229F360293799F370469D8CFE89F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-051643</td></tr><tr><td>34</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601159C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608E6C75134A97E097C9F2701809F3303E0F0C89F34035E03029F3501229F360221009F37044FD51ECB9F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-051638</td></tr><tr><td>35</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601159C01209F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260858A9DEB5035130A59F2701809F3303E0F0C89F34035E03029F3501229F360253A09F3704890327469F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-051742</td></tr><tr><td>36</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601169C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260806FBDA38BC2310E69F2701809F3303E0F0C89F34035E03029F3501229F36022E3D9F3704B03911BB9F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-051648</td></tr><tr><td>37</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601169C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26083CFC5E1054EAC6F09F2701809F3303E0F0C89F34035E03029F3501229F36021D6C9F3704CA272F6E9F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-051652</td></tr><tr><td>38</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601189C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26086CF657C4CFF0BFE49F2701809F3303E0F0C89F34035E03029F3501229F360279289F37042C14B7799F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-051647</td></tr><tr><td>39</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601189C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608DCB1BE433A1C13479F2701809F3303E0F0C89F34035E03029F3501229F3602E3D69F3704F1D914E09F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-051653</td></tr><tr><td>40</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601199C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608F8442F5A0390F7F59F2701809F3303E0F0C89F34035E03029F3501229F360218709F370435F69E2E9F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-051656</td></tr><tr><td>41</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601199C01209F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26083F79F923ADD0E4B59F2701809F3303E0F0C89F34035E03029F3501229F36029FA79F3704BED740C39F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-051739</td></tr><tr><td>42</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601209C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26086C65087B685EE4859F2701809F3303E0F0C89F34035E03029F3501229F360201DA9F3704C0745EA49F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-051630</td></tr><tr><td>43</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601219C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608E1BD23A6BABB53E89F2701809F3303E0F0C89F34035E03029F3501229F360213789F3704BDD255419F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-051761</td></tr><tr><td>44</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601229C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608224C66DE2878DE249F2701809F3303E0F0C89F34035E03029F3501229F3602EF739F37040F9D514E9F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-051654</td></tr><tr><td>45</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601229C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608255C71CBD34AEEDF9F2701809F3303E0F0C89F34035E03029F3501229F3602DE259F3704F25448749F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-051642</td></tr><tr><td>46</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601239C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26081319E11CF50F45649F2701809F3303E0F0C89F34035E03029F3501229F3602F9B89F370469F798B89F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-051637</td></tr><tr><td>47</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601239C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26081DC54FC23E5C13409F2701809F3303E0F0C89F34035E03029F3501229F36021E799F3704A5F746029F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-051655</td></tr><tr><td>48</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601239C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26086DCBAA895DD73A609F2701809F3303E0F0C89F34035E03029F3501229F360248C19F3704293E0B429F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-051633</td></tr><tr><td>49</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601249C01009F02060000000007509F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608AF9B3ED02EFD5AE69F2701809F3303E0F0C89F34035E03029F3501229F3602FE2A9F370456572FE49F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-051656 (step 2)</td></tr><tr><td>50</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601249C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26085F37647EB4B452AC9F2701809F3303E0F0C89F34035E03029F3501229F3602CD449F37041885C3D29F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-051651</td></tr><tr><td>51</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601249C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26089B3ABFAD6D5FB36D9F2701809F3303E0F0C89F34035E03029F3501229F36021AEF9F3704E17723719F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-051757</td></tr><tr><td>52</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601269C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260833DE80E60854C2CA9F2701809F3303E0F0C89F34035E03029F3501229F3602B29E9F3704647EB43D9F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-051658</td></tr><tr><td>53</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601269C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608601E223BFE362B139F2701809F3303E0F0C89F34035E03029F3501229F3602EE1C9F3704F9FC18849F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-051661</td></tr><tr><td>54</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601269C01209F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26080497E94CF1A3AFC99F2701809F3303E0F0C89F34035E03029F3501229F3602E82D9F37049B599F1D9F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-051740</td></tr><tr><td>55</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601279C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26083486AF68DC1055C29F2701809F3303E0F0C89F34035E03029F3501229F360206749F3704724C53C39F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-051755</td></tr><tr><td>56</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601279C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26083C0B23BC3FF5A6119F2701809F3303E0F0C89F34035E03029F3501229F3602825F9F3704ABDD0F509F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-051635</td></tr><tr><td>57</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601279C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608D2D8DDA8DE74BA6D9F2701809F3303E0F0C89F34035E03029F3501229F3602C9429F370403CFA0599F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-051640</td></tr><tr><td>58</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601279C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608F321C0204D0CE1409F2701809F3303E0F0C89F34035E03029F3501229F3602905D9F37042CD33FBD9F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-051626</td></tr><tr><td>59</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601289C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260858E97F48B44B38A79F2701809F3303E0F0C89F34035E03029F3501229F36026E189F3704A4BCE4D79F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-051650</td></tr></tbody></table>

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

**4 test cases · 0 test data files** (4 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 4 · `requires_review` 4<br>**Example:** **TC-051691**<br>**Test case IDs:** TC-051691..TC-051694<br>

<details><summary>All 4 test cases (ID - name)</summary>

• **TC-051691** (BR3_TS3_TC21) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Magnetic Stripe Authorization Only (support to confirm) → outcome awaits SME<br>• TC-051692 (BR3_TS3_TC22) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-051693 (BR3_TS3_TC23) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry (support to confirm) → outcome awaits SME<br>• TC-051694 (BR3_TS3_TC24) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME

</details>

</td>
<td align="left" valign="top">

**Test design defect**<br>(Card program support)<br>`D-PRG-010` · High

</td>
<td align="left" valign="top">

**Test cases for PINless POS Debit card processing use only the transaction types 2026-5 lists as supported for it.**<br><br>**Why this is a defect:** 2026-5 lists the transaction types supported for PINless POS Debit card processing; the declared legs use a type outside that list.<br><br>**Effect:** The test case can never run as designed on the BUYPASS platform; its expected outcome cannot be verified.<br><br>**Fix:** Remove the test case or redesign it with a supported transaction type (or as a negative test that expects the decline).<br><br>**Review:** ❌ confirmed - The declared transaction type is not one that 10.3.2 (p.106) supports for PINless POS Debit card processing: Purchase, Merchandise Return/Refund and Time-out Reversal.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.106 (10-27)**, 10.3.2 Supported Transaction Types: "The following point-of-sale transactions are supported for PINless POS Debit card processing:" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=106>)

</td>
<td align="left" valign="top">

**Worked example - TC-051691** (BR3_TS3_TC21) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Magnetic Stripe Authorization Only (support to confirm) → outcome awaits SME*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 auth_only (Transaction Type 3, entry mode 90) → Financial Transaction Request<br>**Test case record (test_cases.jsonl → /tx_legs/0):**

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

<br>**Step 1 - auth_only - Financial Transaction Request** ([TD-TC-051691.json](<../../../17Brs_14_Dec/accel_pinless_debit/test_data/TD-TC-051691.json>))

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
      "AccountNumber": "9999992869544298",
      "CardDiscretionaryBlockData": "280910145498679",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "516911",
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

**What is wrong:** `/tx_legs/0/code`<br>• **Actual** = `3` ❌<br>• **Expected** = a transaction type supported for PINless POS Debit card processing ✅<br>• **Note**: step 1 (auth_only): POS Authorization Only<br><br>**Check by hand:** [test_cases.jsonl](<../../../17Brs_14_Dec/accel_pinless_debit/test_cases/test_cases.jsonl>) → `/tx_legs/0/code` → [PDF p.106](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=106>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 4 occurrences of D-PRG-010 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/tx_legs/0/code</code></td><td><code>3</code></td><td>a transaction type supported for PINless POS Debit card processing</td><td>1</td><td>TC-051691</td></tr><tr><td>2</td><td><code>/tx_legs/0/code</code></td><td><code>A</code></td><td>a transaction type supported for PINless POS Debit card processing</td><td>1</td><td>TC-051694</td></tr><tr><td>3</td><td><code>/tx_legs/0/code</code></td><td><code>B</code></td><td>a transaction type supported for PINless POS Debit card processing</td><td>1</td><td>TC-051692</td></tr><tr><td>4</td><td><code>/tx_legs/0/code</code></td><td><code>E</code></td><td>a transaction type supported for PINless POS Debit card processing</td><td>1</td><td>TC-051693</td></tr></tbody></table>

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

**5 test cases · 5 test data files** (5 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 5 · `needs_client_input` 5 · `requires_review` 5<br>**Example:** **TC-051624**<br>**Test case IDs:** TC-051624, TC-051648, TC-051671, TC-051701, TC-051723<br>

<details><summary>All 5 test cases (ID - name)</summary>

• **TC-051624** (BR3_TS1_TC10) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-051648 (BR3_TS2_TC9) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-051671 (BR3_TS3_TC6) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-051701 (BR3_TS4_TC5) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-051723 (BR3_TS5_TC5) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-034` · Medium

</td>
<td align="left" valign="top">

**Table 039 data must be 8 digits forming a real calendar date in DDMMCCYY order.**<br><br>**Why this is a defect:** Appendix I defines Fraud Enhanced Data as an 8-byte field holding the last registered user profile change date and states that it must be in DDMMCCYY format.<br><br>**Effect:** A value that is not a valid date cannot be used for fraud scoring, so the network may reject the field.<br><br>**Fix:** Send a real date in DDMMCCYY form (for example 15012025) and keep Variable Information Length 008.<br><br>**Review:** ❌ confirmed - Table 039 value is not a valid DDMMCCYY date (p.583).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.582 (I-33)**, Appendix I Variable Information Data Layouts - Fraud Enhanced Data (Table 039): "Fixed length of 8 bytes." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=582>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.583 (I-34)**, Appendix I Variable Information Data Layouts - Fraud Enhanced Data (Table 039): "Last registered user profile change date. It must be in DDMMCCYY format." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=583>)

</td>
<td align="left" valign="top">

**Worked example - TC-051624** (BR3_TS1_TC10) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Fraud Enhanced Data → approved*<br>**Test case design:** PURCHASE / EMV_CONTACT; step 1 purchase (Transaction Type 0, entry mode 05) → EMV Financial Transaction Request<br>**Step 1 - purchase - EMV Financial Transaction Request** ([TD-TC-051624.json](<../../../17Brs_14_Dec/accel_pinless_debit/test_data/TD-TC-051624.json>))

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
      "AccountNumber": "9999997000675794",
      "CardDiscretionaryBlockData": "270920142040616",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "516241",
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
          "VariableInformation": "84283256"  // ❌ ACTUAL "84283256" → ✅ EXPECTED: valid DDMMCCYY date  [D-VI-034]
        }
      ]
    },
    "EMV Request Data Segment": {
      "SegmentType": "130",
      "SegmentLength": "0178",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "",
      "EMVChipDataLength": "248",
      "EMVChipData": "01225F2A02084082025800950580000480009A032601099C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260852E3DF4283A879D39F2701809F3303E0F0C89F34035E03029F3501229F3602F0819F370452AA2A439F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformation**<br>• **Actual** = `84283256` ❌<br>• **Expected** = valid DDMMCCYY date ✅<br>• **Note**: Table 039: '84283256' is not a valid DDMMCCYY date<br><br>**Check by hand:** [TD-TC-051624.json](<../../../17Brs_14_Dec/accel_pinless_debit/test_data/TD-TC-051624.json>) → `/EMV Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/4/VariableInformation` → [PDF p.582](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=582>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 5 occurrences of D-VI-034 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/EMV Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/4/VariableInformation</code></td><td><code>05217214</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-051648</td></tr><tr><td>2</td><td><code>/EMV Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/4/VariableInformation</code></td><td><code>84283256</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-051624</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/3/VariableInformation</code></td><td><code>62896166</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-051723</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/3/VariableInformation</code></td><td><code>80017376</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-051701</td></tr><tr><td>5</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/3/VariableInformation</code></td><td><code>98624356</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-051671</td></tr></tbody></table>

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

**5 test cases · 5 test data files** (5 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 5 · `needs_client_input` 2 · `requires_review` 5<br>**Example:** **TC-051640**<br>**Test case IDs:** TC-051640, TC-051663, TC-051688, TC-051715, TC-051737<br>

<details><summary>All 5 test cases (ID - name)</summary>

• **TC-051640** (BR3_TS1_TC25) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-051663 (BR3_TS2_TC23) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-051688 (BR3_TS3_TC18) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-051715 (BR3_TS4_TC15) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-051737 (BR3_TS5_TC15) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-054` · Medium

</td>
<td align="left" valign="top">

**Table 029 carries the UUID the host returned for the original transaction; it is sent only on subsequent transactions of such an original.**<br><br>**Why this is a defect:** 2026-5 allows Table 029 if, and only if, the original received a UUID, which the host returns only when the merchant sent Table 028 = Y.<br><br>**Effect:** The request quotes a UUID the host never issued (the same value in every BR), so the host cannot match it.<br><br>**Fix:** Remove Table 029 from initial requests; on a follow-up, send it only as a runtime link to the UUID returned for an original that sent Table 028 = Y.<br><br>**Review:** ❌ confirmed - Table 029 carries one constant UUID on initial transactions although p.567 allows it only on subsequent transactions whose original received a UUID (requested with Table 028 = Y).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.567 (I-18)**, Appendix I Universal Unique Identifier (Table 029): "This table must be sent on subsequent transactions if, and only if, the original transaction received a UUID in Segment 112, Table 027." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=567>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.567 (I-18)**, Appendix I Use Unique ID (Table 028): "The Universal Unique Identifier is returned in the response if a merchant sends the Use Unique Identifier with value ‘Y’." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=567>)

</td>
<td align="left" valign="top">

**Worked example - TC-051640** (BR3_TS1_TC25) · Positive · response_check<br>**Name:** *BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Universal Unique Identifier, response table checked → approved*<br>**Test case design:** PURCHASE / EMV_CONTACT; step 1 purchase (Transaction Type 0, entry mode 05) → EMV Financial Transaction Request<br>**Step 1 - purchase - EMV Financial Transaction Request** ([TD-TC-051640.json](<../../../17Brs_14_Dec/accel_pinless_debit/test_data/TD-TC-051640.json>))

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
      "AccountNumber": "9999997000675794",
      "CardDiscretionaryBlockData": "270920142040616",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "516401",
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
      "EMVChipData": "01225F2A02084082025800950580000480009A032601279C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608D2D8DDA8DE74BA6D9F2701809F3303E0F0C89F34035E03029F3501229F3602C9429F370403CFA0599F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformation**<br>• **Actual** = `51TRQLSPF7KFX8TM9RTT5WJ2XSMRIT3ASMKCRB0OG` ❌<br>• **Expected** = no Table 029 - only on a subsequent transaction whose original received a UUID (requested with Table 028 = Y) ✅<br>• **Note**: step 1: no earlier step requested a UUID with Table 028<br><br>**Check by hand:** [TD-TC-051640.json](<../../../17Brs_14_Dec/accel_pinless_debit/test_data/TD-TC-051640.json>) → `/EMV Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/4/VariableInformation` → [PDF p.567](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=567>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 5 occurrences of D-VI-054 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/EMV Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/4/VariableInformation</code></td><td><code>51TRQLSPF7KFX8TM9RTT5WJ2XSMRIT3ASMKCRB0OG</code></td><td>no Table 029 - only on a subsequent transaction whose original received a UUID (requested with Table 028 = Y)</td><td>2</td><td>TC-051640, TC-051663</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/3/VariableInformation</code></td><td><code>51TRQLSPF7KFX8TM9RTT5WJ2XSMRIT3ASMKCRB0OG</code></td><td>no Table 029 - only on a subsequent transaction whose original received a UUID (requested with Table 028 = Y)</td><td>3</td><td>TC-051688, TC-051715, TC-051737</td></tr></tbody></table>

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

**25 test cases · 35 test data files** (25 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 25 · `needs_client_input` 13 · `requires_review` 25<br>**Example:** **TC-051631**<br>**Test case IDs:** TC-051631..TC-051632, TC-051634..TC-051636, TC-051654..TC-051655, TC-051657..TC-051659, TC-051679..TC-051680, TC-051682..TC-051684, TC-051706..TC-051707, TC-051709..TC-051711, TC-051728..TC-051729, TC-051731..TC-051733<br>

<details><summary>All 25 test cases (ID - name)</summary>

• **TC-051631** (BR3_TS1_TC17) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow]<br>• TC-051632 (BR3_TS1_TC18) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-051634 (BR3_TS1_TC20) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-051635 (BR3_TS1_TC21) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery]<br>• TC-051636 (BR3_TS1_TC22) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-051654 (BR3_TS2_TC15) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow]<br>• TC-051655 (BR3_TS2_TC16) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-051657 (BR3_TS2_TC18) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-051658 (BR3_TS2_TC19) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery]<br>• TC-051659 (BR3_TS2_TC20) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-051679 (BR3_TS3_TC11) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow]<br>• TC-051680 (BR3_TS3_TC12) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-051682 (BR3_TS3_TC14) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-051683 (BR3_TS3_TC15) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery]<br>• TC-051684 (BR3_TS3_TC16) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-051706 (BR3_TS4_TC7) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] (support to confirm)<br>• TC-051707 (BR3_TS4_TC8) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-051709 (BR3_TS4_TC10) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-051710 (BR3_TS4_TC11) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] (support to confirm)<br>• TC-051711 (BR3_TS4_TC12) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-051728 (BR3_TS5_TC7) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] (support to confirm)<br>• TC-051729 (BR3_TS5_TC8) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-051731 (BR3_TS5_TC10) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-051732 (BR3_TS5_TC11) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] (support to confirm)<br>• TC-051733 (BR3_TS5_TC12) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Follow-on / lifecycle step)<br>`D-LIF-016` · Low

</td>
<td align="left" valign="top">

**A time-out reversal should carry the terminal Local Date and Local Time.**<br><br>**Why this is a defect:** ATL105 2026-5 Element 49 says merchants should also send terminal local date and time for Time-out Reversal transactions.<br><br>**Effect:** The host cannot pass the reversal's local date and time to the card association.<br><br>**Fix:** Populate Local Date and Local Time (MMDDYYHHMM) on the time-out reversal step.<br><br>**Review:** ❌ confirmed - The PINless time-out reversal leaves Local Date and Local Time empty; Element 49 (p.388) says merchants should also send the terminal local date and time for Time out Reversal transactions, as BUYPASS otherwise cannot send it to the associations, and 10.3.2 (p.106) lists the Time-out Reversal as a supported PINless POS Debit transaction.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.388 (13-48)**, 13.2 Element 49 Local Date and Local Time: "The local date and local time is only sent in a POS and CAT Capture transaction. Merchant should also send terminal local date and time for Debit Cancellation and Time out Reversal transactions." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=388>)

</td>
<td align="left" valign="top">

**Worked example - TC-051631** (BR3_TS1_TC17) · Positive · valid_flow<br>**Name:** *BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow]*<br>**Test case design:** PURCHASE / EMV_CONTACT; step 1 purchase (Transaction Type 0, entry mode 05) → EMV Financial Transaction Request; step 2 timeout_reversal (Transaction Type Z, entry mode 05) → Financial Transaction Request<br>**Step 1 - purchase - EMV Financial Transaction Request** ([TD-TC-051631.step1.purchase.json](<../../../17Brs_14_Dec/accel_pinless_debit/test_data/TD-TC-051631.step1.purchase.json>))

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
      "AccountNumber": "9999994283635777",
      "CardDiscretionaryBlockData": "280420184636131",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "516311",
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
      "EMVChipData": "01225F2A02084082025800950580000480009A032601059C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260859E982199A158A419F2701809F3303E0F0C89F34035E03029F3501229F360234469F37043C55CCBB9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

<br>**Step 2 - timeout_reversal - Financial Transaction Request** ([TD-TC-051631.step2.timeout-reversal.json](<../../../17Brs_14_Dec/accel_pinless_debit/test_data/TD-TC-051631.step2.timeout-reversal.json>))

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
      "AccountNumber": "9999994283635777",
      "CardDiscretionaryBlockData": "280420184636131",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "516311",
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

**What is wrong:** Step 2 **Standard Message Data Segment → LocalDateandLocalTime**<br>• **Actual** = `(empty)` ❌<br>• **Expected** = the terminal local date and time (MMDDYYHHMM) ✅<br>• **Note**: time-out reversal at step 2<br><br>**Check by hand:** [TD-TC-051631.step2.timeout-reversal.json](<../../../17Brs_14_Dec/accel_pinless_debit/test_data/TD-TC-051631.step2.timeout-reversal.json>) → `/Financial Transaction Request/Standard Message Data Segment/LocalDateandLocalTime` → [PDF p.388](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=388>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 35 occurrences of D-LIF-016 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/LocalDateandLocalTime</code></td><td><code>(empty)</code></td><td>the terminal local date and time (MMDDYYHHMM)</td><td>35</td><td>TC-051631 (step 2), TC-051632 (step 2), TC-051634 (step 2), TC-051635 (step 2), TC-051636 (step 2), TC-051636 (step 3), TC-051636 (step 4), TC-051654 (step 2), TC-051655 (step 2), TC-051657 (step 2), TC-051658 (step 2), TC-051659 (step 2), TC-051659 (step 3), TC-051659 (step 4), TC-051679 (step 2), TC-051680 (step 2), TC-051682 (step 2), TC-051683 (step 2), TC-051684 (step 2), TC-051684 (step 3), TC-051684 (step 4), TC-051706 (step 2), TC-051707 (step 2), TC-051709 (step 2), TC-051710 (step 2), TC-051711 (step 2), TC-051711 (step 3), TC-051711 (step 4), TC-051728 (step 2), TC-051729 (step 2), TC-051731 (step 2), TC-051732 (step 2), TC-051733 (step 2), TC-051733 (step 3), TC-051733 (step 4)</td></tr></tbody></table>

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

**1 test cases · 0 test data files** (0 positive / 1 negative)<br>**DEV status of these test cases:** `pending_sme` 1 · `requires_review` 1<br>**Example:** **TC-051748**<br>**Test case IDs:** TC-051748<br>

<details><summary>All 1 test cases (ID - name)</summary>

• **TC-051748** (BR3_TS8_TC3) - BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return (not supported for this card) → declined (to confirm)

</details>

</td>
<td align="left" valign="top">

**Test design defect**<br>(Test case design)<br>`D-DSN-002` · Low

</td>
<td align="left" valign="top">

**A step's declared message (request name or Appendix G transaction type name) must match the message and Transaction Type code sent for that step.**<br><br>**Why this is a defect:** 2026-5 Appendix G gives each Transaction Type code one name; a step labelled with another code's name misdescribes the request.<br><br>**Effect:** Readers and reports describe the step as a different transaction from the one sent.<br><br>**Fix:** Rename the step's message to the request name or the Appendix G name of the Transaction Type code actually sent.<br><br>**Review:** ❌ confirmed - The step label names a different transaction than the Transaction Type actually sent (Appendix G, pp.545-546).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.545 (G-1)**, Appendix G Valid Transaction Type Codes: "The Transaction Type code (one character) identifies the type of transaction being processed." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=545>)

</td>
<td align="left" valign="top">

**Worked example - TC-051748** (BR3_TS8_TC3) · Negative · single_rule_broken · negative class business_rule<br>**Name:** *BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return (not supported for this card) → declined (to confirm)*<br>**Test case design:** RETURN / MAGSTRIPE; step 1 return (Transaction Type 7, entry mode 90) → Financial Transaction Request; step 2 void_return (Transaction Type U, entry mode 90) → Financial Transaction Request<br>**Test case record (test_cases.jsonl → /tx_legs/1):**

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

<br>**Step 1 - return - Financial Transaction Request** ([TD-TC-051748.step1.return.json](<../../../17Brs_14_Dec/accel_pinless_debit/test_data/TD-TC-051748.step1.return.json>))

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
      "AccountNumber": "9999998779022788",
      "CardDiscretionaryBlockData": "280910120739318",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "517481",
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

<br>**Step 2 - void_return - Financial Transaction Request** ([TD-TC-051748.step2.void-return.json](<../../../17Brs_14_Dec/accel_pinless_debit/test_data/TD-TC-051748.step2.void-return.json>))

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
      "AccountNumber": "9999998779022788",
      "CardDiscretionaryBlockData": "280910120739318",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "517481",
      "ApprovalNumber": "W49Y06",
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

**What is wrong:** `/tx_legs/1/message`<br>• **Actual** = `Purchase Reversal` ❌<br>• **Expected** = Void of a Merchandise Return ✅<br>• **Corrected value** = `Void of a Merchandise Return`<br>• **Note**: label names Appendix G code(s) 8 but the request sends U<br><br>**Check by hand:** [test_cases.jsonl](<../../../17Brs_14_Dec/accel_pinless_debit/test_cases/test_cases.jsonl>) → `/tx_legs/1/message` → [PDF p.545](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=545>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 1 occurrences of D-DSN-002 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/tx_legs/1/message</code></td><td><code>Purchase Reversal</code></td><td>Void of a Merchandise Return</td><td>1</td><td>TC-051748 (step 2)</td></tr></tbody></table>

</details>

---

## Not defects (recorded, not counted)

• 1 candidate(s) not reported: intended violation of a negative test class<br>• 2 candidate(s) not reported: declared negative-test target (field)<br>• 1 candidate(s) not reported: declared negative-test target (segment)<br>• 59 candidate(s) not reported: stand-in or runtime-linked value judged on format only

Generated by atl105-request-validation 0.1.0 · rule book `EE63F5B207B0` · run `R20261214T144237Z` · 2026-12-14 14:51 UTC
