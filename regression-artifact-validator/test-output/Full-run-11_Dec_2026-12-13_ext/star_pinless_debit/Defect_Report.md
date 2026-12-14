# Full-run-11_Dec - star_pinless_debit (BR11 BUYPASS ATL105 STAR PINless POS Debit): Defect Sheet - confirmed request-level defects (Spec BUYPASS_Platform_ATL105_Message 2026-5)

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

[Full-run-11_Dec/star_pinless_debit](<../../../Full-run-11_Dec/star_pinless_debit>) - BR `star_pinless_debit` (BR11 BUYPASS ATL105 STAR PINless POS Debit, build `full-atl105-89f90a09b4`), validated only from this run's own files

</td>
</tr>
<tr>
<td align="left" valign="top">

Test cases / test data

</td>
<td align="left" valign="top">

177 TCs (163 positive / 14 negative; 46 multi-step) · 0 test data files · 75 scenarios · 1 BR

</td>
</tr>
<tr>
<td align="left" valign="top">

DEV status of the test cases

</td>
<td align="left" valign="top">

Every test case was validated, whatever its DEV status. **status:** `pending_sme` 177; **status_reasons:** `pending_sme` 177 · `needs_client_input` 177 · `requires_review` 171 (of 177 test cases). A DEV status is not itself reported as a defect; the defects in this sheet are in 163 of these test cases (status_reasons: `pending_sme` 163 · `needs_client_input` 163 · `requires_review` 163).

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

Rules on 100%: 0/0 test data files and 177/177 test cases evaluated by 142 rules; AI review: 7/7 failure patterns reviewed; 177 test case(s) have no test data file (readiness, not reported)

</td>
</tr>
<tr>
<td align="left" valign="top">

Result

</td>
<td align="left" valign="top">

**2 defects** (0 test data · 2 test design · 0 BR / scenario) in 163 test cases and 0 test data files; High 2 · Medium 0 · Low 0. The `D-` numbers are the same in the consolidated sheet, where a defect found in several BRs is listed once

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
<tr><td>1</td><td><code>D-PRG-011</code> PINless POS Debit test case requests cash back</td><td>Test design defect</td><td>High</td><td>163</td><td>0</td></tr>
<tr><td>2</td><td><code>D-PRG-010</code> Transaction type not supported for PINless POS Debit card processing</td><td>Test design defect</td><td>High</td><td>6</td><td>0</td></tr>
</tbody>
</table>

---

## Defect 1: PINless POS Debit test case requests cash back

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

