# 17Brs_14_Dec - nyce_pinless_debit (BR4 BUYPASS ATL105 NYCE PINless POS Debit): Defect Sheet - confirmed request-level defects (Spec BUYPASS_Platform_ATL105_Message 2026-5)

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

[17Brs_14_Dec/nyce_pinless_debit](<../../../17Brs_14_Dec/nyce_pinless_debit>) - BR `nyce_pinless_debit` (BR4 BUYPASS ATL105 NYCE PINless POS Debit, build `pinless-cardtype-fix-f3eb2af5b9`), validated only from this run's own files

</td>
</tr>
<tr>
<td align="left" valign="top">

Test cases / test data

</td>
<td align="left" valign="top">

123 TCs (109 positive / 14 negative; 41 multi-step) · 179 test data files · 75 scenarios · 1 BR

</td>
</tr>
<tr>
<td align="left" valign="top">

DEV status of the test cases

</td>
<td align="left" valign="top">

Every test case was validated, whatever its DEV status. **status:** `pending_sme` 123; **status_reasons:** `pending_sme` 123 · `needs_client_input` 98 · `requires_review` 117 (of 123 test cases). A DEV status is not itself reported as a defect; the defects in this sheet are in 83 of these test cases (status_reasons: `pending_sme` 83 · `needs_client_input` 63 · `requires_review` 77).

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

Rules on 100%: 179/179 test data files and 123/123 test cases evaluated by 142 rules; AI review: 12/12 failure patterns reviewed

</td>
</tr>
<tr>
<td align="left" valign="top">

Result

</td>
<td align="left" valign="top">

**7 defects** (5 test data · 2 test design · 0 BR / scenario) in 83 test cases and 102 test data files; High 3 · Medium 2 · Low 2. The `D-` numbers are the same in the consolidated sheet, where a defect found in several BRs is listed once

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
<tr><td>1</td><td><code>D-EMV-003</code> EMV Chip Data Length must equal the byte length of EMV Chip Data</td><td>Test data defect</td><td>High</td><td>57</td><td>61</td></tr>
<tr><td>2</td><td><code>D-EMV-008</code> EMV Chip Data must include tag 9F06 (AID) or tag 84</td><td>Test data defect</td><td>High</td><td>57</td><td>61</td></tr>
<tr><td>3</td><td><code>D-PRG-010</code> Transaction type not supported for PINless POS Debit card processing</td><td>Test design defect</td><td>High</td><td>4</td><td>0</td></tr>
<tr><td>4</td><td><code>D-VI-054</code> Universal Unique Identifier (Table 029) sent on a transaction that never received one</td><td>Test data defect</td><td>Medium</td><td>5</td><td>5</td></tr>
<tr><td>5</td><td><code>D-VI-034</code> Fraud Enhanced Data (Table 039) is not a valid DDMMCCYY date</td><td>Test data defect</td><td>Medium</td><td>4</td><td>4</td></tr>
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

**57 test cases · 61 test data files** (50 positive / 7 negative)<br>**DEV status of these test cases:** `pending_sme` 57 · `needs_client_input` 57 · `requires_review` 51<br>**Example:** **TC-051762**<br>**Test case IDs:** TC-051762..TC-051782, TC-051784..TC-051806, TC-051808..TC-051810, TC-051888..TC-051889, TC-051891..TC-051892, TC-051904..TC-051907, TC-051909..TC-051910<br>

<details><summary>All 57 test cases (ID - name)</summary>

• **TC-051762** (BR4_TS1_TC4) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved (to confirm)<br>• TC-051763 (BR4_TS1_TC5) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved<br>• TC-051764 (BR4_TS1_TC6) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Currency Code Information → approved<br>• TC-051765 (BR4_TS1_TC7) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-051766 (BR4_TS1_TC8) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Customer Name → approved<br>• TC-051767 (BR4_TS1_TC9) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Terminal Capability Codes → approved<br>• TC-051768 (BR4_TS1_TC10) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-051769 (BR4_TS1_TC11) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Cardholder Language → approved<br>• TC-051770 (BR4_TS1_TC12) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture via the alternate path for Clerk ID → approved<br>• TC-051771 (BR4_TS1_TC13) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture via the alternate path for Sub Table ID "18" → approved<br>• TC-051772 (BR4_TS1_TC14) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture via the alternate path for Moneris Day End Bath Close Segment Format (Request) → approved<br>• TC-051773 (BR4_TS1_TC15) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (final-amount transaction with the table sent) → issuer_decides<br>• TC-051774 (BR4_TS1_TC16) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved<br>• TC-051775 (BR4_TS1_TC17) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow]<br>• TC-051776 (BR4_TS1_TC18) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-051777 (BR4_TS1_TC19) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-051778 (BR4_TS1_TC20) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-051779 (BR4_TS1_TC21) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery]<br>• TC-051780 (BR4_TS1_TC22) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-051781 (BR4_TS1_TC23) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-051782 (BR4_TS1_TC24) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (EMV Response Data Segment returned) → approved<br>• TC-051784 (BR4_TS1_TC25) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-051785 (BR4_TS1_TC26) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-051786 (BR4_TS1_TC27) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with CVV Information (no match), result returned → approved<br>• TC-051787 (BR4_TS2_TC3) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture → approved (to confirm)<br>• TC-051788 (BR4_TS2_TC4) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved<br>• TC-051789 (BR4_TS2_TC5) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Currency Code Information → approved<br>• TC-051790 (BR4_TS2_TC6) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-051791 (BR4_TS2_TC7) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Customer Name → approved<br>• TC-051792 (BR4_TS2_TC8) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Point-of-Service Terminal Capability Codes → approved<br>• TC-051793 (BR4_TS2_TC9) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-051794 (BR4_TS2_TC10) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Cardholder Language → approved<br>• TC-051795 (BR4_TS2_TC11) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture via the alternate path for Clerk ID → approved<br>• TC-051796 (BR4_TS2_TC12) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture via the alternate path for Sub Table ID "18" → approved<br>• TC-051797 (BR4_TS2_TC13) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture via the alternate path for Moneris Day End Bath Close Segment Format (Request) → approved<br>• TC-051798 (BR4_TS2_TC14) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved<br>• TC-051799 (BR4_TS2_TC15) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow]<br>• TC-051800 (BR4_TS2_TC16) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-051801 (BR4_TS2_TC17) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-051802 (BR4_TS2_TC18) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-051803 (BR4_TS2_TC19) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery]<br>• TC-051804 (BR4_TS2_TC20) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-051805 (BR4_TS2_TC21) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-051806 (BR4_TS2_TC22) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (EMV Response Data Segment returned) → approved<br>• TC-051808 (BR4_TS2_TC23) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-051809 (BR4_TS2_TC24) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-051810 (BR4_TS2_TC25) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with CVV Information (no match), result returned → approved<br>• TC-051888 (BR4_TS6_TC1) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return → approved (to confirm)<br>• TC-051889 (BR4_TS6_TC2) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-051891 (BR4_TS7_TC3) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return → approved (to confirm)<br>• TC-051892 (BR4_TS7_TC4) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-051904 (BR4_TS7_TC2) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return Prompt Code one byte over its documented maximum length (4) → declined<br>• TC-051905 (BR4_TS2_TC2) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture Required field Terminal Identifier sent empty → declined<br>• TC-051906 (BR4_TS1_TC1) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture Terminal Identifier one byte over its documented maximum length (22) → declined<br>• TC-051907 (BR4_TS7_TC1) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return Required field Terminal Identifier omitted → declined<br>• TC-051909 (BR4_TS1_TC2) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture Approval Number contains a character outside its character type (AN) → declined<br>• TC-051910 (BR4_TS2_TC1) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture Local Date and Local Time one byte over its documented maximum length (10) → declined

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 130 EMV data)<br>`D-EMV-003` · High

</td>
<td align="left" valign="top">

**EMV Chip Data Length is three digits and equals the number of bytes in EMV Chip Data, including its 2-byte table length. In the JSON hex rendering that is the number of hex characters divided by two.**<br><br>**Why this is a defect:** 2026-5 defines EMV Chip Data Length as the length of the following field, EMV Chip Data, which holds at most 999 bytes and is binary after its table length; each byte appears as two hex characters in the JSON.<br><br>**Effect:** The host reads as many bytes as the length announces. A length counting hex characters makes it read past the chip data into the next fields, so the EMV request cannot be parsed.<br><br>**Fix:** Set EMV Chip Data Length to the byte count of EMV Chip Data (hex characters divided by two) as three digits.<br><br>**Review:** ❌ confirmed - EMV Chip Data Length carries the hex character count instead of the byte length of the binary chip data (Elements 189/190, pp.477-478).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.477 (13-137)**, 13.2 Element 189 EMV Chip Data Length: "Identifies the length of the following field, EMV Chip Data, in an EMV transaction request and response." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=477>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.477 (13-137)**, 13.2 Element 189 EMV Chip Data Length: "Number: 189 Name: EMV Chip Data Length Character Type: N Maximum Length: 3 bytes Representation: Fixed length of three digits" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=477>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.478 (13-138)**, 13.2 Element 190 EMV Chip Data: "Character Type: ANSB Maximum Length: 999 bytes Representation: Variable length of 999 characters, preceded by three digit length indicator All fields after the table length are in binary format." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=478>)

</td>
<td align="left" valign="top">

**Worked example - TC-051762** (BR4_TS1_TC4) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / EMV_CONTACT; step 1 purchase (Transaction Type 0, entry mode 05) → EMV Financial Transaction Request<br>**Step 1 - purchase - EMV Financial Transaction Request** ([TD-TC-051762.json](<../../../17Brs_14_Dec/nyce_pinless_debit/test_data/TD-TC-051762.json>))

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
      "AccountNumber": "9999990651239531",
      "CardDiscretionaryBlockData": "281220120171859",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "517621",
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
      "EMVChipData": "01225F2A02084082025800950580000480009A032601139C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26084494A6E06FFCF1FC9F2701809F3303E0F0C89F34035E03029F3501229F3602E79D9F3704F4411B039F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