**163 test cases · 0 test data files** (163 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 163 · `needs_client_input` 163 · `requires_review` 163<br>**Example:** **TC-005129**<br>**Test case IDs:** TC-005129..TC-005142, TC-005144..TC-005154, TC-005156..TC-005184, TC-005186..TC-005205, TC-005207..TC-005216, TC-005218..TC-005252, TC-005254..TC-005281, TC-005283..TC-005289, TC-005291..TC-005293, TC-005295..TC-005296, TC-005299..TC-005300, TC-005302..TC-005303<br>

<details><summary>All 163 test cases (ID - name)</summary>

• **TC-005129** (BR11_TS1_TC4) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved (to confirm)<br>• TC-005130 (BR11_TS1_TC5) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved<br>• TC-005131 (BR11_TS1_TC6) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Currency Code Information → approved<br>• TC-005132 (BR11_TS1_TC7) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-005133 (BR11_TS1_TC8) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Customer Name → approved<br>• TC-005134 (BR11_TS1_TC9) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Terminal Capability Codes → approved<br>• TC-005135 (BR11_TS1_TC10) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-005136 (BR11_TS1_TC11) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Cardholder Language → approved<br>• TC-005137 (BR11_TS1_TC12) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture via the alternate path for Clerk ID → approved<br>• TC-005138 (BR11_TS1_TC13) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture via the alternate path for Sub Table ID "18" → approved<br>• TC-005139 (BR11_TS1_TC14) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture via the alternate path for Moneris Day End Bath Close Segment Format (Request) → approved<br>• TC-005140 (BR11_TS1_TC15) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with avs = true → approved (to confirm)<br>• TC-005141 (BR11_TS1_TC16) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with cvm = offline_pin → approved<br>• TC-005142 (BR11_TS1_TC17) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with cvm = online_pin → approved<br>• TC-005144 (BR11_TS1_TC19) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved<br>• TC-005145 (BR11_TS1_TC20) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal → approved<br>• TC-005146 (BR11_TS1_TC21) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-005147 (BR11_TS1_TC22) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-005148 (BR11_TS1_TC23) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-005149 (BR11_TS1_TC24) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-005150 (BR11_TS1_TC25) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-005151 (BR11_TS1_TC26) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-005152 (BR11_TS1_TC27) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-005153 (BR11_TS1_TC28) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture on a POS terminal with online pin → approved (to confirm)<br>• TC-005154 (BR11_TS1_TC29) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (EMV Response Data Segment returned) → approved<br>• TC-005156 (BR11_TS1_TC30) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-005157 (BR11_TS1_TC31) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture sending avs = true (AVS or NVS or Both Information returned) → approved<br>• TC-005158 (BR11_TS1_TC32) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-005159 (BR11_TS1_TC33) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with CVV Information (no match), result returned → approved<br>• TC-005160 (BR11_TS2_TC3) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture → approved (to confirm)<br>• TC-005161 (BR11_TS2_TC4) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved<br>• TC-005162 (BR11_TS2_TC5) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Currency Code Information → approved<br>• TC-005163 (BR11_TS2_TC6) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-005164 (BR11_TS2_TC7) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Customer Name → approved<br>• TC-005165 (BR11_TS2_TC8) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Point-of-Service Terminal Capability Codes → approved<br>• TC-005166 (BR11_TS2_TC9) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-005167 (BR11_TS2_TC10) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Cardholder Language → approved<br>• TC-005168 (BR11_TS2_TC11) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture via the alternate path for Clerk ID → approved<br>• TC-005169 (BR11_TS2_TC12) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture via the alternate path for Sub Table ID "18" → approved<br>• TC-005170 (BR11_TS2_TC13) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture via the alternate path for Moneris Day End Bath Close Segment Format (Request) → approved<br>• TC-005171 (BR11_TS2_TC14) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with avs = true → approved (to confirm)<br>• TC-005172 (BR11_TS2_TC15) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with cvm = offline_pin → approved<br>• TC-005173 (BR11_TS2_TC16) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with cvm = online_pin → approved<br>• TC-005174 (BR11_TS2_TC17) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved<br>• TC-005175 (BR11_TS2_TC18) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal → approved<br>• TC-005176 (BR11_TS2_TC19) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-005177 (BR11_TS2_TC20) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-005178 (BR11_TS2_TC21) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-005179 (BR11_TS2_TC22) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-005180 (BR11_TS2_TC23) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-005181 (BR11_TS2_TC24) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-005182 (BR11_TS2_TC25) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-005183 (BR11_TS2_TC26) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture on a POS terminal with online pin → approved (to confirm)<br>• TC-005184 (BR11_TS2_TC27) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (EMV Response Data Segment returned) → approved<br>• TC-005186 (BR11_TS2_TC28) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-005187 (BR11_TS2_TC29) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture sending avs = true (AVS or NVS or Both Information returned) → approved<br>• TC-005188 (BR11_TS2_TC30) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-005189 (BR11_TS2_TC31) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with CVV Information (no match), result returned → approved<br>• TC-005190 (BR11_TS3_TC1) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)<br>• TC-005191 (BR11_TS3_TC2) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Point-of-Service Entry Mode Information → approved<br>• TC-005192 (BR11_TS3_TC3) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved<br>• TC-005193 (BR11_TS3_TC4) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-005194 (BR11_TS3_TC5) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Customer Name → approved<br>• TC-005195 (BR11_TS3_TC6) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Point-of-Service Terminal Capability Codes → approved<br>• TC-005196 (BR11_TS3_TC7) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-005197 (BR11_TS3_TC8) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Cardholder Language → approved<br>• TC-005198 (BR11_TS3_TC9) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture via the alternate path for Clerk ID → approved<br>• TC-005199 (BR11_TS3_TC10) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture via the alternate path for Sub Table ID "18" → approved<br>• TC-005200 (BR11_TS3_TC11) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture via the alternate path for Moneris Day End Bath Close Segment Format (Request) → approved<br>• TC-005201 (BR11_TS3_TC12) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (US / Canada terminal with the table sent (not validated)) → approved (to confirm)<br>• TC-005202 (BR11_TS3_TC13) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm)<br>• TC-005203 (BR11_TS3_TC14) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved<br>• TC-005204 (BR11_TS3_TC15) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = online_pin → approved<br>• TC-005205 (BR11_TS3_TC16) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 with the table sent) → approved<br>• TC-005207 (BR11_TS3_TC18) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved<br>• TC-005208 (BR11_TS3_TC19) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-005209 (BR11_TS3_TC20) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-005210 (BR11_TS3_TC21) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-005211 (BR11_TS3_TC22) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-005212 (BR11_TS3_TC23) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-005213 (BR11_TS3_TC24) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-005214 (BR11_TS3_TC25) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-005215 (BR11_TS3_TC26) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture on a POS terminal with online pin → approved (to confirm)<br>• TC-005216 (BR11_TS3_TC27) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (Additional Information Data Segment returned) → approved<br>• TC-005218 (BR11_TS3_TC28) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-005219 (BR11_TS3_TC29) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture sending avs = true (AVS or NVS or Both Information returned) → approved<br>• TC-005220 (BR11_TS3_TC30) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-005221 (BR11_TS3_TC31) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (no match), result returned → approved<br>• TC-005222 (BR11_TS3_TC32) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-005223 (BR11_TS3_TC33) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS Magnetic Stripe Authorization Only (support to confirm) → outcome awaits SME<br>• TC-005224 (BR11_TS3_TC34) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-005225 (BR11_TS3_TC35) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase Reversal (support to confirm) → outcome awaits SME<br>• TC-005226 (BR11_TS3_TC36) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → outcome awaits SME<br>• TC-005227 (BR11_TS3_TC37) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry (support to confirm) → outcome awaits SME<br>• TC-005228 (BR11_TS3_TC38) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME<br>• TC-005229 (BR11_TS4_TC1) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-005230 (BR11_TS4_TC2) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Point-of-Service Entry Mode Information → approved (support to confirm)<br>• TC-005231 (BR11_TS4_TC3) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-005232 (BR11_TS4_TC4) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-005233 (BR11_TS4_TC5) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-005234 (BR11_TS4_TC6) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Point-of-Service Terminal Capability Codes → approved (support to confirm)<br>• TC-005235 (BR11_TS4_TC7) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-005236 (BR11_TS4_TC8) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-005237 (BR11_TS4_TC9) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture via the alternate path for Clerk ID → approved (support to confirm)<br>• TC-005238 (BR11_TS4_TC10) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture via the alternate path for Sub Table ID "18" → approved (support to confirm)<br>• TC-005239 (BR11_TS4_TC11) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture via the alternate path for Moneris Day End Bath Close Segment Format (Request) → approved (support to confirm)<br>• TC-005240 (BR11_TS4_TC12) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-005241 (BR11_TS4_TC13) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-005242 (BR11_TS4_TC14) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-005243 (BR11_TS4_TC15) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-005244 (BR11_TS4_TC16) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-005245 (BR11_TS4_TC17) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-005246 (BR11_TS4_TC18) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-005247 (BR11_TS4_TC19) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-005248 (BR11_TS4_TC20) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-005249 (BR11_TS4_TC21) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-005250 (BR11_TS4_TC22) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-005251 (BR11_TS4_TC23) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture on a POS terminal with online pin → approved (to confirm) (support to confirm)<br>• TC-005252 (BR11_TS4_TC24) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (Additional Information Data Segment returned) → approved (support to confirm)<br>• TC-005254 (BR11_TS4_TC26) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-005255 (BR11_TS4_TC27) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture sending avs = true (AVS or NVS or Both Information returned) → approved (support to confirm)<br>• TC-005256 (BR11_TS4_TC28) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-005257 (BR11_TS4_TC29) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (no match), result returned → approved (support to confirm)<br>• TC-005258 (BR11_TS5_TC1) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-005259 (BR11_TS5_TC2) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with Point-of-Service Entry Mode Information → approved (support to confirm)<br>• TC-005260 (BR11_TS5_TC3) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-005261 (BR11_TS5_TC4) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-005262 (BR11_TS5_TC5) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-005263 (BR11_TS5_TC6) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with Point-of-Service Terminal Capability Codes → approved (support to confirm)<br>• TC-005264 (BR11_TS5_TC7) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-005265 (BR11_TS5_TC8) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-005266 (BR11_TS5_TC9) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture via the alternate path for Clerk ID → approved (support to confirm)<br>• TC-005267 (BR11_TS5_TC10) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture via the alternate path for Sub Table ID "18" → approved (support to confirm)<br>• TC-005268 (BR11_TS5_TC11) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture via the alternate path for Moneris Day End Bath Close Segment Format (Request) → approved (support to confirm)<br>• TC-005269 (BR11_TS5_TC12) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-005270 (BR11_TS5_TC13) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-005271 (BR11_TS5_TC14) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-005272 (BR11_TS5_TC15) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-005273 (BR11_TS5_TC16) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-005274 (BR11_TS5_TC17) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-005275 (BR11_TS5_TC18) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-005276 (BR11_TS5_TC19) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-005277 (BR11_TS5_TC20) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-005278 (BR11_TS5_TC21) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-005279 (BR11_TS5_TC22) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-005280 (BR11_TS5_TC23) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture on a POS terminal with online pin → approved (to confirm) (support to confirm)<br>• TC-005281 (BR11_TS5_TC24) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (Additional Information Data Segment returned) → approved (support to confirm)<br>• TC-005283 (BR11_TS5_TC26) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-005284 (BR11_TS5_TC27) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture sending avs = true (AVS or NVS or Both Information returned) → approved (support to confirm)<br>• TC-005285 (BR11_TS5_TC28) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-005286 (BR11_TS5_TC29) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with CVV Information (no match), result returned → approved (support to confirm)<br>• TC-005287 (BR11_TS6_TC1) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return → approved (to confirm)<br>• TC-005288 (BR11_TS6_TC2) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-005289 (BR11_TS6_TC3) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return on a POS terminal with offline pin → approved (to confirm)<br>• TC-005291 (BR11_TS7_TC3) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return → approved (to confirm)<br>• TC-005292 (BR11_TS7_TC4) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-005293 (BR11_TS7_TC5) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return on a POS terminal with offline pin → approved (to confirm)<br>• TC-005295 (BR11_TS8_TC1) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm)<br>• TC-005296 (BR11_TS8_TC2) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-005299 (BR11_TS9_TC1) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-005300 (BR11_TS9_TC2) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-005302 (BR11_TS10_TC1) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS Chip Fallback Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-005303 (BR11_TS10_TC2) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS Chip Fallback Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test design defect**<br>(Card program support)<br>`D-PRG-011` · High

</td>
<td align="left" valign="top">

**PINless POS Debit test cases send no Cash Amount.**<br><br>**Why this is a defect:** 2026-5 excludes transactions with cashback from PINless POS Debit.<br><br>**Effect:** Every such request is a transaction the PINless program excludes, so the test cannot pass as designed.<br><br>**Fix:** Leave Cash Amount empty in PINless POS Debit test cases (or design a negative test expecting the exclusion).<br><br>**Review:** ❌ confirmed - Every PINless test case requests a Cash Amount, but transactions with cashback are excluded from PINless POS Debit (p.106).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.106 (10-27)**, 10.3.2 Supported Transaction Types: "The following exclusions are applicable for PINless POS Debit transactions:" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=106>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.106 (10-27)**, 10.3.2 Supported Transaction Types: "Transactions with cashback" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=106>)

</td>
<td align="left" valign="top">

**Worked example - TC-005129** (BR11_TS1_TC4) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / EMV_CONTACT; step 1 purchase (Transaction Type 0, entry mode 05) → EMV Financial Transaction Request<br>**Test case record (test_cases.jsonl → /request/Standard Message Data Segment):**

```jsonc
{
  "Segment Type": {
    "value": "100",
    "method": "fixed_value",
    "source_page": 223,
    "flags": [],
    "element_no": "85",
    "data_ref": {
      "segment": "100",
      "element": "Segment Type",
      "variant": "valid"
    }
  },
  "Segment Length": {
    "value": null,
    "method": "derived_at_wire_encoding",
    "source_page": 223,
    "flags": [
      "SEGMENT_ROW_LENGTH: 'Segment Length' is limited to 3 by its own segment row (element maximum 4)",
      "DERIVED_AT_WIRE_ENCODING: 'Segment Length''s own spec text defines its value as computed from other rendered content (e.g. segment/element lengths), never synthesized"
    ],
    "element_no": "84",
    "data_ref": {
      "segment": "100",
      "element": "Segment Length",
      "variant": "valid"
    }
  },
  "Information Byte": {
    "value": "0",
    "method": "test_data_config_value",
    "source_page": 223,
    "flags": [
      "QE_EXAMPLE_SUPERSEDED_BY_USER_VALUE: 'Information Byte' has QE example value(s); the client-entered value is used instead",
      "QE_SAMPLE_VALUE_UNGATED: Is the QE-sample value '0' of 'Information Byte' valid for PINLESS_DEBIT/STAR? No promoted capability gate (element.Information Byte) decides it - sent as before; SME to confirm",
      "QE_SAMPLE_VALUE_UNCONFIRMED: step 1: Information Byte='0' - Is QE-sample value '0' of 'Information Byte' valid for {'program': 'PINLESS_DEBIT', 'network': 'STAR'}? No promoted capability gate (element.Information Byte) confirms it."
    ],
    "library_provisional": true,
    "library_source": "qe_sample_observed",
    "library_source_samples": [
      "platform/Bypass/specs/ATL105/test_data/atl105_test_data.json 'Information Byte' (qe_sample; sample-run (Copilot, dev approval); 2026-10-08T15:10:01.733022+00:00)"
    ],
    "sme_question": "Is the QE-sample value '0' of 'Information Byte' valid for PINLESS_DEBIT/STAR? No promoted capability gate (element.Information Byte) decides it",
    "element_no": "44",
    "data_ref": {
      "segment": "100",
      "element": "Information Byte",
      "variant": "valid"
    }
  },
  "Terminal Identifier": {
    "value": "JX41894821001",
    "method": "realistic_terminal_id",
    "source_page": 223,
    "flags": [
      "TERMINAL_ID_PER_MERCHANT: one Terminal Identifier per merchant terminal (element 102, p.417); State Code = numeric ANSI code (Appendix D, p.514)"
    ],
    "element_no": "102",
    "data_ref": {
      "segment": "100",
      "element": "Terminal Identifier",
      "variant": "valid"
    },
    "value_basis": {
      "source": "realistic_terminal_id",
      "status": "generated",
      "evidence": [
        "TERMINAL_ID_PER_MERCHANT: one Terminal Identifier per merchant terminal (element 102, p.417); State Code = numeric ANSI code (Appendix D, p.514)"
      ]
    }
  },
  "Prompt Code": {
    "value": null,
    "method": "awaiting_client_value",
    "source_page": 223,
    "flags": [
      "AWAITING_SME_VALUE: card_type - ATL105 states no Appendix E Card Type for PINless POS Debit: is it the debit card type of the network (011/012) or 020 with Table 021 (Settlement Data Acceptance Flag)? (QE Q6)"
    ],
    "element_no": "78",
    "data_ref": {
      "segment": "100",
      "element": "Prompt Code",
      "variant": "missing"
    },
    "scenario_named": true,
    "value_basis": {
      "source": "awaiting_client_value",
      "status": "awaiting_client",
      "evidence": [
        "AWAITING_SME_VALUE: card_type - ATL105 states no Appendix E Card Type for PINless POS Debit: is it the debit card type of the network (011/012) or 020 with Table 021 (Settlement Data Acceptance Flag)? (QE Q6)"
      ]
    },
    "awaiting_reason": "AWAITING_SME_VALUE: card_type - ATL105 states no Appendix E Card Type for PINless POS Debit: is it the debit card type of the network (011/012) or 020 with Table 021 (Settlement Data Acceptance Flag)? (QE Q6)",
    "provisional_value": "0584",
    "provisional_basis": "format-only stand-in from the element's own layout; awaiting client/device value, not evidence"
  },
  "Account Number": {
    "value": null,
    "method": "awaiting_client_value",
    "source_page": 224,
    "flags": [
      "AWAITING_CLIENT_VALUE: client card profile for network STAR, program PINLESS_DEBIT"
    ],
    "element_no": "2",
    "data_ref": {
      "segment": "100",
      "element": "Account Number",
      "variant": "missing"
    },
    "value_basis": {
      "source": "awaiting_client_value",
      "status": "awaiting_client",
      "evidence": [
        "AWAITING_CLIENT_VALUE: client card profile for network STAR, program PINLESS_DEBIT"
      ]
    },
    "awaiting_reason": "client card profile for network STAR, program PINLESS_DEBIT",
    "provisional_value": "639561051317765983430470",
    "provisional_basis": "format-only stand-in; client card profile required"
  },
  "Card Discretionary Block Data": {
    "value": null,
    "method": "awaiting_client_value",
    "source_page": 224,
    "flags": [
      "AWAITING_CLIENT_VALUE: Card Discretionary Block Data = data read from the card (p.371) of the client's test card"
    ],
    "element_no": "12",
    "data_ref": {
      "segment": "100",
      "element": "Card Discretionary Block Data",
      "variant": "missing"
    },
    "value_basis": {
      "source": "awaiting_client_value",
      "status": "awaiting_client",
      "evidence": [
        "AWAITING_CLIENT_VALUE: Card Discretionary Block Data = data read from the card (p.371) of the client's test card"
      ]
    },
    "awaiting_reason": "data read from the card (p.371) of the client's test card, together with its Account Number",
    "provisional_value": "313158057626173166941369888635646066238060809479184",
    "provisional_basis": "format-only stand-in; client card profile required"
  },
  "Encrypted PIN Block Data": {
    "value": null,
    "method": "awaiting_client_value",
    "source_page": 224,
    "flags": [
      "AWAITING_CLIENT_VALUE: Encrypted PIN Block Data is produced by the client's PIN device / test keys; a synthesized literal ('16') is never sent"
    ],
    "element_no": "33",
    "data_ref": {
      "segment": "100",
      "element": "Encrypted PIN Block Data",
      "variant": "missing"
    },
    "value_basis": {
      "source": "awaiting_client_value",
      "status": "awaiting_client",
      "evidence": [
        "AWAITING_CLIENT_VALUE: Encrypted PIN Block Data is produced by the client's PIN device / test keys; a synthesized literal ('16') is never sent"
      ]
    },
    "awaiting_reason": "value from the client's PIN encryption device / test key profile",
    "provisional_value": "C747AAA05CECDEE9B6D51F06CA5AF0DF18A0",
    "provisional_basis": "format-only stand-in using content codec hex (the element's own description); awaiting client/device value, not evidence"
  },
  "Pump/Lane Number": {
    "value": "1",
    "method": "qe_example_value",
    "source_page": 224,
    "flags": [
      "SEGMENT_SCENARIO_FIELD_INCLUDED: this field's segment is sent by a segment-level scenario (segment_directives) — its inclusion is asserted by that scenario, not by the generic inclusion profile"
    ],
    "element_no": "79",
    "data_ref": {
      "segment": "100",
      "element": "Pump/Lane Number",
      "variant": "valid"
    }
  },
  "Fuel Purchase Amount": {
    "value": "1",
    "method": "qe_example_value",
    "source_page": 224,
    "flags": [
      "SEGMENT_SCENARIO_FIELD_INCLUDED: this field's segment is sent by a segment-level scenario (segment_directives) — its inclusion is asserted by that scenario, not by the generic inclusion profile"
    ],
    "element_no": "41",
    "data_ref": {
      "segment": "100",
      "element": "Fuel Purchase Amount",
      "variant": "valid"
    }
  },
  "Nonfuel Amount": {
    "value": "1500",
    "method": "scenario_parameter_literal",
    "source_page": 224,
    "flags": [],
    "element_no": "58",
    "data_ref": {
      "segment": "100",
      "element": "Nonfuel Amount",
      "variant": "valid"
    },
    "scenario_named": true
  },
  "Tax Amount": {
    "value": "1",
    "method": "qe_example_value",
    "source_page": 224,
    "flags": [
      "SEGMENT_SCENARIO_FIELD_INCLUDED: this field's segment is sent by a segment-level scenario (segment_directives) — its inclusion is asserted by that scenario, not by the generic inclusion profile"
    ],
    "element_no": "99",
    "data_ref": {
      "segment": "100",
      "element": "Tax Amount",
      "variant": "valid"
    }
  },
  "Cash Amount": {
    "value": "1",  // ❌ ACTUAL "1" → ✅ EXPECTED: (empty) - no cash back  [D-PRG-011]
    "method": "qe_example_value",
    "source_page": 224,
    "flags": [
      "SEGMENT_SCENARIO_FIELD_INCLUDED: this field's segment is sent by a segment-level scenario (segment_directives) — its inclusion is asserted by that scenario, not by the generic inclusion profile"
    ],
    "element_no": "17",
    "data_ref": {
      "segment": "100",
      "element": "Cash Amount",
      "variant": "valid"
    }
  },
  "Sequence Number": {
    "value": "051291",
    "method": "qe_example_value",
    "source_page": 224,
    "flags": [
      "SEQUENCE_ALLOCATED: unique per terminal across the run set; follow-ons carry the original's number (element 86, p.409, BR-409-3)"
    ],
    "element_no": "86",
    "data_ref": {
      "segment": "100",
      "element": "Sequence Number",
      "variant": "valid"
    },
    "value_basis": {
      "source": "sequence_allocator",
      "status": "generated",
      "basis": "SEQUENCE_ALLOCATED: unique per terminal across the run set; follow-ons carry the original's number (element 86, p.409, BR-409-3)",
      "context": {
        "test_case": "TC-005129"
      }
    }
  },
  "Approval Number": {
    "value": "57Z4AH",
    "method": "format_synthesis",
    "source_page": 224,
    "flags": [
      "UNTRUSTED_VALID_VALUES: attribute's valid_values_parsed skipped (heuristically/unstructured-parsed from narrative text)",
      "SEGMENT_SCENARIO_FIELD_INCLUDED: this field's segment is sent by a segment-level scenario (segment_directives) — its inclusion is asserted by that scenario, not by the generic inclusion profile"
    ],
    "element_no": "5",
    "data_ref": {
      "segment": "100",
      "element": "Approval Number",
      "variant": "valid"
    }
  },
  "Local Date and Local Time": {
    "value": "0615251430",
    "method": "qe_example_value",
    "source_page": 225,
    "flags": [
      "SEGMENT_SCENARIO_FIELD_INCLUDED: this field's segment is sent by a segment-level scenario (segment_directives) — its inclusion is asserted by that scenario, not by the generic inclusion profile"
    ],
    "element_no": "49",
    "data_ref": {
      "segment": "100",
      "element": "Local Date and Local Time",
      "variant": "valid"
    }
  },
  "Partial Approval Indicator": {
    "value": "1",
    "method": "test_data_config_value",
    "source_page": 225,
    "flags": [
      "QE_EXAMPLE_SUPERSEDED_BY_USER_VALUE: 'Partial Approval Indicator' has QE example value(s); the client-entered value is used instead",
      "QE_SAMPLE_VALUE_UNGATED: Is the QE-sample value '1' of 'Partial Approval Indicator' valid for PINLESS_DEBIT/STAR? No promoted capability gate (element.Partial Approval Indicator) decides it - sent as before; SME to confirm",
      "QE_SAMPLE_VALUE_UNCONFIRMED: step 1: Partial Approval Indicator='1' - Is QE-sample value '1' of 'Partial Approval Indicator' valid for {'program': 'PINLESS_DEBIT', 'network': 'STAR'}? No promoted capability gate (element.Partial Approval Indicator) confirms it."
    ],
    "library_provisional": true,
    "library_source": "qe_sample_observed",
    "library_source_samples": [
      "platform/Bypass/specs/ATL105/test_data/atl105_test_data.json 'Partial Approval Indicator' (qe_sample; sample-run (Copilot, dev approval); 2026-10-08T15:10:01.733022+00:00)"
    ],
    "sme_question": "Is the QE-sample value '1' of 'Partial Approval Indicator' valid for PINLESS_DEBIT/STAR? No promoted capability gate (element.Partial Approval Indicator) decides it",
    "element_no": "121",
    "data_ref": {
      "segment": "100",
      "element": "Partial Approval Indicator",
      "variant": "valid"
    }
  }
}
```