**What is wrong:** Step 1 **EMV Request Data Segment → EMVChipDataLength**<br>• **Actual** = `248` ❌<br>• **Expected** = 124 ✅<br>• **Corrected value** = `124`<br>• **Note**: EMV Chip Data has 248 hex characters = 124 bytes<br><br>**Check by hand:** [TD-TC-051762.json](<../../../17Brs_14_Dec/nyce_pinless_debit/test_data/TD-TC-051762.json>) → `/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipDataLength` → [PDF p.477](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=477>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 61 occurrences of D-EMV-003 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipDataLength</code></td><td><code>248</code></td><td>124</td><td>61</td><td>TC-051762, TC-051763, TC-051764, TC-051765, TC-051766, TC-051767, TC-051768, TC-051769, TC-051770, TC-051771, TC-051772, TC-051773, TC-051774, TC-051775, TC-051776, TC-051777, TC-051777 (step 2), TC-051778, TC-051778 (step 3), TC-051779, TC-051780, TC-051781, TC-051782, TC-051784, TC-051785, TC-051786, TC-051787, TC-051788, TC-051789, TC-051790, TC-051791, TC-051792, TC-051793, TC-051794, TC-051795, TC-051796, TC-051797, TC-051798, TC-051799, TC-051800, TC-051801, TC-051801 (step 2), TC-051802, TC-051802 (step 3), TC-051803, TC-051804, TC-051805, TC-051806, TC-051808, TC-051809, TC-051810, TC-051888, TC-051889, TC-051891, TC-051892, TC-051904, TC-051905, TC-051906, TC-051907, TC-051909, TC-051910</td></tr></tbody></table>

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

**57 test cases · 61 test data files** (50 positive / 7 negative)<br>**DEV status of these test cases:** `pending_sme` 57 · `needs_client_input` 57 · `requires_review` 51<br>**Example:** **TC-051762**<br>**Test case IDs:** TC-051762..TC-051782, TC-051784..TC-051806, TC-051808..TC-051810, TC-051888..TC-051889, TC-051891..TC-051892, TC-051904..TC-051907, TC-051909..TC-051910<br>

<details><summary>All 57 test cases (ID - name)</summary>

• **TC-051762** (BR4_TS1_TC4) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved (to confirm)<br>• TC-051763 (BR4_TS1_TC5) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved<br>• TC-051764 (BR4_TS1_TC6) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Currency Code Information → approved<br>• TC-051765 (BR4_TS1_TC7) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-051766 (BR4_TS1_TC8) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Customer Name → approved<br>• TC-051767 (BR4_TS1_TC9) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Terminal Capability Codes → approved<br>• TC-051768 (BR4_TS1_TC10) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-051769 (BR4_TS1_TC11) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Cardholder Language → approved<br>• TC-051770 (BR4_TS1_TC12) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture via the alternate path for Clerk ID → approved<br>• TC-051771 (BR4_TS1_TC13) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture via the alternate path for Sub Table ID "18" → approved<br>• TC-051772 (BR4_TS1_TC14) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture via the alternate path for Moneris Day End Bath Close Segment Format (Request) → approved<br>• TC-051773 (BR4_TS1_TC15) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (final-amount transaction with the table sent) → issuer_decides<br>• TC-051774 (BR4_TS1_TC16) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved<br>• TC-051775 (BR4_TS1_TC17) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow]<br>• TC-051776 (BR4_TS1_TC18) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-051777 (BR4_TS1_TC19) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-051778 (BR4_TS1_TC20) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-051779 (BR4_TS1_TC21) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery]<br>• TC-051780 (BR4_TS1_TC22) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-051781 (BR4_TS1_TC23) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-051782 (BR4_TS1_TC24) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (EMV Response Data Segment returned) → approved<br>• TC-051784 (BR4_TS1_TC25) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-051785 (BR4_TS1_TC26) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-051786 (BR4_TS1_TC27) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with CVV Information (no match), result returned → approved<br>• TC-051787 (BR4_TS2_TC3) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture → approved (to confirm)<br>• TC-051788 (BR4_TS2_TC4) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved<br>• TC-051789 (BR4_TS2_TC5) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Currency Code Information → approved<br>• TC-051790 (BR4_TS2_TC6) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-051791 (BR4_TS2_TC7) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Customer Name → approved<br>• TC-051792 (BR4_TS2_TC8) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Point-of-Service Terminal Capability Codes → approved<br>• TC-051793 (BR4_TS2_TC9) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-051794 (BR4_TS2_TC10) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Cardholder Language → approved<br>• TC-051795 (BR4_TS2_TC11) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture via the alternate path for Clerk ID → approved<br>• TC-051796 (BR4_TS2_TC12) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture via the alternate path for Sub Table ID "18" → approved<br>• TC-051797 (BR4_TS2_TC13) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture via the alternate path for Moneris Day End Bath Close Segment Format (Request) → approved<br>• TC-051798 (BR4_TS2_TC14) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved<br>• TC-051799 (BR4_TS2_TC15) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow]<br>• TC-051800 (BR4_TS2_TC16) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-051801 (BR4_TS2_TC17) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-051802 (BR4_TS2_TC18) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-051803 (BR4_TS2_TC19) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery]<br>• TC-051804 (BR4_TS2_TC20) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-051805 (BR4_TS2_TC21) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-051806 (BR4_TS2_TC22) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (EMV Response Data Segment returned) → approved<br>• TC-051808 (BR4_TS2_TC23) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-051809 (BR4_TS2_TC24) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-051810 (BR4_TS2_TC25) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with CVV Information (no match), result returned → approved<br>• TC-051888 (BR4_TS6_TC1) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return → approved (to confirm)<br>• TC-051889 (BR4_TS6_TC2) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-051891 (BR4_TS7_TC3) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return → approved (to confirm)<br>• TC-051892 (BR4_TS7_TC4) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-051904 (BR4_TS7_TC2) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return Prompt Code one byte over its documented maximum length (4) → declined<br>• TC-051905 (BR4_TS2_TC2) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture Required field Terminal Identifier sent empty → declined<br>• TC-051906 (BR4_TS1_TC1) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture Terminal Identifier one byte over its documented maximum length (22) → declined<br>• TC-051907 (BR4_TS7_TC1) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return Required field Terminal Identifier omitted → declined<br>• TC-051909 (BR4_TS1_TC2) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture Approval Number contains a character outside its character type (AN) → declined<br>• TC-051910 (BR4_TS2_TC1) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture Local Date and Local Time one byte over its documented maximum length (10) → declined

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 130 EMV data)<br>`D-EMV-008` · High

</td>
<td align="left" valign="top">

**The TLV items in EMV Chip Data include the Application Identifier (tag 9F06) or the Dedicated File Name (tag 84).**<br><br>**Why this is a defect:** 2026-5 states that, for the EMV transaction to be processed properly, the AID TLV (tag 9F06) or the Dedicated File Name (tag 84) must be included in EMV Chip Data.<br><br>**Effect:** Without an application identifier the host cannot process the EMV transaction properly, so the intended chip flow is not exercised.<br><br>**Fix:** Add a 9F06 or 84 TLV item for the card application to EMV Chip Data and update the lengths.<br><br>**Review:** ❌ confirmed - The PINless EMV request's EMV Chip Data has neither tag 9F06 nor tag 84; Element 190 (p.478) requires one of them for the EMV transaction to be processed properly, and 10.3.1 (p.106) makes POS PINless EMV transactions eligible only with the US Common Debit AID.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.478 (13-138)**, 13.2 Element 190 EMV Chip Data: "Note: For the EMV transaction to be processed properly, the Application ID (AID) TLV (tag 9F06) or Dedicated File Name (tag 84) must be included in Data Element No. 190 (EMV Chip Data)." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=478>)

</td>
<td align="left" valign="top">

**Worked example - TC-051762** (BR4_TS1_TC4) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / EMV_CONTACT; step 1 purchase (Transaction Type 0, entry mode 05) → EMV Financial Transaction Request<br>**Step 1 - purchase - EMV Financial Transaction Request** ([TD-TC-051762.json](<../../../17Brs_14_Dec/nyce_pinless_debit/test_data/TD-TC-051762.json>))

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
      "AccountNumber": "9999990651239531",
      "CardDiscretionaryBlockData": "281220120171859",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "517621",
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
      "EMVChipData": "01225F2A02084082025800950580000480009A032601139C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26084494A6E06FFCF1FC9F2701809F3303E0F0C89F34035E03029F3501229F3602E79D9F3704F4411B039F41030128509F530152",  // ❌ ACTUAL "01225F2A02084082025800950580000480009A032601139C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26084494A6E06FFCF1FC9F2701809F3303E0F0C89F34035E03029F3501229F3602E79D9F3704F4411B039F41030128509F530152" → ✅ EXPECTED: tag 9F06 or 84 present  [D-EMV-008]
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

**What is wrong:** Step 1 **EMV Request Data Segment → EMVChipData**<br>• **Actual** = `01225F2A02084082025800950580000480009A032601139C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26084494A6E06FFCF1FC9F2701809F3303E0F0C89F34035E03029F3501229F3602E79D9F3704F4411B039F41030128509F530152` ❌<br>• **Expected** = tag 9F06 or 84 present ✅<br>• **Note**: tags present: 5F2A,82,95,9A,9C,9F02,9F03,9F10,9F1A,9F1E,9F26,9F27,9F33,9F34,9F35,9F36,9F37,9F41,9F53<br><br>**Check by hand:** [TD-TC-051762.json](<../../../17Brs_14_Dec/nyce_pinless_debit/test_data/TD-TC-051762.json>) → `/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData` → [PDF p.478](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=478>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 61 occurrences of D-EMV-008 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601019C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26083CB27CD7C49A3FBF9F2701809F3303E0F0C89F34035E03029F3501229F360296409F3704834D36F99F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-051779</td></tr><tr><td>2</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601019C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608AB83FCFFD15960E89F2701809F3303E0F0C89F34035E03029F3501229F36025C2F9F37047C53A0789F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-051794</td></tr><tr><td>3</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601019C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608DFF2A0CC64EADA679F2701809F3303E0F0C89F34035E03029F3501229F3602B4AB9F3704186E25439F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-051798</td></tr><tr><td>4</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601029C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260895D72A5A1B6D544B9F2701809F3303E0F0C89F34035E03029F3501229F36024EE39F3704B3A2ADDA9F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-051906</td></tr><tr><td>5</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601039C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608519087CD5B5857E09F2701809F3303E0F0C89F34035E03029F3501229F360209589F37044BB394089F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-051778 (step 3)</td></tr><tr><td>6</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601049C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26082D3D44C6692F740A9F2701809F3303E0F0C89F34035E03029F3501229F36026F6A9F3704CA6E9D2D9F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-051767</td></tr><tr><td>7</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601049C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608E5B970A469A712C99F2701809F3303E0F0C89F34035E03029F3501229F36024C289F3704FDF955729F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-051790</td></tr><tr><td>8</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601049C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608EC42FEFFCCB7C6ED9F2701809F3303E0F0C89F34035E03029F3501229F36022B059F3704965C93649F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-051766</td></tr><tr><td>9</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601069C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260831661B9AADEA60109F2701809F3303E0F0C89F34035E03029F3501229F3602643E9F3704807668C79F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-051802</td></tr><tr><td>10</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601069C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260836B30854CDB80E9F9F2701809F3303E0F0C89F34035E03029F3501229F360255189F370452723DE49F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-051774</td></tr><tr><td>11</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601069C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608BB4178B0B37FBFFA9F2701809F3303E0F0C89F34035E03029F3501229F3602875D9F3704951EF7149F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-051810</td></tr><tr><td>12</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601069C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608CA2B9FB2B337C7DD9F2701809F3303E0F0C89F34035E03029F3501229F36025AF09F370419ED95EC9F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-051787</td></tr><tr><td>13</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601099C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260872A41CE15F3624C59F2701809F3303E0F0C89F34035E03029F3501229F3602AE2F9F3704CA4FAB699F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-051796</td></tr><tr><td>14</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601109C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26082480D4FBEB6A5A939F2701809F3303E0F0C89F34035E03029F3501229F36020FF29F37045BB3A8B89F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-051769</td></tr><tr><td>15</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601119C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26088601F5D309B082959F2701809F3303E0F0C89F34035E03029F3501229F3602DAD69F3704FFE66EAD9F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-051765</td></tr><tr><td>16</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601129C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260801AD9CBE57A0DAFC9F2701809F3303E0F0C89F34035E03029F3501229F360284539F37048012F2AD9F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-051793</td></tr><tr><td>17</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601129C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26083E988F91D4C35D389F2701809F3303E0F0C89F34035E03029F3501229F36021F099F3704A050969A9F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-051802 (step 3)</td></tr><tr><td>18</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601129C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608537624207918C7169F2701809F3303E0F0C89F34035E03029F3501229F360237029F370443CD43199F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-051907</td></tr><tr><td>19</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601129C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26089E31B3A05CB6FC9F9F2701809F3303E0F0C89F34035E03029F3501229F3602BF209F3704AC7C04BE9F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-051771</td></tr><tr><td>20</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601139C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608013D62CBFC178D329F2701809F3303E0F0C89F34035E03029F3501229F360290EE9F3704D111E0E09F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-051806</td></tr><tr><td>21</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601139C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26084494A6E06FFCF1FC9F2701809F3303E0F0C89F34035E03029F3501229F3602E79D9F3704F4411B039F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-051762</td></tr><tr><td>22</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601139C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608653037863A28A5F39F2701809F3303E0F0C89F34035E03029F3501229F3602ABD09F3704B220CEF99F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-051791</td></tr><tr><td>23</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601139C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608D3BA499B19815E7B9F2701809F3303E0F0C89F34035E03029F3501229F3602960D9F370468C69CB09F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-051777</td></tr><tr><td>24</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601139C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608D8ADA0FFCD277D6C9F2701809F3303E0F0C89F34035E03029F3501229F360232E39F3704AFD639969F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-051776</td></tr><tr><td>25</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601149C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608591C724C51EC93EF9F2701809F3303E0F0C89F34035E03029F3501229F36023B2E9F3704E40B4A799F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-051799</td></tr><tr><td>26</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601149C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260872996FBCF241C3E39F2701809F3303E0F0C89F34035E03029F3501229F360235009F37046064245E9F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-051795</td></tr><tr><td>27</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601149C01209F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608191D02E2BB0C5E1B9F2701809F3303E0F0C89F34035E03029F3501229F360291839F370431C661429F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-051888</td></tr><tr><td>28</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601159C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26080A01028E77BB0B029F2701809F3303E0F0C89F34035E03029F3501229F360271369F3704C3F163EA9F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-051805</td></tr><tr><td>29</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601159C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26084202880FD07872D19F2701809F3303E0F0C89F34035E03029F3501229F3602E7B59F370430D638709F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-051780</td></tr><tr><td>30</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601159C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608B56292C480E6BA029F2701809F3303E0F0C89F34035E03029F3501229F360254A69F3704C83EE8D99F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-051778</td></tr><tr><td>31</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601159C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608B884FDA3672441E49F2701809F3303E0F0C89F34035E03029F3501229F36027A649F370431D5190E9F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-051782</td></tr><tr><td>32</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601169C01009F02060000000007509F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608BFD8BB52773C41939F2701809F3303E0F0C89F34035E03029F3501229F3602CAE99F370418C335A69F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-051801 (step 2)</td></tr><tr><td>33</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601169C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608379BD6C96304FC6E9F2701809F3303E0F0C89F34035E03029F3501229F3602D9CD9F3704B5A6FCC59F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-051785</td></tr><tr><td>34</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601179C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26080F99BF0FB405B99F9F2701809F3303E0F0C89F34035E03029F3501229F3602BD3E9F3704FEFE6F4F9F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-051808</td></tr><tr><td>35</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601179C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608594F855DDC9C0CDA9F2701809F3303E0F0C89F34035E03029F3501229F360247F49F37045B36FD1A9F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-051784</td></tr><tr><td>36</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601179C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608D063A9B3FDC4463C9F2701809F3303E0F0C89F34035E03029F3501229F3602F2DB9F370414184EAA9F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-051773</td></tr><tr><td>37</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601189C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608058997BF53CACBCC9F2701809F3303E0F0C89F34035E03029F3501229F360294559F370486328D609F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-051772</td></tr><tr><td>38</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601189C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26083221A7EAA44A99169F2701809F3303E0F0C89F34035E03029F3501229F3602A5E49F37045F3979A59F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-051800</td></tr><tr><td>39</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601199C01009F02060000000007509F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608B88DA54C9ADE13ED9F2701809F3303E0F0C89F34035E03029F3501229F360241FF9F370494A22A149F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-051777 (step 2)</td></tr><tr><td>40</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601199C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260828CDD86782ED8AC59F2701809F3303E0F0C89F34035E03029F3501229F3602BA359F37046FA103D89F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-051797</td></tr><tr><td>41</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601199C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260846DD3B0E8AB7D4889F2701809F3303E0F0C89F34035E03029F3501229F36020DE09F37044DC636769F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-051775</td></tr><tr><td>42</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601199C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608933A2C47C2A040559F2701809F3303E0F0C89F34035E03029F3501229F36025A109F3704BCB096439F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-051768</td></tr><tr><td>43</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601209C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26085727D3CB04E9095B9F2701809F3303E0F0C89F34035E03029F3501229F3602A14C9F3704B71353619F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-051904</td></tr><tr><td>44</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601209C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26088D45C65C4B794C909F2701809F3303E0F0C89F34035E03029F3501229F3602A7399F370448800CE09F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-051781</td></tr><tr><td>45</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601209C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608A8C79C12806729BE9F2701809F3303E0F0C89F34035E03029F3501229F3602183E9F370417E6D87C9F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-051809</td></tr><tr><td>46</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601209C01209F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608200844C0837922429F2701809F3303E0F0C89F34035E03029F3501229F360247249F370418B807A29F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-051892</td></tr><tr><td>47</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601219C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26082D26AC8A8EAC34F39F2701809F3303E0F0C89F34035E03029F3501229F3602EFB39F3704471746C89F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-051789</td></tr><tr><td>48</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601219C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608928645401DF39E399F2701809F3303E0F0C89F34035E03029F3501229F3602EBA89F37042513EB1A9F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-051801</td></tr><tr><td>49</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601219C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608FC17DD086B31905E9F2701809F3303E0F0C89F34035E03029F3501229F3602CF5E9F3704B8C8ED9E9F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-051763</td></tr><tr><td>50</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601229C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260819A3BD0E305E26959F2701809F3303E0F0C89F34035E03029F3501229F360209A59F370488EA4B579F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-051788</td></tr><tr><td>51</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601229C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260847CB2B43F30A03DE9F2701809F3303E0F0C89F34035E03029F3501229F3602BFCC9F37040D59574A9F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-051909</td></tr><tr><td>52</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601229C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260855A6C7D529178D5C9F2701809F3303E0F0C89F34035E03029F3501229F3602F75A9F37042ACDE4E59F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-051786</td></tr><tr><td>53</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601249C01209F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26082064787DF00E690A9F2701809F3303E0F0C89F34035E03029F3501229F3602FFAA9F37044BBB5DA99F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-051891</td></tr><tr><td>54</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601259C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260891191C3B37C208FE9F2701809F3303E0F0C89F34035E03029F3501229F3602733A9F37047D38872E9F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-051803</td></tr><tr><td>55</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601259C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608CC57F3B3675878339F2701809F3303E0F0C89F34035E03029F3501229F360245169F3704B2629D1F9F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-051792</td></tr><tr><td>56</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601259C01209F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608EBD52B978315C6DB9F2701809F3303E0F0C89F34035E03029F3501229F36020BB59F37040CBDA80D9F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-051889</td></tr><tr><td>57</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601279C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608188A18D098ACC41B9F2701809F3303E0F0C89F34035E03029F3501229F36025D309F37048E84A2049F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-051905</td></tr><tr><td>58</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601279C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260861AD75DEC3B224759F2701809F3303E0F0C89F34035E03029F3501229F36029B029F37049605FF5B9F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-051764</td></tr><tr><td>59</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601279C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26088A8E2BB47DA717149F2701809F3303E0F0C89F34035E03029F3501229F3602BF659F37048C6C93D29F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-051804</td></tr><tr><td>60</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601279C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608C7797E273CCA8A5A9F2701809F3303E0F0C89F34035E03029F3501229F360275E69F3704081A9CFF9F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-051770</td></tr><tr><td>61</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601279C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608CAAE030D1F31C3789F2701809F3303E0F0C89F34035E03029F3501229F3602EED59F370417BF82B99F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-051910</td></tr></tbody></table>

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

**4 test cases · 0 test data files** (4 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 4 · `requires_review` 4<br>**Example:** **TC-051838**<br>**Test case IDs:** TC-051838..TC-051841<br>

<details><summary>All 4 test cases (ID - name)</summary>

• **TC-051838** (BR4_TS3_TC21) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS Magnetic Stripe Authorization Only (support to confirm) → outcome awaits SME<br>• TC-051839 (BR4_TS3_TC22) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-051840 (BR4_TS3_TC23) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry (support to confirm) → outcome awaits SME<br>• TC-051841 (BR4_TS3_TC24) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME

</details>

</td>
<td align="left" valign="top">

**Test design defect**<br>(Card program support)<br>`D-PRG-010` · High

</td>
<td align="left" valign="top">

**Test cases for PINless POS Debit card processing use only the transaction types 2026-5 lists as supported for it.**<br><br>**Why this is a defect:** 2026-5 lists the transaction types supported for PINless POS Debit card processing; the declared legs use a type outside that list.<br><br>**Effect:** The test case can never run as designed on the BUYPASS platform; its expected outcome cannot be verified.<br><br>**Fix:** Remove the test case or redesign it with a supported transaction type (or as a negative test that expects the decline).<br><br>**Review:** ❌ confirmed - The declared transaction type is not one that 10.3.2 (p.106) supports for PINless POS Debit card processing: Purchase, Merchandise Return/Refund and Time-out Reversal.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.106 (10-27)**, 10.3.2 Supported Transaction Types: "The following point-of-sale transactions are supported for PINless POS Debit card processing:" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=106>)

</td>
<td align="left" valign="top">

**Worked example - TC-051838** (BR4_TS3_TC21) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS Magnetic Stripe Authorization Only (support to confirm) → outcome awaits SME*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 auth_only (Transaction Type 3, entry mode 90) → Financial Transaction Request<br>**Test case record (test_cases.jsonl → /tx_legs/0):**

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

<br>**Step 1 - auth_only - Financial Transaction Request** ([TD-TC-051838.json](<../../../17Brs_14_Dec/nyce_pinless_debit/test_data/TD-TC-051838.json>))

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
      "AccountNumber": "9999992400844363",
      "CardDiscretionaryBlockData": "270810114939994",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "518381",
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

**What is wrong:** `/tx_legs/0/code`<br>• **Actual** = `3` ❌<br>• **Expected** = a transaction type supported for PINless POS Debit card processing ✅<br>• **Note**: step 1 (auth_only): POS Authorization Only<br><br>**Check by hand:** [test_cases.jsonl](<../../../17Brs_14_Dec/nyce_pinless_debit/test_cases/test_cases.jsonl>) → `/tx_legs/0/code` → [PDF p.106](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=106>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 4 occurrences of D-PRG-010 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/tx_legs/0/code</code></td><td><code>3</code></td><td>a transaction type supported for PINless POS Debit card processing</td><td>1</td><td>TC-051838</td></tr><tr><td>2</td><td><code>/tx_legs/0/code</code></td><td><code>A</code></td><td>a transaction type supported for PINless POS Debit card processing</td><td>1</td><td>TC-051841</td></tr><tr><td>3</td><td><code>/tx_legs/0/code</code></td><td><code>B</code></td><td>a transaction type supported for PINless POS Debit card processing</td><td>1</td><td>TC-051839</td></tr><tr><td>4</td><td><code>/tx_legs/0/code</code></td><td><code>E</code></td><td>a transaction type supported for PINless POS Debit card processing</td><td>1</td><td>TC-051840</td></tr></tbody></table>

</details>

---

## Defect 4: Universal Unique Identifier (Table 029) sent on a transaction that never received one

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

**5 test cases · 5 test data files** (5 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 5 · `needs_client_input` 2 · `requires_review` 5<br>**Example:** **TC-051784**<br>**Test case IDs:** TC-051784, TC-051808, TC-051834, TC-051862, TC-051885<br>

<details><summary>All 5 test cases (ID - name)</summary>

• **TC-051784** (BR4_TS1_TC25) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-051808 (BR4_TS2_TC23) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-051834 (BR4_TS3_TC18) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-051862 (BR4_TS4_TC15) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-051885 (BR4_TS5_TC15) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-054` · Medium

</td>
<td align="left" valign="top">

**Table 029 carries the UUID the host returned for the original transaction; it is sent only on subsequent transactions of such an original.**<br><br>**Why this is a defect:** 2026-5 allows Table 029 if, and only if, the original received a UUID, which the host returns only when the merchant sent Table 028 = Y.<br><br>**Effect:** The request quotes a UUID the host never issued (the same value in every BR), so the host cannot match it.<br><br>**Fix:** Remove Table 029 from initial requests; on a follow-up, send it only as a runtime link to the UUID returned for an original that sent Table 028 = Y.<br><br>**Review:** ❌ confirmed - Table 029 carries one constant UUID on initial transactions although p.567 allows it only on subsequent transactions whose original received a UUID (requested with Table 028 = Y).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.567 (I-18)**, Appendix I Universal Unique Identifier (Table 029): "This table must be sent on subsequent transactions if, and only if, the original transaction received a UUID in Segment 112, Table 027." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=567>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.567 (I-18)**, Appendix I Use Unique ID (Table 028): "The Universal Unique Identifier is returned in the response if a merchant sends the Use Unique Identifier with value ‘Y’." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=567>)

</td>
<td align="left" valign="top">

**Worked example - TC-051784** (BR4_TS1_TC25) · Positive · response_check<br>**Name:** *BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Universal Unique Identifier, response table checked → approved*<br>**Test case design:** PURCHASE / EMV_CONTACT; step 1 purchase (Transaction Type 0, entry mode 05) → EMV Financial Transaction Request<br>**Step 1 - purchase - EMV Financial Transaction Request** ([TD-TC-051784.json](<../../../17Brs_14_Dec/nyce_pinless_debit/test_data/TD-TC-051784.json>))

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
      "AccountNumber": "9999990651239531",
      "CardDiscretionaryBlockData": "281220120171859",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "517841",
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
      "EMVChipData": "01225F2A02084082025800950580000480009A032601179C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608594F855DDC9C0CDA9F2701809F3303E0F0C89F34035E03029F3501229F360247F49F37045B36FD1A9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformation**<br>• **Actual** = `51TRQLSPF7KFX8TM9RTT5WJ2XSMRIT3ASMKCRB0OG` ❌<br>• **Expected** = no Table 029 - only on a subsequent transaction whose original received a UUID (requested with Table 028 = Y) ✅<br>• **Note**: step 1: no earlier step requested a UUID with Table 028<br><br>**Check by hand:** [TD-TC-051784.json](<../../../17Brs_14_Dec/nyce_pinless_debit/test_data/TD-TC-051784.json>) → `/EMV Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/4/VariableInformation` → [PDF p.567](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=567>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 5 occurrences of D-VI-054 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/EMV Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/4/VariableInformation</code></td><td><code>51TRQLSPF7KFX8TM9RTT5WJ2XSMRIT3ASMKCRB0OG</code></td><td>no Table 029 - only on a subsequent transaction whose original received a UUID (requested with Table 028 = Y)</td><td>2</td><td>TC-051784, TC-051808</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/3/VariableInformation</code></td><td><code>51TRQLSPF7KFX8TM9RTT5WJ2XSMRIT3ASMKCRB0OG</code></td><td>no Table 029 - only on a subsequent transaction whose original received a UUID (requested with Table 028 = Y)</td><td>3</td><td>TC-051834, TC-051862, TC-051885</td></tr></tbody></table>

</details>

---

## Defect 5: Fraud Enhanced Data (Table 039) is not a valid DDMMCCYY date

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

**4 test cases · 4 test data files** (4 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 4 · `needs_client_input` 4 · `requires_review` 4<br>**Example:** **TC-051768**<br>**Test case IDs:** TC-051768, TC-051817, TC-051848, TC-051871<br>

<details><summary>All 4 test cases (ID - name)</summary>

• **TC-051768** (BR4_TS1_TC10) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-051817 (BR4_TS3_TC6) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-051848 (BR4_TS4_TC5) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-051871 (BR4_TS5_TC5) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-034` · Medium

</td>
<td align="left" valign="top">

**Table 039 data must be 8 digits forming a real calendar date in DDMMCCYY order.**<br><br>**Why this is a defect:** Appendix I defines Fraud Enhanced Data as an 8-byte field holding the last registered user profile change date and states that it must be in DDMMCCYY format.<br><br>**Effect:** A value that is not a valid date cannot be used for fraud scoring, so the network may reject the field.<br><br>**Fix:** Send a real date in DDMMCCYY form (for example 15012025) and keep Variable Information Length 008.<br><br>**Review:** ❌ confirmed - Table 039 value is not a valid DDMMCCYY date (p.583).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.582 (I-33)**, Appendix I Variable Information Data Layouts - Fraud Enhanced Data (Table 039): "Fixed length of 8 bytes." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=582>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.583 (I-34)**, Appendix I Variable Information Data Layouts - Fraud Enhanced Data (Table 039): "Last registered user profile change date. It must be in DDMMCCYY format." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=583>)

</td>
<td align="left" valign="top">

**Worked example - TC-051768** (BR4_TS1_TC10) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Fraud Enhanced Data → approved*<br>**Test case design:** PURCHASE / EMV_CONTACT; step 1 purchase (Transaction Type 0, entry mode 05) → EMV Financial Transaction Request<br>**Step 1 - purchase - EMV Financial Transaction Request** ([TD-TC-051768.json](<../../../17Brs_14_Dec/nyce_pinless_debit/test_data/TD-TC-051768.json>))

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
      "AccountNumber": "9999990651239531",
      "CardDiscretionaryBlockData": "281220120171859",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "517681",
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
          "VariableInformation": "28837664"  // ❌ ACTUAL "28837664" → ✅ EXPECTED: valid DDMMCCYY date  [D-VI-034]
        }
      ]
    },
    "EMV Request Data Segment": {
      "SegmentType": "130",
      "SegmentLength": "0178",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "",
      "EMVChipDataLength": "248",
      "EMVChipData": "01225F2A02084082025800950580000480009A032601199C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608933A2C47C2A040559F2701809F3303E0F0C89F34035E03029F3501229F36025A109F3704BCB096439F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformation**<br>• **Actual** = `28837664` ❌<br>• **Expected** = valid DDMMCCYY date ✅<br>• **Note**: Table 039: '28837664' is not a valid DDMMCCYY date<br><br>**Check by hand:** [TD-TC-051768.json](<../../../17Brs_14_Dec/nyce_pinless_debit/test_data/TD-TC-051768.json>) → `/EMV Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/4/VariableInformation` → [PDF p.582](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=582>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 4 occurrences of D-VI-034 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/EMV Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/4/VariableInformation</code></td><td><code>28837664</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-051768</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/3/VariableInformation</code></td><td><code>57662822</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-051871</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/3/VariableInformation</code></td><td><code>63731857</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-051817</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/3/VariableInformation</code></td><td><code>91172757</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-051848</td></tr></tbody></table>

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

**25 test cases · 35 test data files** (25 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 25 · `needs_client_input` 13 · `requires_review` 25<br>**Example:** **TC-051775**<br>**Test case IDs:** TC-051775..TC-051776, TC-051778..TC-051780, TC-051799..TC-051800, TC-051802..TC-051804, TC-051825..TC-051826, TC-051828..TC-051830, TC-051853..TC-051854, TC-051856..TC-051858, TC-051876..TC-051877, TC-051879..TC-051881<br>

<details><summary>All 25 test cases (ID - name)</summary>

• **TC-051775** (BR4_TS1_TC17) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow]<br>• TC-051776 (BR4_TS1_TC18) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-051778 (BR4_TS1_TC20) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-051779 (BR4_TS1_TC21) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery]<br>• TC-051780 (BR4_TS1_TC22) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-051799 (BR4_TS2_TC15) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow]<br>• TC-051800 (BR4_TS2_TC16) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-051802 (BR4_TS2_TC18) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-051803 (BR4_TS2_TC19) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery]<br>• TC-051804 (BR4_TS2_TC20) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-051825 (BR4_TS3_TC11) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow]<br>• TC-051826 (BR4_TS3_TC12) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-051828 (BR4_TS3_TC14) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-051829 (BR4_TS3_TC15) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery]<br>• TC-051830 (BR4_TS3_TC16) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-051853 (BR4_TS4_TC7) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] (support to confirm)<br>• TC-051854 (BR4_TS4_TC8) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-051856 (BR4_TS4_TC10) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-051857 (BR4_TS4_TC11) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] (support to confirm)<br>• TC-051858 (BR4_TS4_TC12) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-051876 (BR4_TS5_TC7) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] (support to confirm)<br>• TC-051877 (BR4_TS5_TC8) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-051879 (BR4_TS5_TC10) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-051880 (BR4_TS5_TC11) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] (support to confirm)<br>• TC-051881 (BR4_TS5_TC12) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Follow-on / lifecycle step)<br>`D-LIF-016` · Low