**What is wrong:** `/request/Standard Message Data Segment/Cash Amount/value`<br>• **Actual** = `1` ❌<br>• **Expected** = (empty) - no cash back ✅<br>• **Note**: PINless POS Debit: Cash Amount requested at request<br><br>**Check by hand:** [test_cases.jsonl](<../../../Full-run-11_Dec/star_pinless_debit/test_cases/test_cases.jsonl>) → `/request/Standard Message Data Segment/Cash Amount/value` → [PDF p.106](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=106>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 163 occurrences of D-PRG-011 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/request/Standard Message Data Segment/Cash Amount/value</code></td><td><code>1</code></td><td>(empty) - no cash back</td><td>118</td><td>TC-005129, TC-005130, TC-005131, TC-005132, TC-005133, TC-005134, TC-005135, TC-005136, TC-005137, TC-005138, TC-005139, TC-005140, TC-005141, TC-005142, TC-005144, TC-005153, TC-005154, TC-005156, TC-005157, TC-005158, TC-005159, TC-005160, TC-005161, TC-005162, TC-005163, TC-005164, TC-005165, TC-005166, TC-005167, TC-005168, TC-005169, TC-005170, TC-005171, TC-005172, TC-005173, TC-005174, TC-005183, TC-005184, TC-005186, TC-005187, TC-005188, TC-005189, TC-005190, TC-005191, TC-005192, TC-005193, TC-005194, TC-005195, TC-005196, TC-005197, TC-005198, TC-005199, TC-005200, TC-005201, TC-005202, TC-005203, TC-005204, TC-005205, TC-005215, TC-005216, TC-005218, TC-005219, TC-005220, TC-005221, TC-005222, TC-005223, TC-005224, TC-005225, TC-005226, TC-005227, TC-005228, TC-005229, TC-005230, TC-005231, TC-005232, TC-005233, TC-005234, TC-005235, TC-005236, TC-005237, TC-005238, TC-005239, TC-005240, TC-005241, TC-005242, TC-005251, TC-005252, TC-005254, TC-005255, TC-005256, TC-005257, TC-005258, TC-005259, TC-005260, TC-005261, TC-005262, TC-005263, TC-005264, TC-005265, TC-005266, TC-005267, TC-005268, TC-005269, TC-005270, TC-005271, TC-005280, TC-005281, TC-005283, TC-005284, TC-005285, TC-005286, TC-005287, TC-005289, TC-005291, TC-005293, TC-005295, TC-005299, TC-005302</td></tr><tr><td>2</td><td><code>/steps/0/request/Standard Message Data Segment/Cash Amount/value</code></td><td><code>1</code></td><td>(empty) - no cash back</td><td>45</td><td>TC-005145, TC-005146, TC-005147, TC-005148, TC-005149, TC-005150, TC-005151, TC-005152, TC-005175, TC-005176, TC-005177, TC-005178, TC-005179, TC-005180, TC-005181, TC-005182, TC-005207, TC-005208, TC-005209, TC-005210, TC-005211, TC-005212, TC-005213, TC-005214, TC-005243, TC-005244, TC-005245, TC-005246, TC-005247, TC-005248, TC-005249, TC-005250, TC-005272, TC-005273, TC-005274, TC-005275, TC-005276, TC-005277, TC-005278, TC-005279, TC-005288, TC-005292, TC-005296, TC-005300, TC-005303</td></tr></tbody></table>

</details>

---

## Defect 2: Transaction type not supported for PINless POS Debit card processing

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

**6 test cases · 0 test data files** (6 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 6 · `needs_client_input` 6 · `requires_review` 6<br>**Example:** **TC-005223**<br>**Test case IDs:** TC-005223..TC-005228<br>

<details><summary>All 6 test cases (ID - name)</summary>

• **TC-005223** (BR11_TS3_TC33) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS Magnetic Stripe Authorization Only (support to confirm) → outcome awaits SME<br>• TC-005224 (BR11_TS3_TC34) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-005225 (BR11_TS3_TC35) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase Reversal (support to confirm) → outcome awaits SME<br>• TC-005226 (BR11_TS3_TC36) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → outcome awaits SME<br>• TC-005227 (BR11_TS3_TC37) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry (support to confirm) → outcome awaits SME<br>• TC-005228 (BR11_TS3_TC38) - BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME

</details>

</td>
<td align="left" valign="top">

**Test design defect**<br>(Card program support)<br>`D-PRG-010` · High

</td>
<td align="left" valign="top">

**Test cases for PINless POS Debit card processing use only the transaction types 2026-5 lists as supported for it.**<br><br>**Why this is a defect:** 2026-5 lists the transaction types supported for PINless POS Debit card processing; the declared legs use a type outside that list.<br><br>**Effect:** The test case can never run as designed on the BUYPASS platform; its expected outcome cannot be verified.<br><br>**Fix:** Remove the test case or redesign it with a supported transaction type (or as a negative test that expects the decline).<br><br>**Review:** ❌ confirmed - PINless test cases use Authorization Only, Purchase Reversal, Balance Inquiry, Cancellation, Mail/Phone and Account Verification; 10.3.2 (p.106) supports only Purchase, Merchandise Return and Time-out Reversal.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.106 (10-27)**, 10.3.2 Supported Transaction Types: "The following point-of-sale transactions are supported for PINless POS Debit card processing:" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=106>)

</td>
<td align="left" valign="top">

**Worked example - TC-005223** (BR11_TS3_TC33) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS Magnetic Stripe Authorization Only (support to confirm) → outcome awaits SME*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 auth_only (Transaction Type 3, entry mode 90) → Financial Transaction Request<br>**Test case record (test_cases.jsonl → /tx_legs/0):**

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

**What is wrong:** `/tx_legs/0/code`<br>• **Actual** = `3` ❌<br>• **Expected** = a transaction type supported for PINless POS Debit card processing ✅<br>• **Note**: step 1 (auth_only): POS Authorization Only<br><br>**Check by hand:** [test_cases.jsonl](<../../../Full-run-11_Dec/star_pinless_debit/test_cases/test_cases.jsonl>) → `/tx_legs/0/code` → [PDF p.106](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=106>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 6 occurrences of D-PRG-010 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/tx_legs/0/code</code></td><td><code>3</code></td><td>a transaction type supported for PINless POS Debit card processing</td><td>1</td><td>TC-005223</td></tr><tr><td>2</td><td><code>/tx_legs/0/code</code></td><td><code>8</code></td><td>a transaction type supported for PINless POS Debit card processing</td><td>1</td><td>TC-005225</td></tr><tr><td>3</td><td><code>/tx_legs/0/code</code></td><td><code>A</code></td><td>a transaction type supported for PINless POS Debit card processing</td><td>1</td><td>TC-005228</td></tr><tr><td>4</td><td><code>/tx_legs/0/code</code></td><td><code>B</code></td><td>a transaction type supported for PINless POS Debit card processing</td><td>1</td><td>TC-005224</td></tr><tr><td>5</td><td><code>/tx_legs/0/code</code></td><td><code>E</code></td><td>a transaction type supported for PINless POS Debit card processing</td><td>1</td><td>TC-005227</td></tr><tr><td>6</td><td><code>/tx_legs/0/code</code></td><td><code>S</code></td><td>a transaction type supported for PINless POS Debit card processing</td><td>1</td><td>TC-005226</td></tr></tbody></table>

</details>

---

## Not defects (recorded, not counted)

• 9 candidate(s) not reported: intended violation of a negative test class

Generated by atl105-request-validation 0.1.0 · rule book `EE63F5B207B0` · run `R20261213T011712Z` · 2026-12-13 01:17 UTC