</td>
<td align="left" valign="top">

**A time-out reversal should carry the terminal Local Date and Local Time.**<br><br>**Why this is a defect:** ATL105 2026-5 Element 49 says merchants should also send terminal local date and time for Time-out Reversal transactions.<br><br>**Effect:** The host cannot pass the reversal's local date and time to the card association.<br><br>**Fix:** Populate Local Date and Local Time (MMDDYYHHMM) on the time-out reversal step.<br><br>**Review:** ❌ confirmed - The PINless time-out reversal leaves Local Date and Local Time empty; Element 49 (p.388) says merchants should also send the terminal local date and time for Time out Reversal transactions, as BUYPASS otherwise cannot send it to the associations, and 10.3.2 (p.106) lists the Time-out Reversal as a supported PINless POS Debit transaction.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.388 (13-48)**, 13.2 Element 49 Local Date and Local Time: "The local date and local time is only sent in a POS and CAT Capture transaction. Merchant should also send terminal local date and time for Debit Cancellation and Time out Reversal transactions." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=388>)

</td>
<td align="left" valign="top">

**Worked example - TC-051775** (BR4_TS1_TC17) · Positive · valid_flow<br>**Name:** *BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow]*<br>**Test case design:** PURCHASE / EMV_CONTACT; step 1 purchase (Transaction Type 0, entry mode 05) → EMV Financial Transaction Request; step 2 timeout_reversal (Transaction Type Z, entry mode 05) → Financial Transaction Request<br>**Step 1 - purchase - EMV Financial Transaction Request** ([TD-TC-051775.step1.purchase.json](<../../../17Brs_14_Dec/nyce_pinless_debit/test_data/TD-TC-051775.step1.purchase.json>))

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
      "AccountNumber": "9999995889330150",
      "CardDiscretionaryBlockData": "291120160688723",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "517751",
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
      "EMVChipData": "01225F2A02084082025800950580000480009A032601199C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260846DD3B0E8AB7D4889F2701809F3303E0F0C89F34035E03029F3501229F36020DE09F37044DC636769F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

<br>**Step 2 - timeout_reversal - Financial Transaction Request** ([TD-TC-051775.step2.timeout-reversal.json](<../../../17Brs_14_Dec/nyce_pinless_debit/test_data/TD-TC-051775.step2.timeout-reversal.json>))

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
      "AccountNumber": "9999995889330150",
      "CardDiscretionaryBlockData": "291120160688723",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "517751",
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

**What is wrong:** Step 2 **Standard Message Data Segment → LocalDateandLocalTime**<br>• **Actual** = `(empty)` ❌<br>• **Expected** = the terminal local date and time (MMDDYYHHMM) ✅<br>• **Note**: time-out reversal at step 2<br><br>**Check by hand:** [TD-TC-051775.step2.timeout-reversal.json](<../../../17Brs_14_Dec/nyce_pinless_debit/test_data/TD-TC-051775.step2.timeout-reversal.json>) → `/Financial Transaction Request/Standard Message Data Segment/LocalDateandLocalTime` → [PDF p.388](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=388>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 35 occurrences of D-LIF-016 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/LocalDateandLocalTime</code></td><td><code>(empty)</code></td><td>the terminal local date and time (MMDDYYHHMM)</td><td>35</td><td>TC-051775 (step 2), TC-051776 (step 2), TC-051778 (step 2), TC-051779 (step 2), TC-051780 (step 2), TC-051780 (step 3), TC-051780 (step 4), TC-051799 (step 2), TC-051800 (step 2), TC-051802 (step 2), TC-051803 (step 2), TC-051804 (step 2), TC-051804 (step 3), TC-051804 (step 4), TC-051825 (step 2), TC-051826 (step 2), TC-051828 (step 2), TC-051829 (step 2), TC-051830 (step 2), TC-051830 (step 3), TC-051830 (step 4), TC-051853 (step 2), TC-051854 (step 2), TC-051856 (step 2), TC-051857 (step 2), TC-051858 (step 2), TC-051858 (step 3), TC-051858 (step 4), TC-051876 (step 2), TC-051877 (step 2), TC-051879 (step 2), TC-051880 (step 2), TC-051881 (step 2), TC-051881 (step 3), TC-051881 (step 4)</td></tr></tbody></table>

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

**1 test cases · 0 test data files** (0 positive / 1 negative)<br>**DEV status of these test cases:** `pending_sme` 1 · `requires_review` 1<br>**Example:** **TC-051897**<br>**Test case IDs:** TC-051897<br>

<details><summary>All 1 test cases (ID - name)</summary>

• **TC-051897** (BR4_TS8_TC3) - BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return (not supported for this card) → declined (to confirm)

</details>

</td>
<td align="left" valign="top">

**Test design defect**<br>(Test case design)<br>`D-DSN-002` · Low

</td>
<td align="left" valign="top">

**A step's declared message (request name or Appendix G transaction type name) must match the message and Transaction Type code sent for that step.**<br><br>**Why this is a defect:** 2026-5 Appendix G gives each Transaction Type code one name; a step labelled with another code's name misdescribes the request.<br><br>**Effect:** Readers and reports describe the step as a different transaction from the one sent.<br><br>**Fix:** Rename the step's message to the request name or the Appendix G name of the Transaction Type code actually sent.<br><br>**Review:** ❌ confirmed - The step label names a different transaction than the Transaction Type actually sent (Appendix G, pp.545-546).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.545 (G-1)**, Appendix G Valid Transaction Type Codes: "The Transaction Type code (one character) identifies the type of transaction being processed." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=545>)

</td>
<td align="left" valign="top">

**Worked example - TC-051897** (BR4_TS8_TC3) · Negative · single_rule_broken · negative class business_rule<br>**Name:** *BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return (not supported for this card) → declined (to confirm)*<br>**Test case design:** RETURN / MAGSTRIPE; step 1 return (Transaction Type 7, entry mode 90) → Financial Transaction Request; step 2 void_return (Transaction Type U, entry mode 90) → Financial Transaction Request<br>**Test case record (test_cases.jsonl → /tx_legs/1):**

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

<br>**Step 1 - return - Financial Transaction Request** ([TD-TC-051897.step1.return.json](<../../../17Brs_14_Dec/nyce_pinless_debit/test_data/TD-TC-051897.step1.return.json>))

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
      "AccountNumber": "9999998526730857",
      "CardDiscretionaryBlockData": "290410179731760",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "518971",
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

<br>**Step 2 - void_return - Financial Transaction Request** ([TD-TC-051897.step2.void-return.json](<../../../17Brs_14_Dec/nyce_pinless_debit/test_data/TD-TC-051897.step2.void-return.json>))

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
      "AccountNumber": "9999998526730857",
      "CardDiscretionaryBlockData": "290410179731760",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "518971",
      "ApprovalNumber": "3IMZCX",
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

**What is wrong:** `/tx_legs/1/message`<br>• **Actual** = `Purchase Reversal` ❌<br>• **Expected** = Void of a Merchandise Return ✅<br>• **Corrected value** = `Void of a Merchandise Return`<br>• **Note**: label names Appendix G code(s) 8 but the request sends U<br><br>**Check by hand:** [test_cases.jsonl](<../../../17Brs_14_Dec/nyce_pinless_debit/test_cases/test_cases.jsonl>) → `/tx_legs/1/message` → [PDF p.545](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=545>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 1 occurrences of D-DSN-002 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/tx_legs/1/message</code></td><td><code>Purchase Reversal</code></td><td>Void of a Merchandise Return</td><td>1</td><td>TC-051897 (step 2)</td></tr></tbody></table>

</details>

---

## Not defects (recorded, not counted)

• 1 candidate(s) not reported: intended violation of a negative test class<br>• 2 candidate(s) not reported: declared negative-test target (field)<br>• 1 candidate(s) not reported: declared negative-test target (segment)<br>• 61 candidate(s) not reported: stand-in or runtime-linked value judged on format only

Generated by atl105-request-validation 0.1.0 · rule book `EE63F5B207B0` · run `R20261214T144243Z` · 2026-12-14 14:51 UTC
