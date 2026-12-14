# Full-run-11_Dec - acormida_bp_paypoint_fleet (BR29 BUYPASS ATL105 Acormida (BP PayPoint) Fleet): Defect Sheet - confirmed request-level defects (Spec BUYPASS_Platform_ATL105_Message 2026-5)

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

[Full-run-11_Dec/acormida_bp_paypoint_fleet](<../../../Full-run-11_Dec/acormida_bp_paypoint_fleet>) - BR `acormida_bp_paypoint_fleet` (BR29 BUYPASS ATL105 Acormida (BP PayPoint) Fleet, build `full-atl105-d8eaee9f26`), validated only from this run's own files

</td>
</tr>
<tr>
<td align="left" valign="top">

Test cases / test data

</td>
<td align="left" valign="top">

162 TCs (142 positive / 20 negative; 61 multi-step) · 235 test data files · 88 scenarios · 1 BR

</td>
</tr>
<tr>
<td align="left" valign="top">

DEV status of the test cases

</td>
<td align="left" valign="top">

Every test case was validated, whatever its DEV status. **status:** `pending_sme` 162; **status_reasons:** `pending_sme` 162 · `needs_client_input` 162 · `requires_review` 157 (of 162 test cases). A DEV status is not itself reported as a defect; the defects in this sheet are in 161 of these test cases (status_reasons: `pending_sme` 161 · `needs_client_input` 161 · `requires_review` 157).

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

Rules on 100%: 235/235 test data files and 162/162 test cases evaluated by 142 rules; AI review: 30/30 failure patterns reviewed

</td>
</tr>
<tr>
<td align="left" valign="top">

Result

</td>
<td align="left" valign="top">

**15 defects** (13 test data · 2 test design · 0 BR / scenario) in 161 test cases and 234 test data files; High 8 · Medium 6 · Low 1. The `D-` numbers are the same in the consolidated sheet, where a defect found in several BRs is listed once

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
<tr><td>1</td><td><code>D-MSG-007</code> Standard Message Data Segment length does not match its fields and separators</td><td>Test data defect</td><td>High</td><td>157</td><td>210</td></tr>
<tr><td>2</td><td><code>D-FLD-013</code> Track 2 data is longer than 37 characters</td><td>Test data defect</td><td>High</td><td>85</td><td>112</td></tr>
<tr><td>3</td><td><code>D-PRS-002</code> Approval Number sent on an original purchase request</td><td>Test data defect</td><td>High</td><td>85</td><td>85</td></tr>
<tr><td>4</td><td><code>D-TOT-010</code> Totals Request is sent without the merchant password</td><td>Test data defect</td><td>High</td><td>20</td><td>20</td></tr>
<tr><td>5</td><td><code>D-PRD-008</code> Product amounts do not add up to the Standard Message amounts</td><td>Test data defect</td><td>High</td><td>8</td><td>8</td></tr>
<tr><td>6</td><td><code>D-VI-002</code> Variable Information Length is not the 3-digit length of its Variable Information</td><td>Test data defect</td><td>High</td><td>4</td><td>4</td></tr>
<tr><td>7</td><td><code>D-MSG-008</code> NFC Payment Tokenization Data Segment is sent without its Segment Type 123</td><td>Test data defect</td><td>High</td><td>1</td><td>1</td></tr>
<tr><td>8</td><td><code>D-LIF-013</code> Follow-up references an original transaction of the wrong type</td><td>Test design defect</td><td>High</td><td>8</td><td>0</td></tr>
<tr><td>9</td><td><code>D-PRD-009</code> Fuel product amounts do not add up to the Fuel Purchase Amount</td><td>Test data defect</td><td>Medium</td><td>157</td><td>202</td></tr>
<tr><td>10</td><td><code>D-LIF-015</code> Local Date and Local Time sent on a transaction that does not carry it</td><td>Test data defect</td><td>Medium</td><td>84</td><td>97</td></tr>
<tr><td>11</td><td><code>D-VI-034</code> Fraud Enhanced Data (Table 039) is not a valid DDMMCCYY date</td><td>Test data defect</td><td>Medium</td><td>4</td><td>4</td></tr>
<tr><td>12</td><td><code>D-VI-054</code> Universal Unique Identifier (Table 029) sent on a transaction that never received one</td><td>Test data defect</td><td>Medium</td><td>4</td><td>4</td></tr>
<tr><td>13</td><td><code>D-VI-057</code> Partial Approval Indicator in Table 009 contradicts Element 121</td><td>Test data defect</td><td>Medium</td><td>4</td><td>4</td></tr>
<tr><td>14</td><td><code>D-PRS-006</code> Token PAN Suffix is sent in the request although the authorizer returns it</td><td>Test data defect</td><td>Medium</td><td>1</td><td>1</td></tr>
<tr><td>15</td><td><code>D-DSN-002</code> Step message label does not match the transaction actually sent</td><td>Test design defect</td><td>Low</td><td>1</td><td>0</td></tr>
</tbody>
</table>

---

## Defect 1: Standard Message Data Segment length does not match its fields and separators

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

**157 test cases · 210 test data files** (142 positive / 15 negative)<br>**DEV status of these test cases:** `pending_sme` 157 · `needs_client_input` 157 · `requires_review` 157<br>**Example:** **TC-010085**<br>**Test case IDs:** TC-010085..TC-010086, TC-010088..TC-010091, TC-010093..TC-010094, TC-010100..TC-010104, TC-010107..TC-010113, TC-010117, TC-010119..TC-010127, TC-010129..TC-010132, TC-010134..TC-010135, TC-010140..TC-010143, TC-010146..TC-010150, TC-010153..TC-010154, TC-010156..TC-010158, TC-010160..TC-010163, TC-010165..TC-010166, TC-010172..TC-010175, TC-010178..TC-010183, TC-010186..TC-010187, TC-010189..TC-010191, TC-010193..TC-010196, TC-010198..TC-010199, TC-010204..TC-010207, TC-010210..TC-010215, TC-010218..TC-010219, TC-010221..TC-010230, TC-010232, TC-010234..TC-010253, TC-010255..TC-010272, TC-010274..TC-010292<br>

<details><summary>All 157 test cases (ID - name)</summary>

• **TC-010085** (BR29_TS1_TC1) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)<br>• TC-010086 (BR29_TS1_TC2) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 083]<br>• TC-010088 (BR29_TS1_TC3) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved<br>• TC-010089 (BR29_TS1_TC4) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved<br>• TC-010090 (BR29_TS1_TC5) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-010091 (BR29_TS1_TC6) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Customer Name → approved<br>• TC-010093 (BR29_TS1_TC7) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-010094 (BR29_TS1_TC8) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Cardholder Language → approved<br>• TC-010100 (BR29_TS1_TC9) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (US / Canada terminal with the table sent (not validated)) → approved (to confirm)<br>• TC-010101 (BR29_TS1_TC10) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm)<br>• TC-010102 (BR29_TS1_TC11) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved<br>• TC-010103 (BR29_TS1_TC12) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = online_pin → approved<br>• TC-010104 (BR29_TS1_TC13) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fleet Data Segment sent → approved (to confirm)<br>• TC-010107 (BR29_TS1_TC14) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 with the table sent) → approved<br>• TC-010108 (BR29_TS1_TC15) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 without the table) → declined (to confirm)<br>• TC-010109 (BR29_TS1_TC16) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-010110 (BR29_TS1_TC17) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-010111 (BR29_TS1_TC18) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-010112 (BR29_TS1_TC19) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-010113 (BR29_TS1_TC20) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-010117 (BR29_TS1_TC21) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-010119 (BR29_TS1_TC22) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-010120 (BR29_TS1_TC23) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-010121 (BR29_TS1_TC24) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-010122 (BR29_TS1_TC25) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Time-out Reversal (support to confirm) → outcome awaits SME<br>• TC-010123 (BR29_TS1_TC26) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → outcome awaits SME<br>• TC-010124 (BR29_TS1_TC27) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Balance Inquiry (support to confirm) → outcome awaits SME<br>• TC-010125 (BR29_TS1_TC28) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME<br>• TC-010126 (BR29_TS2_TC1) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-010127 (BR29_TS2_TC2) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 083] (support to confirm)<br>• TC-010129 (BR29_TS2_TC3) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-010130 (BR29_TS2_TC4) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-010131 (BR29_TS2_TC5) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-010132 (BR29_TS2_TC6) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-010134 (BR29_TS2_TC7) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-010135 (BR29_TS2_TC8) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-010140 (BR29_TS2_TC9) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-010141 (BR29_TS2_TC10) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-010142 (BR29_TS2_TC11) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-010143 (BR29_TS2_TC12) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fleet Data Segment sent → approved (to confirm) (support to confirm)<br>• TC-010146 (BR29_TS2_TC13) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-010147 (BR29_TS2_TC14) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-010148 (BR29_TS2_TC15) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-010149 (BR29_TS2_TC16) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-010150 (BR29_TS2_TC17) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-010153 (BR29_TS2_TC18) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-010154 (BR29_TS2_TC19) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-010156 (BR29_TS2_TC20) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-010157 (BR29_TS3_TC1) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-010158 (BR29_TS3_TC2) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) [Card Type 083] (support to confirm)<br>• TC-010160 (BR29_TS3_TC3) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-010161 (BR29_TS3_TC4) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-010162 (BR29_TS3_TC5) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-010163 (BR29_TS3_TC6) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-010165 (BR29_TS3_TC7) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-010166 (BR29_TS3_TC8) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-010172 (BR29_TS3_TC9) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-010173 (BR29_TS3_TC10) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-010174 (BR29_TS3_TC11) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-010175 (BR29_TS3_TC12) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Fleet Data Segment sent → approved (to confirm) (support to confirm)<br>• TC-010178 (BR29_TS3_TC13) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with track = 1 → approved (support to confirm)<br>• TC-010179 (BR29_TS3_TC14) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-010180 (BR29_TS3_TC15) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-010181 (BR29_TS3_TC16) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-010182 (BR29_TS3_TC17) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-010183 (BR29_TS3_TC18) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-010186 (BR29_TS3_TC19) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-010187 (BR29_TS3_TC20) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-010189 (BR29_TS3_TC21) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-010190 (BR29_TS4_TC1) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-010191 (BR29_TS4_TC2) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) [Card Type 083] (support to confirm)<br>• TC-010193 (BR29_TS4_TC3) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-010194 (BR29_TS4_TC4) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-010195 (BR29_TS4_TC5) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-010196 (BR29_TS4_TC6) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-010198 (BR29_TS4_TC7) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-010199 (BR29_TS4_TC8) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-010204 (BR29_TS4_TC9) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-010205 (BR29_TS4_TC10) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-010206 (BR29_TS4_TC11) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-010207 (BR29_TS4_TC12) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fleet Data Segment sent → approved (to confirm) (support to confirm)<br>• TC-010210 (BR29_TS4_TC13) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)<br>• TC-010211 (BR29_TS4_TC14) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-010212 (BR29_TS4_TC15) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-010213 (BR29_TS4_TC16) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-010214 (BR29_TS4_TC17) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-010215 (BR29_TS4_TC18) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-010218 (BR29_TS4_TC19) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-010219 (BR29_TS4_TC20) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-010221 (BR29_TS4_TC21) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-010222 (BR29_TS5_TC1) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm)<br>• TC-010223 (BR29_TS5_TC2) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm) [Card Type 083]<br>• TC-010224 (BR29_TS5_TC3) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only with Fleet Data Segment sent → approved (to confirm)<br>• TC-010225 (BR29_TS5_TC4) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved<br>• TC-010226 (BR29_TS5_TC5) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-010227 (BR29_TS5_TC6) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm)<br>• TC-010228 (BR29_TS5_TC7) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm)<br>• TC-010229 (BR29_TS5_TC8) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-010230 (BR29_TS5_TC9) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-010232 (BR29_TS5_TC10) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-010234 (BR29_TS6_TC2) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) (support to confirm)<br>• TC-010235 (BR29_TS6_TC3) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) [Card Type 083] (support to confirm)<br>• TC-010236 (BR29_TS6_TC4) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Fleet Data Segment sent → approved (to confirm) (support to confirm)<br>• TC-010237 (BR29_TS6_TC5) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-010238 (BR29_TS6_TC6) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-010239 (BR29_TS6_TC7) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-010240 (BR29_TS6_TC8) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-010241 (BR29_TS6_TC9) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-010242 (BR29_TS6_TC10) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-010243 (BR29_TS6_TC11) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-010244 (BR29_TS6_TC12) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-010245 (BR29_TS7_TC1) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Authorization Only → approved (to confirm) (support to confirm)<br>• TC-010246 (BR29_TS7_TC2) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Authorization Only → approved (to confirm) [Card Type 083] (support to confirm)<br>• TC-010247 (BR29_TS7_TC3) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Authorization Only with Fleet Data Segment sent → approved (to confirm) (support to confirm)<br>• TC-010248 (BR29_TS7_TC4) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-010249 (BR29_TS7_TC5) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-010250 (BR29_TS7_TC6) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-010251 (BR29_TS7_TC7) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-010252 (BR29_TS7_TC8) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-010253 (BR29_TS7_TC9) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-010255 (BR29_TS7_TC10) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-010256 (BR29_TS7_TC11) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-010257 (BR29_TS8_TC1) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (to confirm) (support to confirm)<br>• TC-010258 (BR29_TS8_TC2) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (to confirm) [Card Type 083] (support to confirm)<br>• TC-010259 (BR29_TS8_TC3) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Fleet Data Segment sent → approved (to confirm) (support to confirm)<br>• TC-010260 (BR29_TS8_TC4) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-010261 (BR29_TS8_TC5) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-010262 (BR29_TS8_TC6) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-010263 (BR29_TS8_TC7) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-010264 (BR29_TS8_TC8) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-010265 (BR29_TS8_TC9) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-010266 (BR29_TS8_TC10) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-010267 (BR29_TS8_TC11) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-010268 (BR29_TS9_TC3) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm)<br>• TC-010269 (BR29_TS9_TC4) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 083]<br>• TC-010270 (BR29_TS9_TC5) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved<br>• TC-010271 (BR29_TS9_TC6) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved<br>• TC-010272 (BR29_TS9_TC7) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-010274 (BR29_TS9_TC8) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return (not supported for this card) → declined (to confirm)<br>• TC-010275 (BR29_TS10_TC1) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-010276 (BR29_TS10_TC2) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 083] (support to confirm)<br>• TC-010277 (BR29_TS10_TC3) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved (support to confirm)<br>• TC-010278 (BR29_TS10_TC4) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved (support to confirm)<br>• TC-010279 (BR29_TS10_TC5) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-010280 (BR29_TS10_TC6) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-010281 (BR29_TS11_TC1) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-010282 (BR29_TS11_TC2) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return → approved (to confirm) [Card Type 083] (support to confirm)<br>• TC-010283 (BR29_TS11_TC3) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved (support to confirm)<br>• TC-010284 (BR29_TS11_TC4) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved (support to confirm)<br>• TC-010285 (BR29_TS11_TC5) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-010286 (BR29_TS11_TC6) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-010287 (BR29_TS12_TC1) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-010288 (BR29_TS12_TC2) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) [Card Type 083] (support to confirm)<br>• TC-010289 (BR29_TS12_TC3) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved (support to confirm)<br>• TC-010290 (BR29_TS12_TC4) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved (support to confirm)<br>• TC-010291 (BR29_TS12_TC5) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-010292 (BR29_TS12_TC6) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Message structure / Segment Length)<br>`D-MSG-007` · High

</td>
<td align="left" valign="top">

**The Segment Length of Segment 100 must equal the length of every transmitted field, including Segment Type and Segment Length, plus one Field Separator after each field; empty fields still count their separator.**<br><br>**Why this is a defect:** 2026-5 defines Segment Length as the length of all data elements plus all Field Separators, including the Segment Type length, and requires a separator even for fields that are not populated.<br><br>**Effect:** The host reads the segment boundary from this value; a wrong length makes the message structurally invalid and the request may be rejected or misparsed.<br><br>**Fix:** Recompute Segment Length from the fields as sent: add each field's length plus one separator per field, including Segment Type, Segment Length and empty fields, and write it as three digits.<br><br>**Review:** ❌ confirmed - Segment 100 Segment Length excludes the Field Separators that Element 84 (p.406) and the Segment 100 table (p.223) count; same generator pattern in every program.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.406 (13-66)**, 13.2 Element 84 Segment Length: "This figure is calculated using the lengths of all data elements in the segment plus all Field Separators/Product Data Field Delimiters related to those elements." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=406>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.223 (12-6)**, 12.1 Standard Message Data Segment: "Identifies the data segment's length, including Segment Type's length and Field Separators." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=223>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.223 (12-6)**, 12.1 Standard Message Data Segment: "only three fields should be transmitted with the third field followed by a Field Separator. The following table illustrates the layout of the Standard Message Data Segment: Note: All fields are separated by a Field Separator. When a field is not populated, still send the Field Separator." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=223>)

</td>
<td align="left" valign="top">

**Worked example - TC-010085** (BR29_TS1_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-010085.json](<../../../Full-run-11_Dec/acormida_bp_paypoint_fleet/test_data/TD-TC-010085.json>))

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "165",  // ❌ ACTUAL "165" → ✅ EXPECTED: 183  [D-MSG-007]
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "053"
      },
      "AccountNumber": "171593587954181006011376",
      "CardDiscretionaryBlockData": "233005548532708203266300412970223289777236498930096",
      "EncryptedPINBlockData": "68B8E8DC809AC917DEA0A85A3765BC61F51C",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "100851",
      "ApprovalNumber": "TGFCKI",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "8426570418",
      "JobNumber": "5376906102",
      "DriverIdentificationNumber": "8059292047",
      "FleetEmployeeNumber": "4357548576",
      "License": "8757487957",
      "JobID": "586388671670",
      "Department": "775724391151",
      "CustomerData": "537713698202",
      "UserID": "155127572167",
      "VehicleID": "27201019",
      "FleetTag1": "",
      "FleetTag2": "",
      "FleetTag3": "",
      "FleetTag4": "",
      "FleetTag5": ""
    },
    "Product Code Data Segment": {
      "SegmentType": "102",
      "SegmentLength": "029",
      "ServiceLevel": "F",
      "NumberofProducts": "01",
      "ProductCode": "001",
      "UnitofMeasure": "G",
      "Quantity": "01",
      "UnitPrice": "21503",
      "ProductAmount": "1503"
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

**What is wrong:** Step 1 **Standard Message Data Segment → SegmentLength**<br>• **Actual** = `165` ❌<br>• **Expected** = 183 ✅<br>• **Corrected value** = `183`<br>• **Note**: fields+separators=183; field data only=166<br><br>**Check by hand:** [TD-TC-010085.json](<../../../Full-run-11_Dec/acormida_bp_paypoint_fleet/test_data/TD-TC-010085.json>) → `/Financial Transaction Request/Standard Message Data Segment/SegmentLength` → [PDF p.406](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=406>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 210 occurrences of D-MSG-007 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>111</code></td><td>129</td><td>1</td><td>TC-010181 (step 2)</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>117</code></td><td>135</td><td>1</td><td>TC-010180 (step 2)</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>118</code></td><td>136</td><td>49</td><td>TC-010157, TC-010158, TC-010160, TC-010161, TC-010162, TC-010163, TC-010165, TC-010166, TC-010172, TC-010173, TC-010174, TC-010175, TC-010178, TC-010179, TC-010179 (step 2), TC-010180, TC-010181, TC-010182, TC-010182 (step 2), TC-010183, TC-010186, TC-010187, TC-010189, TC-010245, TC-010246, TC-010247, TC-010248, TC-010248 (step 2), TC-010249, TC-010249 (step 2), TC-010249 (step 3), TC-010250, TC-010250 (step 2), TC-010251, TC-010251 (step 2), TC-010252, TC-010252 (step 2), TC-010253, TC-010255, TC-010255 (step 2), TC-010256, TC-010281, TC-010282, TC-010283, TC-010283 (step 2), TC-010284, TC-010284 (step 2), TC-010285, TC-010286</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>158</code></td><td>176</td><td>3</td><td>TC-010111 (step 2), TC-010148 (step 2), TC-010213 (step 2)</td></tr><tr><td>5</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>164</code></td><td>182</td><td>3</td><td>TC-010110 (step 2), TC-010147 (step 2), TC-010212 (step 2)</td></tr><tr><td>6</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>165</code></td><td>183</td><td>153</td><td>TC-010085, TC-010086, TC-010088, TC-010089, TC-010090, TC-010091, TC-010093, TC-010094, TC-010100, TC-010101, TC-010102, TC-010103, TC-010104, TC-010107, TC-010108, TC-010109, TC-010109 (step 2), TC-010110, TC-010111, TC-010112, TC-010112 (step 2), TC-010113, TC-010117, TC-010119, TC-010120, TC-010121, TC-010122, TC-010123, TC-010124, TC-010125, TC-010126, TC-010127, TC-010129, TC-010130, TC-010131, TC-010132, TC-010134, TC-010135, TC-010140, TC-010141, TC-010142, TC-010143, TC-010146, TC-010146 (step 2), TC-010147, TC-010148, TC-010149, TC-010149 (step 2), TC-010150, TC-010153, TC-010154, TC-010156, TC-010190, TC-010191, TC-010193, TC-010194, TC-010195, TC-010196, TC-010198, TC-010199, TC-010204, TC-010205, TC-010206, TC-010207, TC-010210, TC-010211, TC-010211 (step 2), TC-010212, TC-010213, TC-010214, TC-010214 (step 2), TC-010215, TC-010218, TC-010219, TC-010221, TC-010222, TC-010223, TC-010224, TC-010225, TC-010225 (step 2), TC-010226, TC-010226 (step 2), TC-010226 (step 3), TC-010227, TC-010227 (step 2), TC-010228, TC-010228 (step 2), TC-010229, TC-010229 (step 2), TC-010230, TC-010232, TC-010232 (step 2), TC-010234, TC-010235, TC-010236, TC-010237, TC-010237 (step 2), TC-010238, TC-010238 (step 2), TC-010238 (step 3), TC-010239, TC-010239 (step 2), TC-010240, TC-010240 (step 2), TC-010241, TC-010241 (step 2), TC-010242, TC-010243, TC-010243 (step 2), TC-010244, TC-010257, TC-010258, TC-010259, TC-010260, TC-010260 (step 2), TC-010261, TC-010261 (step 2), TC-010261 (step 3), TC-010262, TC-010262 (step 2), TC-010263, TC-010263 (step 2), TC-010264, TC-010264 (step 2), TC-010265, TC-010266, TC-010266 (step 2), TC-010267, TC-010268, TC-010269, TC-010270, TC-010270 (step 2), TC-010271, TC-010271 (step 2), TC-010272, TC-010274, TC-010274 (step 2), TC-010275, TC-010276, TC-010277, TC-010277 (step 2), TC-010278, TC-010278 (step 2), TC-010279, TC-010280, TC-010287, TC-010288, TC-010289, TC-010289 (step 2), TC-010290, TC-010290 (step 2), TC-010291, TC-010292</td></tr></tbody></table>

</details>

---

## Defect 2: Track 2 data is longer than 37 characters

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

**85 test cases · 112 test data files** (74 positive / 11 negative)<br>**DEV status of these test cases:** `pending_sme` 85 · `needs_client_input` 85 · `requires_review` 81<br>**Example:** **TC-010085**<br>**Test case IDs:** TC-010085..TC-010086, TC-010088..TC-010091, TC-010093..TC-010094, TC-010100..TC-010104, TC-010107..TC-010113, TC-010117, TC-010119..TC-010127, TC-010129..TC-010132, TC-010134..TC-010135, TC-010140..TC-010143, TC-010146..TC-010150, TC-010153..TC-010154, TC-010156, TC-010222..TC-010230, TC-010232, TC-010234..TC-010244, TC-010268..TC-010272, TC-010274..TC-010280, TC-010293..TC-010294, TC-010296..TC-010297<br>

<details><summary>All 85 test cases (ID - name)</summary>

• **TC-010085** (BR29_TS1_TC1) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)<br>• TC-010086 (BR29_TS1_TC2) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 083]<br>• TC-010088 (BR29_TS1_TC3) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved<br>• TC-010089 (BR29_TS1_TC4) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved<br>• TC-010090 (BR29_TS1_TC5) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-010091 (BR29_TS1_TC6) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Customer Name → approved<br>• TC-010093 (BR29_TS1_TC7) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-010094 (BR29_TS1_TC8) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Cardholder Language → approved<br>• TC-010100 (BR29_TS1_TC9) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (US / Canada terminal with the table sent (not validated)) → approved (to confirm)<br>• TC-010101 (BR29_TS1_TC10) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm)<br>• TC-010102 (BR29_TS1_TC11) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved<br>• TC-010103 (BR29_TS1_TC12) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = online_pin → approved<br>• TC-010104 (BR29_TS1_TC13) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fleet Data Segment sent → approved (to confirm)<br>• TC-010107 (BR29_TS1_TC14) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 with the table sent) → approved<br>• TC-010108 (BR29_TS1_TC15) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 without the table) → declined (to confirm)<br>• TC-010109 (BR29_TS1_TC16) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-010110 (BR29_TS1_TC17) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-010111 (BR29_TS1_TC18) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-010112 (BR29_TS1_TC19) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-010113 (BR29_TS1_TC20) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-010117 (BR29_TS1_TC21) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-010119 (BR29_TS1_TC22) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-010120 (BR29_TS1_TC23) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-010121 (BR29_TS1_TC24) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-010122 (BR29_TS1_TC25) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Time-out Reversal (support to confirm) → outcome awaits SME<br>• TC-010123 (BR29_TS1_TC26) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → outcome awaits SME<br>• TC-010124 (BR29_TS1_TC27) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Balance Inquiry (support to confirm) → outcome awaits SME<br>• TC-010125 (BR29_TS1_TC28) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME<br>• TC-010126 (BR29_TS2_TC1) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-010127 (BR29_TS2_TC2) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 083] (support to confirm)<br>• TC-010129 (BR29_TS2_TC3) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-010130 (BR29_TS2_TC4) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-010131 (BR29_TS2_TC5) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-010132 (BR29_TS2_TC6) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-010134 (BR29_TS2_TC7) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-010135 (BR29_TS2_TC8) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-010140 (BR29_TS2_TC9) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-010141 (BR29_TS2_TC10) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-010142 (BR29_TS2_TC11) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-010143 (BR29_TS2_TC12) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fleet Data Segment sent → approved (to confirm) (support to confirm)<br>• TC-010146 (BR29_TS2_TC13) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-010147 (BR29_TS2_TC14) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-010148 (BR29_TS2_TC15) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-010149 (BR29_TS2_TC16) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-010150 (BR29_TS2_TC17) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-010153 (BR29_TS2_TC18) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-010154 (BR29_TS2_TC19) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-010156 (BR29_TS2_TC20) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-010222 (BR29_TS5_TC1) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm)<br>• TC-010223 (BR29_TS5_TC2) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm) [Card Type 083]<br>• TC-010224 (BR29_TS5_TC3) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only with Fleet Data Segment sent → approved (to confirm)<br>• TC-010225 (BR29_TS5_TC4) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved<br>• TC-010226 (BR29_TS5_TC5) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-010227 (BR29_TS5_TC6) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm)<br>• TC-010228 (BR29_TS5_TC7) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm)<br>• TC-010229 (BR29_TS5_TC8) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-010230 (BR29_TS5_TC9) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-010232 (BR29_TS5_TC10) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-010234 (BR29_TS6_TC2) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) (support to confirm)<br>• TC-010235 (BR29_TS6_TC3) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) [Card Type 083] (support to confirm)<br>• TC-010236 (BR29_TS6_TC4) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Fleet Data Segment sent → approved (to confirm) (support to confirm)<br>• TC-010237 (BR29_TS6_TC5) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-010238 (BR29_TS6_TC6) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-010239 (BR29_TS6_TC7) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-010240 (BR29_TS6_TC8) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-010241 (BR29_TS6_TC9) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-010242 (BR29_TS6_TC10) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-010243 (BR29_TS6_TC11) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-010244 (BR29_TS6_TC12) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-010268 (BR29_TS9_TC3) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm)<br>• TC-010269 (BR29_TS9_TC4) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 083]<br>• TC-010270 (BR29_TS9_TC5) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved<br>• TC-010271 (BR29_TS9_TC6) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved<br>• TC-010272 (BR29_TS9_TC7) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-010274 (BR29_TS9_TC8) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return (not supported for this card) → declined (to confirm)<br>• TC-010275 (BR29_TS10_TC1) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-010276 (BR29_TS10_TC2) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 083] (support to confirm)<br>• TC-010277 (BR29_TS10_TC3) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved (support to confirm)<br>• TC-010278 (BR29_TS10_TC4) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved (support to confirm)<br>• TC-010279 (BR29_TS10_TC5) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-010280 (BR29_TS10_TC6) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-010293 (BR29_TS6_TC1) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only Product Code one byte over its documented maximum length (3) → declined (support to confirm)<br>• TC-010294 (BR29_TS9_TC1) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return Required field Account Number omitted → declined<br>• TC-010296 (BR29_TS57_TC1) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet SAMPLE Petroleum POS Magnetic Stripe Authorization Only Driver/Identification Number one byte over its documented maximum length (10) → declined<br>• TC-010297 (BR29_TS9_TC2) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return Required field Terminal Identifier omitted → declined

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field format)<br>`D-FLD-013` · High

</td>
<td align="left" valign="top">

**For a Track 2 read, Account Number plus Card Discretionary Block Data is at most 37 characters.**<br><br>**Why this is a defect:** 2026-5 limits the combined Account Number and Card Discretionary Block Data to 37 characters for Track 2 data.<br><br>**Effect:** The track data cannot come from a real card; the host rejects or truncates it, so card-present swipe tests use impossible data.<br><br>**Fix:** Use a realistic Track 2: account number + = + YYMM + service code + discretionary data, 37 characters at most.<br><br>**Review:** ❌ confirmed - Account Number (24) plus Card Discretionary Block Data (51) exceed the 37-character Track 2 limit (p.371) on magnetic-stripe track reads (PAN Entry Mode 90/91/80/02, p.638).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.371 (13-31)**, 13.2 Element 12 Card Discretionary Block Data: "Account Number and Card Discretionary Block Data combined do not exceed 76 characters for Track 1 or 37 characters for Track 2." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=371>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.638 (J-1)**, Appendix J Valid Point-of-Service Entry Mode Codes: "Magnetic stripe read with full track data1 sent to the host" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=638>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.638 (J-1)**, Appendix J Valid Point-of-Service Entry Mode Codes: "Full contactless magnetic stripe read with track data1 sent to the host" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=638>)

</td>
<td align="left" valign="top">

**Worked example - TC-010085** (BR29_TS1_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-010085.json](<../../../Full-run-11_Dec/acormida_bp_paypoint_fleet/test_data/TD-TC-010085.json>))

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "165",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "053"
      },
      "AccountNumber": "171593587954181006011376",
      "CardDiscretionaryBlockData": "233005548532708203266300412970223289777236498930096",  // ❌ ACTUAL "233005548532708203266300412970223289777236498930096" → ✅ EXPECTED: Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)  [D-FLD-013]
      "EncryptedPINBlockData": "68B8E8DC809AC917DEA0A85A3765BC61F51C",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "100851",
      "ApprovalNumber": "TGFCKI",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "8426570418",
      "JobNumber": "5376906102",
      "DriverIdentificationNumber": "8059292047",
      "FleetEmployeeNumber": "4357548576",
      "License": "8757487957",
      "JobID": "586388671670",
      "Department": "775724391151",
      "CustomerData": "537713698202",
      "UserID": "155127572167",
      "VehicleID": "27201019",
      "FleetTag1": "",
      "FleetTag2": "",
      "FleetTag3": "",
      "FleetTag4": "",
      "FleetTag5": ""
    },
    "Product Code Data Segment": {
      "SegmentType": "102",
      "SegmentLength": "029",
      "ServiceLevel": "F",
      "NumberofProducts": "01",
      "ProductCode": "001",
      "UnitofMeasure": "G",
      "Quantity": "01",
      "UnitPrice": "21503",
      "ProductAmount": "1503"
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

**What is wrong:** Step 1 **Standard Message Data Segment → CardDiscretionaryBlockData**<br>• **Actual** = `233005548532708203266300412970223289777236498930096` ❌<br>• **Expected** = Account Number + Card Discretionary Block Data of at most 37 characters (Track 2) ✅<br>• **Note**: PAN Entry Mode 90: Account Number 24 + Card Discretionary Block Data 51 = 75 characters<br><br>**Check by hand:** [TD-TC-010085.json](<../../../Full-run-11_Dec/acormida_bp_paypoint_fleet/test_data/TD-TC-010085.json>) → `/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData` → [PDF p.371](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=371>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 112 occurrences of D-FLD-013 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>000996447102975883897889167504574456379862728618906</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-010268</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>007596552920742674433559280475935210830294091074553</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-010293</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>060867138788464855324368550831919204116659425599003</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-010242</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>068440357839285486213271728734355893935510975145512</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-010150</td></tr><tr><td>5</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>089463342115713444439513757785862025581751594170672</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>13</td><td>TC-010126, TC-010129, TC-010130, TC-010131, TC-010132, TC-010134, TC-010135, TC-010140, TC-010141, TC-010142, TC-010153, TC-010154, TC-010156</td></tr><tr><td>6</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>109202161878293917537127816391850186543589451904241</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-010269</td></tr><tr><td>7</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>120988424831806775038957612144922256509714257373401</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-010124</td></tr><tr><td>8</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>192553977689723766852840416308491411017147470347105</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-010148</td></tr><tr><td>9</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>199899056365478735323811831562748720232637814957632</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-010234, TC-010244</td></tr><tr><td>10</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>206995906906633246227018374226582861183421641972905</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-010241, TC-010241 (step 2)</td></tr><tr><td>11</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>223904589096236263771912436173057762456548824478881</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-010275, TC-010280</td></tr><tr><td>12</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>233005548532708203266300412970223289777236498930096</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>15</td><td>TC-010085, TC-010088, TC-010089, TC-010090, TC-010091, TC-010093, TC-010094, TC-010100, TC-010101, TC-010102, TC-010103, TC-010107, TC-010108, TC-010117, TC-010119</td></tr><tr><td>13</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>240800742391908829897788861433903396188003839185729</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-010223</td></tr><tr><td>14</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>243473354258810702261154530154263595975055135104291</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-010229, TC-010229 (step 2)</td></tr><tr><td>15</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>269787517794017291448968474103359072814443958992028</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-010271, TC-010271 (step 2)</td></tr><tr><td>16</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>271696264029277960845378322146710449594529080198656</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-010224</td></tr><tr><td>17</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>300152660108378483578303902822249672766998985258179</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-010227, TC-010227 (step 2)</td></tr><tr><td>18</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>306220561754405117570576489398372475041251349653642</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-010127</td></tr><tr><td>19</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>310303792650626823339645680209386521576297783179660</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-010225, TC-010225 (step 2)</td></tr><tr><td>20</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>321881255862447836114485969833180495196846488846554</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-010274, TC-010274 (step 2)</td></tr><tr><td>21</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>325601868358090829607030749928771539597932035081147</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-010086</td></tr><tr><td>22</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>344770283004403754266619134968459123471242747322539</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-010122</td></tr><tr><td>23</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>355620828935563392067813434753106146863324283302894</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-010110, TC-010110 (step 2)</td></tr><tr><td>24</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>391433015730146677585927613268857044443727776026141</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-010123</td></tr><tr><td>25</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>393800191087934726801142930935719273807611820031378</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-010237, TC-010237 (step 2)</td></tr><tr><td>26</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>398781630745988590960515696138837516974569274054402</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-010111 (step 2)</td></tr><tr><td>27</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>417427524031076513513491823990940678539130985330082</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-010222</td></tr><tr><td>28</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>423572473231372933883985446168009900582693332762513</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-010236</td></tr><tr><td>29</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>433057651171124704059287234915403199143269898500007</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-010297</td></tr><tr><td>30</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>440216802587415866585669534845284472342827990240776</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-010238, TC-010238 (step 2), TC-010238 (step 3)</td></tr><tr><td>31</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>508752423427894642769833160815373778555181608316243</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-010149, TC-010149 (step 2)</td></tr><tr><td>32</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>532495957661998201906132603163512988871569673446155</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-010125</td></tr><tr><td>33</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>541944868323939250984439544936555946157167329626900</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-010279</td></tr><tr><td>34</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>542455053615562315885248933061941236532915683354828</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-010111</td></tr><tr><td>35</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>554809424759190853529173564104485814689331254492600</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-010294</td></tr><tr><td>36</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>562054548098500825659112332685282863661796215820426</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-010272</td></tr><tr><td>37</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>567627981555078127888447062062535183567638202366703</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-010120</td></tr><tr><td>38</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>570619101082289398841979361820248696411747310917616</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-010276</td></tr><tr><td>39</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>604566758835614858520582832105029882273453461599998</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-010235</td></tr><tr><td>40</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>614633648579744627375101013011068159162620072326487</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-010148 (step 2)</td></tr><tr><td>41</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>641419136781186985050935636143350663885686731001369</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-010230</td></tr><tr><td>42</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>707347513097231018827872639967094047855169577841449</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-010243, TC-010243 (step 2)</td></tr><tr><td>43</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>712254059940402786488461480518485553800042698991891</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-010239, TC-010239 (step 2)</td></tr><tr><td>44</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>740006211999010793113704513900259578660366642665333</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-010147, TC-010147 (step 2)</td></tr><tr><td>45</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>749434933855987629902868298824458463477631259004805</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-010240, TC-010240 (step 2)</td></tr><tr><td>46</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>753402602194573053004336802289367605381678550791067</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-010277, TC-010277 (step 2)</td></tr><tr><td>47</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>768253849832185114753696569158804799732171663515531</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-010104</td></tr><tr><td>48</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>769459742819408424645417055251717422389641925130828</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-010270, TC-010270 (step 2)</td></tr><tr><td>49</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>770575397523803697186062503861698998986315937284368</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-010113</td></tr><tr><td>50</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>786506197127525704219901724161098366538464047567356</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-010121</td></tr><tr><td>51</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>852444849197950366029487562863317206215126184691751</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-010226, TC-010226 (step 2), TC-010226 (step 3)</td></tr><tr><td>52</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>941403064052123500234365306036177313162510306193644</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-010232, TC-010232 (step 2)</td></tr><tr><td>53</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>952120455146850470919993302397126632544440351026581</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-010143</td></tr><tr><td>54</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>963435047061839779781697633317717660687718619770776</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-010146, TC-010146 (step 2)</td></tr><tr><td>55</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>965127990413823402539169244242531077129669307337767</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-010278, TC-010278 (step 2)</td></tr><tr><td>56</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>966452115479122907171832548450796840099200257560819</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-010109, TC-010109 (step 2)</td></tr><tr><td>57</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>985239459703180464198083622570963313763740479432997</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-010296</td></tr><tr><td>58</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>989436088796521733189176519849958031520701499874898</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-010112, TC-010112 (step 2)</td></tr><tr><td>59</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>998502971834118798863361042323078676829565390681982</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-010228, TC-010228 (step 2)</td></tr></tbody></table>

</details>

---

## Defect 3: Approval Number sent on an original purchase request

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

**85 test cases · 85 test data files** (81 positive / 4 negative)<br>**DEV status of these test cases:** `pending_sme` 85 · `needs_client_input` 85 · `requires_review` 85<br>**Example:** **TC-010085**<br>**Test case IDs:** TC-010085..TC-010086, TC-010088..TC-010091, TC-010093..TC-010094, TC-010100..TC-010104, TC-010107..TC-010113, TC-010117, TC-010119..TC-010120, TC-010126..TC-010127, TC-010129..TC-010132, TC-010134..TC-010135, TC-010140..TC-010143, TC-010146..TC-010150, TC-010153..TC-010154, TC-010156..TC-010158, TC-010160..TC-010163, TC-010165..TC-010166, TC-010172..TC-010175, TC-010178..TC-010183, TC-010186..TC-010187, TC-010189..TC-010191, TC-010193..TC-010196, TC-010198..TC-010199, TC-010204..TC-010207, TC-010210..TC-010215, TC-010218..TC-010219, TC-010221<br>

<details><summary>All 85 test cases (ID - name)</summary>

• **TC-010085** (BR29_TS1_TC1) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)<br>• TC-010086 (BR29_TS1_TC2) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 083]<br>• TC-010088 (BR29_TS1_TC3) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved<br>• TC-010089 (BR29_TS1_TC4) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved<br>• TC-010090 (BR29_TS1_TC5) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-010091 (BR29_TS1_TC6) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Customer Name → approved<br>• TC-010093 (BR29_TS1_TC7) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-010094 (BR29_TS1_TC8) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Cardholder Language → approved<br>• TC-010100 (BR29_TS1_TC9) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (US / Canada terminal with the table sent (not validated)) → approved (to confirm)<br>• TC-010101 (BR29_TS1_TC10) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm)<br>• TC-010102 (BR29_TS1_TC11) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved<br>• TC-010103 (BR29_TS1_TC12) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = online_pin → approved<br>• TC-010104 (BR29_TS1_TC13) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fleet Data Segment sent → approved (to confirm)<br>• TC-010107 (BR29_TS1_TC14) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 with the table sent) → approved<br>• TC-010108 (BR29_TS1_TC15) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 without the table) → declined (to confirm)<br>• TC-010109 (BR29_TS1_TC16) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-010110 (BR29_TS1_TC17) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-010111 (BR29_TS1_TC18) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-010112 (BR29_TS1_TC19) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-010113 (BR29_TS1_TC20) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-010117 (BR29_TS1_TC21) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-010119 (BR29_TS1_TC22) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-010120 (BR29_TS1_TC23) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-010126 (BR29_TS2_TC1) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-010127 (BR29_TS2_TC2) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 083] (support to confirm)<br>• TC-010129 (BR29_TS2_TC3) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-010130 (BR29_TS2_TC4) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-010131 (BR29_TS2_TC5) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-010132 (BR29_TS2_TC6) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-010134 (BR29_TS2_TC7) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-010135 (BR29_TS2_TC8) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-010140 (BR29_TS2_TC9) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-010141 (BR29_TS2_TC10) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-010142 (BR29_TS2_TC11) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-010143 (BR29_TS2_TC12) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fleet Data Segment sent → approved (to confirm) (support to confirm)<br>• TC-010146 (BR29_TS2_TC13) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-010147 (BR29_TS2_TC14) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-010148 (BR29_TS2_TC15) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-010149 (BR29_TS2_TC16) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-010150 (BR29_TS2_TC17) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-010153 (BR29_TS2_TC18) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-010154 (BR29_TS2_TC19) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-010156 (BR29_TS2_TC20) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-010157 (BR29_TS3_TC1) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-010158 (BR29_TS3_TC2) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) [Card Type 083] (support to confirm)<br>• TC-010160 (BR29_TS3_TC3) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-010161 (BR29_TS3_TC4) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-010162 (BR29_TS3_TC5) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-010163 (BR29_TS3_TC6) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-010165 (BR29_TS3_TC7) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-010166 (BR29_TS3_TC8) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-010172 (BR29_TS3_TC9) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-010173 (BR29_TS3_TC10) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-010174 (BR29_TS3_TC11) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-010175 (BR29_TS3_TC12) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Fleet Data Segment sent → approved (to confirm) (support to confirm)<br>• TC-010178 (BR29_TS3_TC13) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with track = 1 → approved (support to confirm)<br>• TC-010179 (BR29_TS3_TC14) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-010180 (BR29_TS3_TC15) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-010181 (BR29_TS3_TC16) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-010182 (BR29_TS3_TC17) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-010183 (BR29_TS3_TC18) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-010186 (BR29_TS3_TC19) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-010187 (BR29_TS3_TC20) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-010189 (BR29_TS3_TC21) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-010190 (BR29_TS4_TC1) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-010191 (BR29_TS4_TC2) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) [Card Type 083] (support to confirm)<br>• TC-010193 (BR29_TS4_TC3) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-010194 (BR29_TS4_TC4) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-010195 (BR29_TS4_TC5) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-010196 (BR29_TS4_TC6) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-010198 (BR29_TS4_TC7) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-010199 (BR29_TS4_TC8) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-010204 (BR29_TS4_TC9) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-010205 (BR29_TS4_TC10) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-010206 (BR29_TS4_TC11) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-010207 (BR29_TS4_TC12) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fleet Data Segment sent → approved (to confirm) (support to confirm)<br>• TC-010210 (BR29_TS4_TC13) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)<br>• TC-010211 (BR29_TS4_TC14) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-010212 (BR29_TS4_TC15) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-010213 (BR29_TS4_TC16) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-010214 (BR29_TS4_TC17) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-010215 (BR29_TS4_TC18) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-010218 (BR29_TS4_TC19) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-010219 (BR29_TS4_TC20) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-010221 (BR29_TS4_TC21) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field presence)<br>`D-PRS-002` · High

</td>
<td align="left" valign="top">

**An original purchase request (not a completion of a prior authorization) must not carry an Approval Number.**<br><br>**Why this is a defect:** 2026-5 states that a Purchase Request that includes an Approval Number is considered preauthorized and BUYPASS does not go out for authorization.<br><br>**Effect:** The host treats the purchase as an already-approved completion, so the issuer authorization the test intends to exercise never happens.<br><br>**Fix:** Leave Approval Number empty (keep its Field Separator) on original purchase requests; populate it only on completions and reversals that reference a prior approval.<br><br>**Review:** ❌ confirmed - A new purchase carries an Approval Number, so per Element 5 (p.368) the Purchase Request is treated as preauthorized and is not authorized online.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.368 (13-28)**, 13.2 Element 5 Approval Number: "If it is included in a Purchase Request, then the Purchase Request is considered preauthorized, and BUYPASS does not go out for authorization." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=368>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.545 (G-1)**, Appendix G Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=545>)

</td>
<td align="left" valign="top">

**Worked example - TC-010085** (BR29_TS1_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-010085.json](<../../../Full-run-11_Dec/acormida_bp_paypoint_fleet/test_data/TD-TC-010085.json>))

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "165",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "053"
      },
      "AccountNumber": "171593587954181006011376",
      "CardDiscretionaryBlockData": "233005548532708203266300412970223289777236498930096",
      "EncryptedPINBlockData": "68B8E8DC809AC917DEA0A85A3765BC61F51C",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "100851",
      "ApprovalNumber": "TGFCKI",  // ❌ ACTUAL "TGFCKI" → ✅ EXPECTED: (not populated on an original Purchase request)  [D-PRS-002]
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "8426570418",
      "JobNumber": "5376906102",
      "DriverIdentificationNumber": "8059292047",
      "FleetEmployeeNumber": "4357548576",
      "License": "8757487957",
      "JobID": "586388671670",
      "Department": "775724391151",
      "CustomerData": "537713698202",
      "UserID": "155127572167",
      "VehicleID": "27201019",
      "FleetTag1": "",
      "FleetTag2": "",
      "FleetTag3": "",
      "FleetTag4": "",
      "FleetTag5": ""
    },
    "Product Code Data Segment": {
      "SegmentType": "102",
      "SegmentLength": "029",
      "ServiceLevel": "F",
      "NumberofProducts": "01",
      "ProductCode": "001",
      "UnitofMeasure": "G",
      "Quantity": "01",
      "UnitPrice": "21503",
      "ProductAmount": "1503"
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

**What is wrong:** Step 1 **Standard Message Data Segment → ApprovalNumber**<br>• **Actual** = `TGFCKI` ❌<br>• **Expected** = (not populated on an original Purchase request) ✅<br><br>**Check by hand:** [TD-TC-010085.json](<../../../Full-run-11_Dec/acormida_bp_paypoint_fleet/test_data/TD-TC-010085.json>) → `/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber` → [PDF p.368](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=368>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 85 occurrences of D-PRS-002 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>427ELY</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-010182</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>59AR4R</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-010113</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>6PB74Y</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-010214</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>8IY8T7</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-010147</td></tr><tr><td>5</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>8SSC6E</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-010112</td></tr><tr><td>6</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>96TI71</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-010109</td></tr><tr><td>7</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>CCPWZF</code></td><td>(not populated on an original Purchase request)</td><td>16</td><td>TC-010190, TC-010191, TC-010193, TC-010194, TC-010195, TC-010196, TC-010198, TC-010199, TC-010204, TC-010205, TC-010206, TC-010207, TC-010210, TC-010218, TC-010219, TC-010221</td></tr><tr><td>8</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>CK1VXD</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-010179</td></tr><tr><td>9</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>IA3FL1</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-010110</td></tr><tr><td>10</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>KQPK94</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-010180</td></tr><tr><td>11</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>NUQ1BL</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-010183</td></tr><tr><td>12</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>NW574H</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-010148</td></tr><tr><td>13</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>O7Z6YS</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-010211</td></tr><tr><td>14</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>P3BZ5Y</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-010149</td></tr><tr><td>15</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>P9OT60</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-010181</td></tr><tr><td>16</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>PBEIWO</code></td><td>(not populated on an original Purchase request)</td><td>16</td><td>TC-010157, TC-010158, TC-010160, TC-010161, TC-010162, TC-010163, TC-010165, TC-010166, TC-010172, TC-010173, TC-010174, TC-010175, TC-010178, TC-010186, TC-010187, TC-010189</td></tr><tr><td>17</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>QP65JE</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-010111</td></tr><tr><td>18</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>RX6FBZ</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-010215</td></tr><tr><td>19</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>T5AP3R</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-010150</td></tr><tr><td>20</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>TGFCKI</code></td><td>(not populated on an original Purchase request)</td><td>18</td><td>TC-010085, TC-010086, TC-010088, TC-010089, TC-010090, TC-010091, TC-010093, TC-010094, TC-010100, TC-010101, TC-010102, TC-010103, TC-010104, TC-010107, TC-010108, TC-010117, TC-010119, TC-010120</td></tr><tr><td>21</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>THWUG0</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-010146</td></tr><tr><td>22</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>UPHT0G</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-010213</td></tr><tr><td>23</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>W38XY4</code></td><td>(not populated on an original Purchase request)</td><td>15</td><td>TC-010126, TC-010127, TC-010129, TC-010130, TC-010131, TC-010132, TC-010134, TC-010135, TC-010140, TC-010141, TC-010142, TC-010143, TC-010153, TC-010154, TC-010156</td></tr><tr><td>24</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>YGGPM4</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-010212</td></tr></tbody></table>

</details>

---

## Defect 4: Totals Request is sent without the merchant password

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

**20 test cases · 20 test data files** (20 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 20 · `needs_client_input` 20 · `requires_review` 20<br>**Example:** **TC-010112**<br>**Test case IDs:** TC-010112..TC-010113, TC-010149..TC-010150, TC-010182..TC-010183, TC-010214..TC-010215, TC-010229..TC-010230, TC-010241..TC-010242, TC-010252..TC-010253, TC-010264..TC-010265, TC-010272, TC-010279, TC-010285, TC-010291<br>

<details><summary>All 20 test cases (ID - name)</summary>

• **TC-010112** (BR29_TS1_TC19) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-010113 (BR29_TS1_TC20) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-010149 (BR29_TS2_TC16) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-010150 (BR29_TS2_TC17) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-010182 (BR29_TS3_TC17) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-010183 (BR29_TS3_TC18) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-010214 (BR29_TS4_TC17) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-010215 (BR29_TS4_TC18) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-010229 (BR29_TS5_TC8) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-010230 (BR29_TS5_TC9) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-010241 (BR29_TS6_TC9) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-010242 (BR29_TS6_TC10) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-010252 (BR29_TS7_TC8) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-010253 (BR29_TS7_TC9) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-010264 (BR29_TS8_TC8) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-010265 (BR29_TS8_TC9) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-010272 (BR29_TS9_TC7) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-010279 (BR29_TS10_TC5) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-010285 (BR29_TS11_TC5) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-010291 (BR29_TS12_TC5) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 105 Totals data)<br>`D-TOT-010` · High

</td>
<td align="left" valign="top">

**Every Totals Request carries the merchant's totals password: up to six digits, right-aligned with spaces when shorter.**<br><br>**Why this is a defect:** ATL105 2026-5 states that the password is required for a totals request and is matched against the password in the merchant profile at BUYPASS.<br><br>**Effect:** Without the password the host cannot match the merchant profile, so the approved totals the test expects cannot be returned.<br><br>**Fix:** Populate Password with the merchant profile password, right-aligned with spaces to six characters.<br><br>**Review:** ❌ confirmed - The Totals Request has no Password although Element 65 (p.396) requires it for a totals request.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.396 (13-56)**, 13.2 Element 65 Password: "Password required for totals request or electronic mail request. This is matched against the password defined in the merchant's profile at BUYPASS. If entry is less than six characters long, right-align the entry using spaces." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=396>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.77 (9-13)**, 9.3 Host Totals: "When requesting host totals, the device displays a prompt for entering a password and date. The password must match the data in the BUYPASS merchant profile that is obtained via a Table Load." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=77>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.235 (12-18)**, 12.6 Totals Data Segment: "7 65 Password 6 C Identifies the end-of-day function's password." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=235>)

</td>
<td align="left" valign="top">

**Worked example - TC-010112** (BR29_TS1_TC19) · Positive · running_total<br>**Name:** *BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request; step 2 reversal (Transaction Type 8, entry mode 90) → Financial Transaction Request; step 3 totals (Transaction Type None, entry mode None) → Totals Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-010112.step1.purchase.json](<../../../Full-run-11_Dec/acormida_bp_paypoint_fleet/test_data/TD-TC-010112.step1.purchase.json>))

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "165",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "053"
      },
      "AccountNumber": "467173011513467747634255",
      "CardDiscretionaryBlockData": "989436088796521733189176519849958031520701499874898",
      "EncryptedPINBlockData": "EB71002E019098261E4669AC90CB755EE700",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "101121",
      "ApprovalNumber": "8SSC6E",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "1160101862",
      "JobNumber": "0066395759",
      "DriverIdentificationNumber": "5344664255",
      "FleetEmployeeNumber": "2276370146",
      "License": "0591201804",
      "JobID": "629924900953",
      "Department": "941103678347",
      "CustomerData": "849076462615",
      "UserID": "262351371607",
      "VehicleID": "06887172",
      "FleetTag1": "",
      "FleetTag2": "",
      "FleetTag3": "",
      "FleetTag4": "",
      "FleetTag5": ""
    },
    "Product Code Data Segment": {
      "SegmentType": "102",
      "SegmentLength": "029",
      "ServiceLevel": "F",
      "NumberofProducts": "01",
      "ProductCode": "001",
      "UnitofMeasure": "G",
      "Quantity": "01",
      "UnitPrice": "21503",
      "ProductAmount": "1503"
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

<br>**Step 2 - reversal - Financial Transaction Request** ([TD-TC-010112.step2.reversal.json](<../../../Full-run-11_Dec/acormida_bp_paypoint_fleet/test_data/TD-TC-010112.step2.reversal.json>))

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "165",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "8",
        "CardType": "053"
      },
      "AccountNumber": "467173011513467747634255",
      "CardDiscretionaryBlockData": "989436088796521733189176519849958031520701499874898",
      "EncryptedPINBlockData": "330DA7F7A5264DCC3F21A6A338068BC956A0",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "101121",
      "ApprovalNumber": "0DDPBT",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "5500189968",
      "JobNumber": "4033893883",
      "DriverIdentificationNumber": "1245404207",
      "FleetEmployeeNumber": "3644114364",
      "License": "9303173877",
      "JobID": "561602328555",
      "Department": "761430817340",
      "CustomerData": "365175865979",
      "UserID": "954450018275",
      "VehicleID": "94939016",
      "FleetTag1": "",
      "FleetTag2": "",
      "FleetTag3": "",
      "FleetTag4": "",
      "FleetTag5": ""
    },
    "Product Code Data Segment": {
      "SegmentType": "102",
      "SegmentLength": "029",
      "ServiceLevel": "F",
      "NumberofProducts": "01",
      "ProductCode": "001",
      "UnitofMeasure": "G",
      "Quantity": "01",
      "UnitPrice": "21503",
      "ProductAmount": "1503"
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

<br>**Step 3 - totals - Totals Request** ([TD-TC-010112.step3.totals.json](<../../../Full-run-11_Dec/acormida_bp_paypoint_fleet/test_data/TD-TC-010112.step3.totals.json>))

```jsonc
{
  "Totals Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "01",
    "Totals Data Segment": {
      "SegmentType": "105",
      "SegmentLength": "084",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": "990",
      "EmployeeNumber": "",
      "Password": "",  // ❌ ACTUAL "" → ✅ EXPECTED: merchant password: up to 6 digits, right-aligned with spaces to 6  [D-TOT-010]
      "TotalsDate": "111111",
      "HardwareVersion": "IRX12U6E",
      "SoftwareVersion": "JQBGM1CA",
      "FirmwareVersion": "VOPY1INK",
      "SequenceNumber": "101122",
      "CurrencyCode": "840",
      "GrandTotal": "00000000"
    }
  }
}
```

**What is wrong:** Step 3 **Totals Data Segment → Password**<br>• **Actual** = `(empty)` ❌<br>• **Expected** = merchant password: up to 6 digits, right-aligned with spaces to 6 ✅<br>• **Note**: Password is required for a Totals Request<br><br>**Check by hand:** [TD-TC-010112.step3.totals.json](<../../../Full-run-11_Dec/acormida_bp_paypoint_fleet/test_data/TD-TC-010112.step3.totals.json>) → `/Totals Request/Totals Data Segment/Password` → [PDF p.396](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=396>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 20 occurrences of D-TOT-010 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Totals Request/Totals Data Segment/Password</code></td><td><code>(empty)</code></td><td>merchant password: up to 6 digits, right-aligned with spaces to 6</td><td>20</td><td>TC-010112 (step 3), TC-010113 (step 2), TC-010149 (step 3), TC-010150 (step 2), TC-010182 (step 3), TC-010183 (step 2), TC-010214 (step 3), TC-010215 (step 2), TC-010229 (step 3), TC-010230 (step 2), TC-010241 (step 3), TC-010242 (step 2), TC-010252 (step 3), TC-010253 (step 2), TC-010264 (step 3), TC-010265 (step 2), TC-010272 (step 2), TC-010279 (step 2), TC-010285 (step 2), TC-010291 (step 2)</td></tr></tbody></table>

</details>

---

## Defect 5: Product amounts do not add up to the Standard Message amounts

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

**8 test cases · 8 test data files** (8 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 8 · `needs_client_input` 8 · `requires_review` 8<br>**Example:** **TC-010110**<br>**Test case IDs:** TC-010110..TC-010111, TC-010147..TC-010148, TC-010180..TC-010181, TC-010212..TC-010213<br>

<details><summary>All 8 test cases (ID - name)</summary>

• **TC-010110** (BR29_TS1_TC17) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-010111 (BR29_TS1_TC18) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-010147 (BR29_TS2_TC14) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-010148 (BR29_TS2_TC15) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-010180 (BR29_TS3_TC15) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-010181 (BR29_TS3_TC16) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-010212 (BR29_TS4_TC15) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-010213 (BR29_TS4_TC16) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 102 Product Code data)<br>`D-PRD-008` · High

</td>
<td align="left" valign="top">

**The Product Amounts in the Product Code Data Segment, with negative codes subtracted, add up to the sum of Fuel Purchase Amount, Nonfuel Amount, Tax Amount and Cash Amount in the Standard Message Data Segment.**<br><br>**Why this is a defect:** ATL105 2026-5 requires the total of product amounts in the segment to equal the total of the fuel, nonfuel, tax and cash amounts in the Standard Message Data Segment.<br><br>**Effect:** The request contradicts itself, so the host can reject it and the transaction amount under test is not the one described by the product data.<br><br>**Fix:** Align the product lines with the Standard Message amounts so that both totals are equal.<br><br>**Review:** ❌ confirmed - On follow-up steps the DEV fills Nonfuel Amount and the single Product Amount from the same response value (runtime link, provisional) but keeps Fuel Purchase, Tax and Cash Amount at the literal value 1, so the product total is 3 short of the Segment 100 total whatever the response value is (p.229).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.229 (12-12)**, 12.3 Product Code Data Segment: "The total of product amounts in the segment must equal the total of the amounts [Element No. 41 (Fuel Purchase Amount), Element No. 58 (Nonfuel Amount), Element No. 99 (Tax Amount) and Element No. 17 (Cash Amount)] in the Standard Message Data Segment (Data Segment No. 100)." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=229>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.230 (12-13)**, 12.3 Product Code Data Segment: "5 77 Product Code 3 R Identifies the type of product sold or applicable discounts and/or coupons (negative Product Codes)." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=230>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.543 (F-21)**, Appendix F. Valid Payment Systems Product Codes: "Negative Codes (Code Nos. 900-949)" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=543>)

</td>
<td align="left" valign="top">

**Worked example - TC-010110** (BR29_TS1_TC17) · Positive · valid_flow<br>**Name:** *BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request; step 2 void (Transaction Type 8, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-010110.step1.purchase.json](<../../../Full-run-11_Dec/acormida_bp_paypoint_fleet/test_data/TD-TC-010110.step1.purchase.json>))

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "165",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "053"
      },
      "AccountNumber": "925778314050099934201742",
      "CardDiscretionaryBlockData": "355620828935563392067813434753106146863324283302894",
      "EncryptedPINBlockData": "067C36130BAD6F43F2C0EB9E138367A0F753",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "101101",
      "ApprovalNumber": "IA3FL1",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "3706803316",
      "JobNumber": "3366166549",
      "DriverIdentificationNumber": "0573953685",
      "FleetEmployeeNumber": "0344079380",
      "License": "0778277462",
      "JobID": "093686791234",
      "Department": "183367566238",
      "CustomerData": "829255055798",
      "UserID": "562439979328",
      "VehicleID": "55955043",
      "FleetTag1": "",
      "FleetTag2": "",
      "FleetTag3": "",
      "FleetTag4": "",
      "FleetTag5": ""
    },
    "Product Code Data Segment": {
      "SegmentType": "102",
      "SegmentLength": "029",
      "ServiceLevel": "F",
      "NumberofProducts": "01",
      "ProductCode": "001",
      "UnitofMeasure": "G",
      "Quantity": "01",
      "UnitPrice": "21503",
      "ProductAmount": "1503"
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

<br>**Step 2 - void - Financial Transaction Request** ([TD-TC-010110.step2.void.json](<../../../Full-run-11_Dec/acormida_bp_paypoint_fleet/test_data/TD-TC-010110.step2.void.json>))

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "164",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "8",
        "CardType": "053"
      },
      "AccountNumber": "925778314050099934201742",
      "CardDiscretionaryBlockData": "355620828935563392067813434753106146863324283302894",
      "EncryptedPINBlockData": "5723E57608BCAEE89806916116C8181C5515",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "750",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "101101",
      "ApprovalNumber": "CC9I24",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "4273520641",
      "JobNumber": "7459901377",
      "DriverIdentificationNumber": "6988963629",
      "FleetEmployeeNumber": "9690795506",
      "License": "2543855082",
      "JobID": "709880044494",
      "Department": "551272999307",
      "CustomerData": "264339061517",
      "UserID": "047907133048",
      "VehicleID": "44492655",
      "FleetTag1": "",
      "FleetTag2": "",
      "FleetTag3": "",
      "FleetTag4": "",
      "FleetTag5": ""
    },
    "Product Code Data Segment": {
      "SegmentType": "102",
      "SegmentLength": "027",
      "ServiceLevel": "F",
      "NumberofProducts": "01",
      "ProductCode": "001",
      "UnitofMeasure": "G",
      "Quantity": "01",
      "UnitPrice": "2750",
      "ProductAmount": "750"  // ❌ ACTUAL "750" → ✅ EXPECTED: 753  [D-PRD-008]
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

**What is wrong:** Step 2 **Product Code Data Segment → ProductAmount**<br>• **Actual** = `750` ❌<br>• **Expected** = 753 ✅<br>• **Note**: sum of product amounts 750 vs Segment 100 FuelPurchaseAmount=1 + NonfuelAmount=750 + TaxAmount=1 + CashAmount=1 = 753; the runtime-linked amounts are filled from the same response value on both sides and cancel out, so the request is off by -3 whatever that value is<br><br>**Check by hand:** [TD-TC-010110.step2.void.json](<../../../Full-run-11_Dec/acormida_bp_paypoint_fleet/test_data/TD-TC-010110.step2.void.json>) → `/Financial Transaction Request/Product Code Data Segment/ProductAmount` → [PDF p.229](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=229>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 8 occurrences of D-PRD-008 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Product Code Data Segment/ProductAmount</code></td><td><code>750</code></td><td>753</td><td>8</td><td>TC-010110 (step 2), TC-010111 (step 2), TC-010147 (step 2), TC-010148 (step 2), TC-010180 (step 2), TC-010181 (step 2), TC-010212 (step 2), TC-010213 (step 2)</td></tr></tbody></table>

</details>

---

## Defect 6: Variable Information Length is not the 3-digit length of its Variable Information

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

**4 test cases · 4 test data files** (4 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 4 · `needs_client_input` 4 · `requires_review` 4<br>**Example:** **TC-010119**<br>**Test case IDs:** TC-010119, TC-010156, TC-010189, TC-010221<br>

<details><summary>All 4 test cases (ID - name)</summary>

• **TC-010119** (BR29_TS1_TC22) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-010156 (BR29_TS2_TC20) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-010189 (BR29_TS3_TC21) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-010221 (BR29_TS4_TC21) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-002` · High

</td>
<td align="left" valign="top">

**Each repetition's Variable Information Length must be exactly three digits equal to the number of characters of the Variable Information that follows it (for example 003 for a 3-character value).**<br><br>**Why this is a defect:** 2026-5 defines Element 112 as a fixed 3-byte field identifying the length of Variable Information (Element 113), and Segment 111 has no Field Separators between elements or repetitions, so the host finds each table's end only through this length.<br><br>**Effect:** A wrong or non-numeric length makes the host read too many or too few characters, so this table and every following table are misparsed and the request is rejected or processed with corrupted data.<br><br>**Fix:** Set Variable Information Length to the zero-padded character count of the Variable Information in the same repetition; never leave a placeholder there, because the length follows from the data. Then recompute the Segment Length.<br><br>**Review:** ❌ confirmed - Variable Information Length differs from the length of its own Variable Information (e.g. 002 for 4 characters).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.425 (13-85)**, 13.2 Element 112 Variable Information Length: "Identifies the length of Variable Information (Element No. 113) in the Variable Information Data Segment." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=425>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.425 (13-85)**, 13.2 Element 112 Variable Information Length: "Fixed length of 3 bytes" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=425>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.246 (12-29)**, 12.10 Variable Information Data Segment: "There is a Field Separator between Field Nos. 1 and 2 and between Field No. 2 and Variable Information Section.  Field Separators are not between the elements in Variable Information Section.  Field Separators are not between repetitions of Variable Information Section.  A Field Separator follows the final Variable Information Section." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=246>)

</td>
<td align="left" valign="top">

**Worked example - TC-010119** (BR29_TS1_TC22) · Positive · response_check<br>**Name:** *BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-010119.json](<../../../Full-run-11_Dec/acormida_bp_paypoint_fleet/test_data/TD-TC-010119.json>))

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "165",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "053"
      },
      "AccountNumber": "171593587954181006011376",
      "CardDiscretionaryBlockData": "233005548532708203266300412970223289777236498930096",
      "EncryptedPINBlockData": "68B8E8DC809AC917DEA0A85A3765BC61F51C",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "101191",
      "ApprovalNumber": "TGFCKI",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "8426570418",
      "JobNumber": "5376906102",
      "DriverIdentificationNumber": "8059292047",
      "FleetEmployeeNumber": "4357548576",
      "License": "8757487957",
      "JobID": "586388671670",
      "Department": "775724391151",
      "CustomerData": "537713698202",
      "UserID": "155127572167",
      "VehicleID": "27201019",
      "FleetTag1": "",
      "FleetTag2": "",
      "FleetTag3": "",
      "FleetTag4": "",
      "FleetTag5": ""
    },
    "Product Code Data Segment": {
      "SegmentType": "102",
      "SegmentLength": "029",
      "ServiceLevel": "F",
      "NumberofProducts": "01",
      "ProductCode": "001",
      "UnitofMeasure": "G",
      "Quantity": "01",
      "UnitPrice": "21503",
      "ProductAmount": "1503"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "036",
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
          "VariableInformationIndicator": "004",
          "VariableInformationLength": "002",  // ❌ ACTUAL "002" → ✅ EXPECTED: 004  [D-VI-002]
          "VariableInformation": "9051"
        }
      ]
    }
  }
}
```

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformationLength**<br>• **Actual** = `002` ❌<br>• **Expected** = 004 ✅<br>• **Corrected value** = `004`<br>• **Note**: Table 004: Variable Information has 4 character(s)<br><br>**Check by hand:** [TD-TC-010119.json](<../../../Full-run-11_Dec/acormida_bp_paypoint_fleet/test_data/TD-TC-010119.json>) → `/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformationLength` → [PDF p.425](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=425>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 4 occurrences of D-VI-002 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformationLength</code></td><td><code>002</code></td><td>004</td><td>4</td><td>TC-010119, TC-010156, TC-010189, TC-010221</td></tr></tbody></table>

</details>

---

## Defect 7: NFC Payment Tokenization Data Segment is sent without its Segment Type 123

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

**1 test cases · 1 test data files** (1 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 1 · `needs_client_input` 1 · `requires_review` 1<br>**Example:** **TC-010210**<br>**Test case IDs:** TC-010210<br>

<details><summary>All 1 test cases (ID - name)</summary>

• **TC-010210** (BR29_TS4_TC13) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Message structure / Segment Length)<br>`D-MSG-008` · High

</td>
<td align="left" valign="top">

**Field 1 of Data Segment No. 123 is the required Segment Type with the fixed value 123.**<br><br>**Why this is a defect:** 2026-5 defines Segment Type as required (R) with the fixed value 123 for the NFC Payment Tokenization Data Segment; an empty Segment Type does not identify the segment.<br><br>**Effect:** The host cannot recognise the segment, so the tokenization data is ignored or the request is rejected as malformed.<br><br>**Fix:** Set Segment Type to 123 and recompute the Segment Length.<br><br>**Review:** ❌ confirmed - The NFC Payment Tokenization Data Segment is sent with an empty Segment Type; p.267 defines Segment Type as required with the fixed value 123.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.267 (12-50)**, 12.19 NFC Payment Tokenization Data Segment: "This section describes Data Segment No. 123, NFC Payment Tokenization Data Segment" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.267 (12-50)**, 12.19 NFC Payment Tokenization Data Segment: "Identifies the type of data segment being formatted." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.267 (12-50)**, 12.19 NFC Payment Tokenization Data Segment: "Fixed value:  123" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)

</td>
<td align="left" valign="top">

**Worked example - TC-010210** (BR29_TS4_TC13) · Positive · decision_table<br>**Name:** *BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)*<br>**Test case design:** PURCHASE / CONTACTLESS_MOBILE; step 1 purchase (Transaction Type 0, entry mode 82) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-010210.json](<../../../Full-run-11_Dec/acormida_bp_paypoint_fleet/test_data/TD-TC-010210.json>))

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "05",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "165",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "053"
      },
      "AccountNumber": "143767156556972275932447",
      "CardDiscretionaryBlockData": "748189569245357997598245918951554726856392562009940",
      "EncryptedPINBlockData": "FE46AD30DACDB4CEF972BDE34DFEAD7F6DF3",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "102101",
      "ApprovalNumber": "CCPWZF",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "7950792994",
      "JobNumber": "7420554743",
      "DriverIdentificationNumber": "6748023411",
      "FleetEmployeeNumber": "5294687932",
      "License": "5742509412",
      "JobID": "849174720965",
      "Department": "474246770023",
      "CustomerData": "513461730414",
      "UserID": "615660421173",
      "VehicleID": "69359181",
      "FleetTag1": "",
      "FleetTag2": "",
      "FleetTag3": "",
      "FleetTag4": "",
      "FleetTag5": ""
    },
    "Product Code Data Segment": {
      "SegmentType": "102",
      "SegmentLength": "029",
      "ServiceLevel": "F",
      "NumberofProducts": "01",
      "ProductCode": "001",
      "UnitofMeasure": "G",
      "Quantity": "01",
      "UnitPrice": "21503",
      "ProductAmount": "1503"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "026",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "821"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        }
      ]
    },
    "NFC Payment Tokenization Data Segment": {
      "SegmentType": "",  // ❌ ACTUAL "" → ✅ EXPECTED: 123  [D-MSG-008]
      "SegmentLength": "020",
      "CAVVRevisedFormat": "",
      "TokenRequestorID": "",
      "TokenPANSuffix": "8923",
      "CryptogramTokenData": "",
      "SafeKeyData": "",
      "SafeKeyResponse": "",
      "TAVVCryptogram": "",
      "TAVVResultCode": ""
    }
  }
}
```

**What is wrong:** Step 1 **NFC Payment Tokenization Data Segment → SegmentType**<br>• **Actual** = `(empty)` ❌<br>• **Expected** = 123 ✅<br>• **Corrected value** = `123`<br>• **Note**: NFC Payment Tokenization Data Segment (Data Segment No. 123)<br><br>**Check by hand:** [TD-TC-010210.json](<../../../Full-run-11_Dec/acormida_bp_paypoint_fleet/test_data/TD-TC-010210.json>) → `/Financial Transaction Request/NFC Payment Tokenization Data Segment/SegmentType` → [PDF p.267](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 1 occurrences of D-MSG-008 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/NFC Payment Tokenization Data Segment/SegmentType</code></td><td><code>(empty)</code></td><td>123</td><td>1</td><td>TC-010210</td></tr></tbody></table>

</details>

---

## Defect 8: Follow-up references an original transaction of the wrong type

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

**8 test cases · 0 test data files** (8 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 8 · `needs_client_input` 8 · `requires_review` 8<br>**Example:** **TC-010270**<br>**Test case IDs:** TC-010270..TC-010271, TC-010277..TC-010278, TC-010283..TC-010284, TC-010289..TC-010290<br>

<details><summary>All 8 test cases (ID - name)</summary>

• **TC-010270** (BR29_TS9_TC5) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved<br>• TC-010271 (BR29_TS9_TC6) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved<br>• TC-010277 (BR29_TS10_TC3) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved (support to confirm)<br>• TC-010278 (BR29_TS10_TC4) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved (support to confirm)<br>• TC-010283 (BR29_TS11_TC3) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved (support to confirm)<br>• TC-010284 (BR29_TS11_TC4) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved (support to confirm)<br>• TC-010289 (BR29_TS12_TC3) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved (support to confirm)<br>• TC-010290 (BR29_TS12_TC4) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test design defect**<br>(Follow-on / lifecycle step)<br>`D-LIF-013` · High

</td>
<td align="left" valign="top">

**A Cancellation (S) and a preauthorized completion must follow an Authorization Only (3, 5 or B); a purchase reversal or void (8) a purchase or completion; a mail/phone reversal (C) a mail/phone purchase; a void of merchandise return (U) a merchandise return.**<br><br>**Why this is a defect:** ATL105 2026-5 Appendix G and the Authorization Only Reversal rules define which original each follow-up type cancels, reverses or completes.<br><br>**Effect:** The host cannot apply the follow-up to the original, so the flow is not a valid lifecycle.<br><br>**Fix:** Use the follow-up transaction type that matches the original (S for authorizations, 8 for purchases, C for mail/phone purchases, U for returns).<br><br>**Review:** ❌ confirmed - A follow-up references an original of the wrong type (e.g. Purchase Reversal 8 after a Merchandise Return 7, whose void is type U per Appendix G).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.546 (G-2)**, Appendix G Valid Transaction Type Codes: "Cancels a stored value card, credit Authorization Only transaction, and debit Authorization Only transaction." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=546>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.409 (13-69)**, 13.2 Element 86 Sequence Number: "The Authorization Only Reversal transaction enables a merchant to reverse the following credit card transactions within required timeframes: POS Authorization Only [Transaction Type code “3”]); POS Mail/Phone Authorization Only [Transaction Type code “B”]); and CAT Authorization Only [Transaction Type code “5”])." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=409>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.409 (13-69)**, 13.2 Element 86 Sequence Number: "In the case of a preauthorized transaction, the Sequence Number in the Purchase/Capture is the same Sequence Number as in the transaction’s Authorization Only request." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=409>)

</td>
<td align="left" valign="top">

**Worked example - TC-010270** (BR29_TS9_TC5) · Positive · valid_flow<br>**Name:** *BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved*<br>**Test case design:** RETURN / MAGSTRIPE; step 1 return (Transaction Type 7, entry mode 90) → Financial Transaction Request; step 2 reversal (Transaction Type 8, entry mode 90) → Financial Transaction Request<br>**Test case record (test_cases.jsonl → /tx_legs/1):**

```jsonc
{
  "step": 2,
  "category": "REVERSAL",
  "category_label": "Purchase Reversal",
  "role": "reversal",
  "message": "Purchase Reversal",
  "code": "8",  // ❌ ACTUAL "reversal/void 8 (Purchase reversal) at step 2 follows step 1 7 (Merchandise return)" → ✅ EXPECTED: reversal/void of a Purchase/Capture (0, 4 or 6) or a preauthorized completion  [D-LIF-013]
  "prompt_code": null,
  "entry_code": "90",
  "of": 1,
  "links": "gen:FLOW-EMV-RETURN-VOID:2",
  "amount": null,
  "follow_on": true,
  "independent": false,
  "required_segments": [
    "100",
    "102"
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
  "requires_prior_outcome": "any",
  "prior_outcome_basis": {
    "why": "the spec states no outcome this step needs from the one it follows"
  },
  "subtype": null,
  "context": null,
  "element_parts": null,
  "expect": {
    "tier": "ASSERT",
    "page": 403,
    "response_code": "0",
    "note": "the operation's applicable approved Response Code"
  }
}
```

<br>**Step 1 - return - Financial Transaction Request** ([TD-TC-010270.step1.return.json](<../../../Full-run-11_Dec/acormida_bp_paypoint_fleet/test_data/TD-TC-010270.step1.return.json>))

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "165",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "7",
        "CardType": "053"
      },
      "AccountNumber": "668677606509157765255970",
      "CardDiscretionaryBlockData": "769459742819408424645417055251717422389641925130828",
      "EncryptedPINBlockData": "C556FBC4E153791726A3D66F1E8B5C4DF9FC",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "102701",
      "ApprovalNumber": "QJBMCC",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "4254164222",
      "JobNumber": "1687638625",
      "DriverIdentificationNumber": "7513102945",
      "FleetEmployeeNumber": "0357102265",
      "License": "6743949357",
      "JobID": "412093476296",
      "Department": "923667350567",
      "CustomerData": "378702127132",
      "UserID": "412122293029",
      "VehicleID": "76495109",
      "FleetTag1": "",
      "FleetTag2": "",
      "FleetTag3": "",
      "FleetTag4": "",
      "FleetTag5": ""
    },
    "Product Code Data Segment": {
      "SegmentType": "102",
      "SegmentLength": "029",
      "ServiceLevel": "F",
      "NumberofProducts": "01",
      "ProductCode": "001",
      "UnitofMeasure": "G",
      "Quantity": "01",
      "UnitPrice": "21503",
      "ProductAmount": "1503"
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

<br>**Step 2 - reversal - Financial Transaction Request** ([TD-TC-010270.step2.reversal.json](<../../../Full-run-11_Dec/acormida_bp_paypoint_fleet/test_data/TD-TC-010270.step2.reversal.json>))

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "165",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "8",
        "CardType": "053"
      },
      "AccountNumber": "668677606509157765255970",
      "CardDiscretionaryBlockData": "769459742819408424645417055251717422389641925130828",
      "EncryptedPINBlockData": "20304A0A0D7118DA039CB89780BF8A672F81",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "102701",
      "ApprovalNumber": "I2UP3O",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "7755434401",
      "JobNumber": "4403787811",
      "DriverIdentificationNumber": "1532592381",
      "FleetEmployeeNumber": "6638841663",
      "License": "4512328820",
      "JobID": "257817705973",
      "Department": "689736848827",
      "CustomerData": "293442164883",
      "UserID": "192607432637",
      "VehicleID": "38660572",
      "FleetTag1": "",
      "FleetTag2": "",
      "FleetTag3": "",
      "FleetTag4": "",
      "FleetTag5": ""
    },
    "Product Code Data Segment": {
      "SegmentType": "102",
      "SegmentLength": "029",
      "ServiceLevel": "F",
      "NumberofProducts": "01",
      "ProductCode": "001",
      "UnitofMeasure": "G",
      "Quantity": "01",
      "UnitPrice": "21503",
      "ProductAmount": "1503"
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

**What is wrong:** `/tx_legs/1/code`<br>• **Actual** = `reversal/void 8 (Purchase reversal) at step 2 follows step 1 7 (Merchandise return)` ❌<br>• **Expected** = reversal/void of a Purchase/Capture (0, 4 or 6) or a preauthorized completion ✅<br>• **Note**: follow-up type does not match its original<br><br>**Check by hand:** [test_cases.jsonl](<../../../Full-run-11_Dec/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl>) → `/tx_legs/1/code` → [PDF p.546](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=546>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 8 occurrences of D-LIF-013 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/tx_legs/1/code</code></td><td><code>reversal/void 8 (Purchase reversal) at step 2 follows step 1 7 (Merchandise return)</code></td><td>reversal/void of a Purchase/Capture (0, 4 or 6) or a preauthorized completion</td><td>8</td><td>TC-010270 (step 2), TC-010271 (step 2), TC-010277 (step 2), TC-010278 (step 2), TC-010283 (step 2), TC-010284 (step 2), TC-010289 (step 2), TC-010290 (step 2)</td></tr></tbody></table>

</details>

---

## Defect 9: Fuel product amounts do not add up to the Fuel Purchase Amount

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

9

</td>
<td align="left" valign="top">

**157 test cases · 202 test data files** (142 positive / 15 negative)<br>**DEV status of these test cases:** `pending_sme` 157 · `needs_client_input` 157 · `requires_review` 157<br>**Example:** **TC-010085**<br>**Test case IDs:** TC-010085..TC-010086, TC-010088..TC-010091, TC-010093..TC-010094, TC-010100..TC-010104, TC-010107..TC-010113, TC-010117, TC-010119..TC-010127, TC-010129..TC-010132, TC-010134..TC-010135, TC-010140..TC-010143, TC-010146..TC-010150, TC-010153..TC-010154, TC-010156..TC-010158, TC-010160..TC-010163, TC-010165..TC-010166, TC-010172..TC-010175, TC-010178..TC-010183, TC-010186..TC-010187, TC-010189..TC-010191, TC-010193..TC-010196, TC-010198..TC-010199, TC-010204..TC-010207, TC-010210..TC-010215, TC-010218..TC-010219, TC-010221..TC-010230, TC-010232, TC-010234..TC-010253, TC-010255..TC-010272, TC-010274..TC-010292<br>

<details><summary>All 157 test cases (ID - name)</summary>

• **TC-010085** (BR29_TS1_TC1) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)<br>• TC-010086 (BR29_TS1_TC2) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 083]<br>• TC-010088 (BR29_TS1_TC3) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved<br>• TC-010089 (BR29_TS1_TC4) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved<br>• TC-010090 (BR29_TS1_TC5) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-010091 (BR29_TS1_TC6) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Customer Name → approved<br>• TC-010093 (BR29_TS1_TC7) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-010094 (BR29_TS1_TC8) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Cardholder Language → approved<br>• TC-010100 (BR29_TS1_TC9) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (US / Canada terminal with the table sent (not validated)) → approved (to confirm)<br>• TC-010101 (BR29_TS1_TC10) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm)<br>• TC-010102 (BR29_TS1_TC11) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved<br>• TC-010103 (BR29_TS1_TC12) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = online_pin → approved<br>• TC-010104 (BR29_TS1_TC13) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fleet Data Segment sent → approved (to confirm)<br>• TC-010107 (BR29_TS1_TC14) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 with the table sent) → approved<br>• TC-010108 (BR29_TS1_TC15) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 without the table) → declined (to confirm)<br>• TC-010109 (BR29_TS1_TC16) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-010110 (BR29_TS1_TC17) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-010111 (BR29_TS1_TC18) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-010112 (BR29_TS1_TC19) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-010113 (BR29_TS1_TC20) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-010117 (BR29_TS1_TC21) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-010119 (BR29_TS1_TC22) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-010120 (BR29_TS1_TC23) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-010121 (BR29_TS1_TC24) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-010122 (BR29_TS1_TC25) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Time-out Reversal (support to confirm) → outcome awaits SME<br>• TC-010123 (BR29_TS1_TC26) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → outcome awaits SME<br>• TC-010124 (BR29_TS1_TC27) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Balance Inquiry (support to confirm) → outcome awaits SME<br>• TC-010125 (BR29_TS1_TC28) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME<br>• TC-010126 (BR29_TS2_TC1) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-010127 (BR29_TS2_TC2) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 083] (support to confirm)<br>• TC-010129 (BR29_TS2_TC3) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-010130 (BR29_TS2_TC4) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-010131 (BR29_TS2_TC5) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-010132 (BR29_TS2_TC6) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-010134 (BR29_TS2_TC7) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-010135 (BR29_TS2_TC8) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-010140 (BR29_TS2_TC9) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-010141 (BR29_TS2_TC10) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-010142 (BR29_TS2_TC11) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-010143 (BR29_TS2_TC12) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fleet Data Segment sent → approved (to confirm) (support to confirm)<br>• TC-010146 (BR29_TS2_TC13) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-010147 (BR29_TS2_TC14) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-010148 (BR29_TS2_TC15) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-010149 (BR29_TS2_TC16) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-010150 (BR29_TS2_TC17) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-010153 (BR29_TS2_TC18) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-010154 (BR29_TS2_TC19) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-010156 (BR29_TS2_TC20) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-010157 (BR29_TS3_TC1) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-010158 (BR29_TS3_TC2) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) [Card Type 083] (support to confirm)<br>• TC-010160 (BR29_TS3_TC3) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-010161 (BR29_TS3_TC4) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-010162 (BR29_TS3_TC5) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-010163 (BR29_TS3_TC6) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-010165 (BR29_TS3_TC7) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-010166 (BR29_TS3_TC8) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-010172 (BR29_TS3_TC9) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-010173 (BR29_TS3_TC10) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-010174 (BR29_TS3_TC11) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-010175 (BR29_TS3_TC12) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Fleet Data Segment sent → approved (to confirm) (support to confirm)<br>• TC-010178 (BR29_TS3_TC13) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with track = 1 → approved (support to confirm)<br>• TC-010179 (BR29_TS3_TC14) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-010180 (BR29_TS3_TC15) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-010181 (BR29_TS3_TC16) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-010182 (BR29_TS3_TC17) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-010183 (BR29_TS3_TC18) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-010186 (BR29_TS3_TC19) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-010187 (BR29_TS3_TC20) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-010189 (BR29_TS3_TC21) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-010190 (BR29_TS4_TC1) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-010191 (BR29_TS4_TC2) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) [Card Type 083] (support to confirm)<br>• TC-010193 (BR29_TS4_TC3) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-010194 (BR29_TS4_TC4) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-010195 (BR29_TS4_TC5) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-010196 (BR29_TS4_TC6) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-010198 (BR29_TS4_TC7) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-010199 (BR29_TS4_TC8) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-010204 (BR29_TS4_TC9) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-010205 (BR29_TS4_TC10) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-010206 (BR29_TS4_TC11) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-010207 (BR29_TS4_TC12) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fleet Data Segment sent → approved (to confirm) (support to confirm)<br>• TC-010210 (BR29_TS4_TC13) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)<br>• TC-010211 (BR29_TS4_TC14) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-010212 (BR29_TS4_TC15) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-010213 (BR29_TS4_TC16) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-010214 (BR29_TS4_TC17) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-010215 (BR29_TS4_TC18) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-010218 (BR29_TS4_TC19) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-010219 (BR29_TS4_TC20) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-010221 (BR29_TS4_TC21) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-010222 (BR29_TS5_TC1) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm)<br>• TC-010223 (BR29_TS5_TC2) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm) [Card Type 083]<br>• TC-010224 (BR29_TS5_TC3) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only with Fleet Data Segment sent → approved (to confirm)<br>• TC-010225 (BR29_TS5_TC4) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved<br>• TC-010226 (BR29_TS5_TC5) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-010227 (BR29_TS5_TC6) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm)<br>• TC-010228 (BR29_TS5_TC7) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm)<br>• TC-010229 (BR29_TS5_TC8) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-010230 (BR29_TS5_TC9) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-010232 (BR29_TS5_TC10) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-010234 (BR29_TS6_TC2) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) (support to confirm)<br>• TC-010235 (BR29_TS6_TC3) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) [Card Type 083] (support to confirm)<br>• TC-010236 (BR29_TS6_TC4) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Fleet Data Segment sent → approved (to confirm) (support to confirm)<br>• TC-010237 (BR29_TS6_TC5) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-010238 (BR29_TS6_TC6) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-010239 (BR29_TS6_TC7) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-010240 (BR29_TS6_TC8) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-010241 (BR29_TS6_TC9) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-010242 (BR29_TS6_TC10) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-010243 (BR29_TS6_TC11) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-010244 (BR29_TS6_TC12) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-010245 (BR29_TS7_TC1) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Authorization Only → approved (to confirm) (support to confirm)<br>• TC-010246 (BR29_TS7_TC2) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Authorization Only → approved (to confirm) [Card Type 083] (support to confirm)<br>• TC-010247 (BR29_TS7_TC3) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Authorization Only with Fleet Data Segment sent → approved (to confirm) (support to confirm)<br>• TC-010248 (BR29_TS7_TC4) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-010249 (BR29_TS7_TC5) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-010250 (BR29_TS7_TC6) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-010251 (BR29_TS7_TC7) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-010252 (BR29_TS7_TC8) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-010253 (BR29_TS7_TC9) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-010255 (BR29_TS7_TC10) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-010256 (BR29_TS7_TC11) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-010257 (BR29_TS8_TC1) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (to confirm) (support to confirm)<br>• TC-010258 (BR29_TS8_TC2) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (to confirm) [Card Type 083] (support to confirm)<br>• TC-010259 (BR29_TS8_TC3) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Fleet Data Segment sent → approved (to confirm) (support to confirm)<br>• TC-010260 (BR29_TS8_TC4) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-010261 (BR29_TS8_TC5) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-010262 (BR29_TS8_TC6) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-010263 (BR29_TS8_TC7) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-010264 (BR29_TS8_TC8) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-010265 (BR29_TS8_TC9) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-010266 (BR29_TS8_TC10) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-010267 (BR29_TS8_TC11) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-010268 (BR29_TS9_TC3) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm)<br>• TC-010269 (BR29_TS9_TC4) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 083]<br>• TC-010270 (BR29_TS9_TC5) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved<br>• TC-010271 (BR29_TS9_TC6) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved<br>• TC-010272 (BR29_TS9_TC7) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-010274 (BR29_TS9_TC8) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return (not supported for this card) → declined (to confirm)<br>• TC-010275 (BR29_TS10_TC1) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-010276 (BR29_TS10_TC2) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 083] (support to confirm)<br>• TC-010277 (BR29_TS10_TC3) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved (support to confirm)<br>• TC-010278 (BR29_TS10_TC4) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved (support to confirm)<br>• TC-010279 (BR29_TS10_TC5) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-010280 (BR29_TS10_TC6) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-010281 (BR29_TS11_TC1) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-010282 (BR29_TS11_TC2) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return → approved (to confirm) [Card Type 083] (support to confirm)<br>• TC-010283 (BR29_TS11_TC3) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved (support to confirm)<br>• TC-010284 (BR29_TS11_TC4) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved (support to confirm)<br>• TC-010285 (BR29_TS11_TC5) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-010286 (BR29_TS11_TC6) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-010287 (BR29_TS12_TC1) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-010288 (BR29_TS12_TC2) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) [Card Type 083] (support to confirm)<br>• TC-010289 (BR29_TS12_TC3) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved (support to confirm)<br>• TC-010290 (BR29_TS12_TC4) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved (support to confirm)<br>• TC-010291 (BR29_TS12_TC5) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-010292 (BR29_TS12_TC6) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 102 Product Code data)<br>`D-PRD-009` · Medium

</td>
<td align="left" valign="top">

**Without discount, coupon or other negative product codes, the Product Amounts of the fuel product codes add up to the Fuel Purchase Amount in the Standard Message Data Segment.**<br><br>**Why this is a defect:** ATL105 2026-5 defines Fuel Purchase Amount as the total dollar amount of all fuel sold in the transaction and derives it from the sum of fuel products in Product Amount; Appendix F identifies the fuel codes.<br><br>**Effect:** The two segments disagree about how much fuel was sold, so fuel and nonfuel processing cannot be verified and the product data does not describe the transaction.<br><br>**Fix:** Make the product lines mirror the Standard Message amounts (fuel codes for the fuel amount, other codes for the other amounts) or correct the Fuel Purchase Amount.<br><br>**Review:** ❌ confirmed - The fuel product line carries the whole sale while Segment 100 Fuel Purchase Amount is a token value (Element 41, p.385).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.385 (13-45)**, 13.2 Element 41 Fuel Purchase Amount: "Identifies the total dollar amount of all fuel sold for this transaction." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=385>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.385 (13-45)**, 13.2 Element 41 Fuel Purchase Amount: "For a transaction involving only a fuel purchase and discounts and/or coupons, this amount is the net amount derived by subtracting the discount and/or coupon amount from the sum of fuel products in Product Amount (No. 76)." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=385>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.523 (F-1)**, Appendix F. Valid Payment Systems Product Codes: "Motor fuel codes (Code Nos. 001-099) Automotive product/service codes (Code Nos. 100-149) Aviation fuel codes (Code Nos. 150-174) Aviation product/service codes (Code Nos. 175-224) Marine fuel codes (Code Nos. 225-249) Marine product/service codes (Code Nos. 250-299) Other fuel codes (Code Nos. 300-399)" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=523>)

</td>
<td align="left" valign="top">

**Worked example - TC-010085** (BR29_TS1_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-010085.json](<../../../Full-run-11_Dec/acormida_bp_paypoint_fleet/test_data/TD-TC-010085.json>))

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "165",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "053"
      },
      "AccountNumber": "171593587954181006011376",
      "CardDiscretionaryBlockData": "233005548532708203266300412970223289777236498930096",
      "EncryptedPINBlockData": "68B8E8DC809AC917DEA0A85A3765BC61F51C",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "100851",
      "ApprovalNumber": "TGFCKI",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "8426570418",
      "JobNumber": "5376906102",
      "DriverIdentificationNumber": "8059292047",
      "FleetEmployeeNumber": "4357548576",
      "License": "8757487957",
      "JobID": "586388671670",
      "Department": "775724391151",
      "CustomerData": "537713698202",
      "UserID": "155127572167",
      "VehicleID": "27201019",
      "FleetTag1": "",
      "FleetTag2": "",
      "FleetTag3": "",
      "FleetTag4": "",
      "FleetTag5": ""
    },
    "Product Code Data Segment": {
      "SegmentType": "102",
      "SegmentLength": "029",
      "ServiceLevel": "F",
      "NumberofProducts": "01",
      "ProductCode": "001",
      "UnitofMeasure": "G",
      "Quantity": "01",
      "UnitPrice": "21503",
      "ProductAmount": "1503"  // ❌ ACTUAL "1503" → ✅ EXPECTED: 1  [D-PRD-009]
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

**What is wrong:** Step 1 **Product Code Data Segment → ProductAmount**<br>• **Actual** = `1503` ❌<br>• **Expected** = 1 ✅<br>• **Note**: fuel product codes 001 total 1503; Segment 100 Fuel Purchase Amount 1; Segment 100 total 1503<br><br>**Check by hand:** [TD-TC-010085.json](<../../../Full-run-11_Dec/acormida_bp_paypoint_fleet/test_data/TD-TC-010085.json>) → `/Financial Transaction Request/Product Code Data Segment/ProductAmount` → [PDF p.385](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=385>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 202 occurrences of D-PRD-009 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Product Code Data Segment/ProductAmount</code></td><td><code>1503</code></td><td>1</td><td>194</td><td>TC-010085, TC-010086, TC-010088, TC-010089, TC-010090, TC-010091, TC-010093, TC-010094, TC-010100, TC-010101, TC-010102, TC-010103, TC-010104, TC-010107, TC-010108, TC-010109, TC-010109 (step 2), TC-010110, TC-010111, TC-010112, TC-010112 (step 2), TC-010113, TC-010117, TC-010119, TC-010120, TC-010121, TC-010122, TC-010123, TC-010124, TC-010125, TC-010126, TC-010127, TC-010129, TC-010130, TC-010131, TC-010132, TC-010134, TC-010135, TC-010140, TC-010141, TC-010142, TC-010143, TC-010146, TC-010146 (step 2), TC-010147, TC-010148, TC-010149, TC-010149 (step 2), TC-010150, TC-010153, TC-010154, TC-010156, TC-010157, TC-010158, TC-010160, TC-010161, TC-010162, TC-010163, TC-010165, TC-010166, TC-010172, TC-010173, TC-010174, TC-010175, TC-010178, TC-010179, TC-010179 (step 2), TC-010180, TC-010181, TC-010182, TC-010182 (step 2), TC-010183, TC-010186, TC-010187, TC-010189, TC-010190, TC-010191, TC-010193, TC-010194, TC-010195, TC-010196, TC-010198, TC-010199, TC-010204, TC-010205, TC-010206, TC-010207, TC-010210, TC-010211, TC-010211 (step 2), TC-010212, TC-010213, TC-010214, TC-010214 (step 2), TC-010215, TC-010218, TC-010219, TC-010221, TC-010222, TC-010223, TC-010224, TC-010225, TC-010225 (step 2), TC-010226, TC-010226 (step 2), TC-010226 (step 3), TC-010227, TC-010228, TC-010229, TC-010229 (step 2), TC-010230, TC-010232, TC-010232 (step 2), TC-010234, TC-010235, TC-010236, TC-010237, TC-010237 (step 2), TC-010238, TC-010238 (step 2), TC-010238 (step 3), TC-010239, TC-010240, TC-010241, TC-010241 (step 2), TC-010242, TC-010243, TC-010243 (step 2), TC-010244, TC-010245, TC-010246, TC-010247, TC-010248, TC-010248 (step 2), TC-010249, TC-010249 (step 2), TC-010249 (step 3), TC-010250, TC-010251, TC-010252, TC-010252 (step 2), TC-010253, TC-010255, TC-010255 (step 2), TC-010256, TC-010257, TC-010258, TC-010259, TC-010260, TC-010260 (step 2), TC-010261, TC-010261 (step 2), TC-010261 (step 3), TC-010262, TC-010263, TC-010264, TC-010264 (step 2), TC-010265, TC-010266, TC-010266 (step 2), TC-010267, TC-010268, TC-010269, TC-010270, TC-010270 (step 2), TC-010271, TC-010271 (step 2), TC-010272, TC-010274, TC-010274 (step 2), TC-010275, TC-010276, TC-010277, TC-010277 (step 2), TC-010278, TC-010278 (step 2), TC-010279, TC-010280, TC-010281, TC-010282, TC-010283, TC-010283 (step 2), TC-010284, TC-010284 (step 2), TC-010285, TC-010286, TC-010287, TC-010288, TC-010289, TC-010289 (step 2), TC-010290, TC-010290 (step 2), TC-010291, TC-010292</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Product Code Data Segment/ProductAmount</code></td><td><code>1803</code></td><td>1</td><td>4</td><td>TC-010227 (step 2), TC-010239 (step 2), TC-010250 (step 2), TC-010262 (step 2)</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Product Code Data Segment/ProductAmount</code></td><td><code>753</code></td><td>1</td><td>4</td><td>TC-010228 (step 2), TC-010240 (step 2), TC-010251 (step 2), TC-010263 (step 2)</td></tr></tbody></table>

</details>

---

## Defect 10: Local Date and Local Time sent on a transaction that does not carry it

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

10

</td>
<td align="left" valign="top">

**84 test cases · 97 test data files** (73 positive / 11 negative)<br>**DEV status of these test cases:** `pending_sme` 84 · `needs_client_input` 84 · `requires_review` 84<br>**Example:** **TC-010222**<br>**Test case IDs:** TC-010109..TC-010110, TC-010112, TC-010120..TC-010121, TC-010123..TC-010125, TC-010146..TC-010147, TC-010149, TC-010179..TC-010180, TC-010182, TC-010211..TC-010212, TC-010214, TC-010222..TC-010230, TC-010232, TC-010234..TC-010253, TC-010255..TC-010272, TC-010274..TC-010292<br>

<details><summary>All 84 test cases (ID - name)</summary>

• TC-010109 (BR29_TS1_TC16) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-010110 (BR29_TS1_TC17) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-010112 (BR29_TS1_TC19) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-010120 (BR29_TS1_TC23) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-010121 (BR29_TS1_TC24) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-010123 (BR29_TS1_TC26) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → outcome awaits SME<br>• TC-010124 (BR29_TS1_TC27) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Balance Inquiry (support to confirm) → outcome awaits SME<br>• TC-010125 (BR29_TS1_TC28) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME<br>• TC-010146 (BR29_TS2_TC13) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-010147 (BR29_TS2_TC14) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-010149 (BR29_TS2_TC16) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-010179 (BR29_TS3_TC14) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-010180 (BR29_TS3_TC15) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-010182 (BR29_TS3_TC17) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-010211 (BR29_TS4_TC14) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-010212 (BR29_TS4_TC15) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-010214 (BR29_TS4_TC17) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• **TC-010222** (BR29_TS5_TC1) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm)<br>• TC-010223 (BR29_TS5_TC2) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm) [Card Type 083]<br>• TC-010224 (BR29_TS5_TC3) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only with Fleet Data Segment sent → approved (to confirm)<br>• TC-010225 (BR29_TS5_TC4) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved<br>• TC-010226 (BR29_TS5_TC5) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-010227 (BR29_TS5_TC6) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm)<br>• TC-010228 (BR29_TS5_TC7) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm)<br>• TC-010229 (BR29_TS5_TC8) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-010230 (BR29_TS5_TC9) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-010232 (BR29_TS5_TC10) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-010234 (BR29_TS6_TC2) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) (support to confirm)<br>• TC-010235 (BR29_TS6_TC3) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) [Card Type 083] (support to confirm)<br>• TC-010236 (BR29_TS6_TC4) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Fleet Data Segment sent → approved (to confirm) (support to confirm)<br>• TC-010237 (BR29_TS6_TC5) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-010238 (BR29_TS6_TC6) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-010239 (BR29_TS6_TC7) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-010240 (BR29_TS6_TC8) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-010241 (BR29_TS6_TC9) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-010242 (BR29_TS6_TC10) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-010243 (BR29_TS6_TC11) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-010244 (BR29_TS6_TC12) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-010245 (BR29_TS7_TC1) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Authorization Only → approved (to confirm) (support to confirm)<br>• TC-010246 (BR29_TS7_TC2) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Authorization Only → approved (to confirm) [Card Type 083] (support to confirm)<br>• TC-010247 (BR29_TS7_TC3) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Authorization Only with Fleet Data Segment sent → approved (to confirm) (support to confirm)<br>• TC-010248 (BR29_TS7_TC4) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-010249 (BR29_TS7_TC5) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-010250 (BR29_TS7_TC6) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-010251 (BR29_TS7_TC7) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-010252 (BR29_TS7_TC8) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-010253 (BR29_TS7_TC9) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-010255 (BR29_TS7_TC10) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-010256 (BR29_TS7_TC11) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-010257 (BR29_TS8_TC1) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (to confirm) (support to confirm)<br>• TC-010258 (BR29_TS8_TC2) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (to confirm) [Card Type 083] (support to confirm)<br>• TC-010259 (BR29_TS8_TC3) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Fleet Data Segment sent → approved (to confirm) (support to confirm)<br>• TC-010260 (BR29_TS8_TC4) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-010261 (BR29_TS8_TC5) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-010262 (BR29_TS8_TC6) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-010263 (BR29_TS8_TC7) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-010264 (BR29_TS8_TC8) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-010265 (BR29_TS8_TC9) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-010266 (BR29_TS8_TC10) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-010267 (BR29_TS8_TC11) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-010268 (BR29_TS9_TC3) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm)<br>• TC-010269 (BR29_TS9_TC4) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 083]<br>• TC-010270 (BR29_TS9_TC5) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved<br>• TC-010271 (BR29_TS9_TC6) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved<br>• TC-010272 (BR29_TS9_TC7) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-010274 (BR29_TS9_TC8) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return (not supported for this card) → declined (to confirm)<br>• TC-010275 (BR29_TS10_TC1) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-010276 (BR29_TS10_TC2) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 083] (support to confirm)<br>• TC-010277 (BR29_TS10_TC3) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved (support to confirm)<br>• TC-010278 (BR29_TS10_TC4) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved (support to confirm)<br>• TC-010279 (BR29_TS10_TC5) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-010280 (BR29_TS10_TC6) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-010281 (BR29_TS11_TC1) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-010282 (BR29_TS11_TC2) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return → approved (to confirm) [Card Type 083] (support to confirm)<br>• TC-010283 (BR29_TS11_TC3) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved (support to confirm)<br>• TC-010284 (BR29_TS11_TC4) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved (support to confirm)<br>• TC-010285 (BR29_TS11_TC5) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-010286 (BR29_TS11_TC6) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-010287 (BR29_TS12_TC1) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-010288 (BR29_TS12_TC2) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) [Card Type 083] (support to confirm)<br>• TC-010289 (BR29_TS12_TC3) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved (support to confirm)<br>• TC-010290 (BR29_TS12_TC4) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved (support to confirm)<br>• TC-010291 (BR29_TS12_TC5) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-010292 (BR29_TS12_TC6) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Follow-on / lifecycle step)<br>`D-LIF-015` · Medium

</td>
<td align="left" valign="top">

**Local Date and Local Time is sent only on POS and customer-activated Capture transactions and on time-out reversals (and debit cancellations); it must be empty on authorizations, returns, reversals, cancellations, inquiries and similar requests.**<br><br>**Why this is a defect:** ATL105 2026-5 Element 49 says the local date and local time is only sent in a POS and CAT Capture transaction, and that merchants should also send it for Debit Cancellation and Time-out Reversal transactions.<br><br>**Effect:** The request carries a preauthorization date and time that does not apply to its transaction type.<br><br>**Fix:** Leave Local Date and Local Time empty on this step.<br><br>**Review:** ❌ confirmed - Local Date and Local Time is sent on a transaction that is not a POS/CAT capture, time-out reversal or debit cancellation (Element 49, p.388); no program section of 2026-5 adds other uses.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.388 (13-48)**, 13.2 Element 49 Local Date and Local Time: "The local date and local time is only sent in a POS and CAT Capture transaction. Merchant should also send terminal local date and time for Debit Cancellation and Time out Reversal transactions." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=388>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.388 (13-48)**, 13.2 Element 49 Local Date and Local Time: "Identifies the local date (MMDDYY) and local time (HHMM) of a preauthorized transaction." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=388>)

</td>
<td align="left" valign="top">

**Worked example - TC-010222** (BR29_TS5_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm)*<br>**Test case design:** AUTH_ONLY / MAGSTRIPE; step 1 auth_only (Transaction Type 3, entry mode 90) → Financial Transaction Request<br>**Step 1 - auth_only - Financial Transaction Request** ([TD-TC-010222.json](<../../../Full-run-11_Dec/acormida_bp_paypoint_fleet/test_data/TD-TC-010222.json>))

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "165",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "3",
        "CardType": "053"
      },
      "AccountNumber": "501543643361979023059221",
      "CardDiscretionaryBlockData": "417427524031076513513491823990940678539130985330082",
      "EncryptedPINBlockData": "B30222508EAE0CEB46D30E581CA187406142",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "102221",
      "ApprovalNumber": "JOZKV8",
      "LocalDateandLocalTime": "0615251430",  // ❌ ACTUAL "0615251430" → ✅ EXPECTED: empty: Local Date and Local Time is sent only in POS/CAT Capture transactions and time-out reversals  [D-LIF-015]
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "2769731026",
      "JobNumber": "7654138725",
      "DriverIdentificationNumber": "8041408577",
      "FleetEmployeeNumber": "9047809740",
      "License": "1835256479",
      "JobID": "052504925464",
      "Department": "686445856081",
      "CustomerData": "494361718264",
      "UserID": "311334529503",
      "VehicleID": "13298862",
      "FleetTag1": "",
      "FleetTag2": "",
      "FleetTag3": "",
      "FleetTag4": "",
      "FleetTag5": ""
    },
    "Product Code Data Segment": {
      "SegmentType": "102",
      "SegmentLength": "029",
      "ServiceLevel": "F",
      "NumberofProducts": "01",
      "ProductCode": "001",
      "UnitofMeasure": "G",
      "Quantity": "01",
      "UnitPrice": "21503",
      "ProductAmount": "1503"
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

**What is wrong:** Step 1 **Standard Message Data Segment → LocalDateandLocalTime**<br>• **Actual** = `0615251430` ❌<br>• **Expected** = empty: Local Date and Local Time is sent only in POS/CAT Capture transactions and time-out reversals ✅<br>• **Note**: new transaction at step 1 (3 (POS Authorization Only))<br><br>**Check by hand:** [TD-TC-010222.json](<../../../Full-run-11_Dec/acormida_bp_paypoint_fleet/test_data/TD-TC-010222.json>) → `/Financial Transaction Request/Standard Message Data Segment/LocalDateandLocalTime` → [PDF p.388](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=388>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 97 occurrences of D-LIF-015 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/LocalDateandLocalTime</code></td><td><code>0615251430</code></td><td>empty: Local Date and Local Time is sent only in POS/CAT Capture transactions and time-out reversals</td><td>97</td><td>TC-010109 (step 2), TC-010110 (step 2), TC-010112 (step 2), TC-010120, TC-010121, TC-010123, TC-010124, TC-010125, TC-010146 (step 2), TC-010147 (step 2), TC-010149 (step 2), TC-010179 (step 2), TC-010180 (step 2), TC-010182 (step 2), TC-010211 (step 2), TC-010212 (step 2), TC-010214 (step 2), TC-010222, TC-010223, TC-010224, TC-010225, TC-010226, TC-010226 (step 3), TC-010227, TC-010228, TC-010229, TC-010230, TC-010232, TC-010234, TC-010235, TC-010236, TC-010237, TC-010238, TC-010238 (step 3), TC-010239, TC-010240, TC-010241, TC-010242, TC-010243, TC-010244, TC-010245, TC-010246, TC-010247, TC-010248, TC-010249, TC-010249 (step 3), TC-010250, TC-010251, TC-010252, TC-010253, TC-010255, TC-010256, TC-010257, TC-010258, TC-010259, TC-010260, TC-010261, TC-010261 (step 3), TC-010262, TC-010263, TC-010264, TC-010265, TC-010266, TC-010267, TC-010268, TC-010269, TC-010270, TC-010270 (step 2), TC-010271, TC-010271 (step 2), TC-010272, TC-010274, TC-010274 (step 2), TC-010275, TC-010276, TC-010277, TC-010277 (step 2), TC-010278, TC-010278 (step 2), TC-010279, TC-010280, TC-010281, TC-010282, TC-010283, TC-010283 (step 2), TC-010284, TC-010284 (step 2), TC-010285, TC-010286, TC-010287, TC-010288, TC-010289, TC-010289 (step 2), TC-010290, TC-010290 (step 2), TC-010291, TC-010292</td></tr></tbody></table>

</details>

---

## Defect 11: Fraud Enhanced Data (Table 039) is not a valid DDMMCCYY date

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

11

</td>
<td align="left" valign="top">

**4 test cases · 4 test data files** (4 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 4 · `needs_client_input` 4 · `requires_review` 4<br>**Example:** **TC-010093**<br>**Test case IDs:** TC-010093, TC-010134, TC-010165, TC-010198<br>

<details><summary>All 4 test cases (ID - name)</summary>

• **TC-010093** (BR29_TS1_TC7) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-010134 (BR29_TS2_TC7) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-010165 (BR29_TS3_TC7) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-010198 (BR29_TS4_TC7) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-034` · Medium

</td>
<td align="left" valign="top">

**Table 039 data must be 8 digits forming a real calendar date in DDMMCCYY order.**<br><br>**Why this is a defect:** Appendix I defines Fraud Enhanced Data as an 8-byte field holding the last registered user profile change date and states that it must be in DDMMCCYY format.<br><br>**Effect:** A value that is not a valid date cannot be used for fraud scoring, so the network may reject the field.<br><br>**Fix:** Send a real date in DDMMCCYY form (for example 15012025) and keep Variable Information Length 008.<br><br>**Review:** ❌ confirmed - Table 039 value is not a valid DDMMCCYY date (p.583).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.582 (I-33)**, Appendix I Variable Information Data Layouts - Fraud Enhanced Data (Table 039): "Fixed length of 8 bytes." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=582>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.583 (I-34)**, Appendix I Variable Information Data Layouts - Fraud Enhanced Data (Table 039): "Last registered user profile change date. It must be in DDMMCCYY format." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=583>)

</td>
<td align="left" valign="top">

**Worked example - TC-010093** (BR29_TS1_TC7) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-010093.json](<../../../Full-run-11_Dec/acormida_bp_paypoint_fleet/test_data/TD-TC-010093.json>))

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "165",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "053"
      },
      "AccountNumber": "171593587954181006011376",
      "CardDiscretionaryBlockData": "233005548532708203266300412970223289777236498930096",
      "EncryptedPINBlockData": "68B8E8DC809AC917DEA0A85A3765BC61F51C",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "100931",
      "ApprovalNumber": "TGFCKI",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "8426570418",
      "JobNumber": "5376906102",
      "DriverIdentificationNumber": "8059292047",
      "FleetEmployeeNumber": "4357548576",
      "License": "8757487957",
      "JobID": "586388671670",
      "Department": "775724391151",
      "CustomerData": "537713698202",
      "UserID": "155127572167",
      "VehicleID": "27201019",
      "FleetTag1": "",
      "FleetTag2": "",
      "FleetTag3": "",
      "FleetTag4": "",
      "FleetTag5": ""
    },
    "Product Code Data Segment": {
      "SegmentType": "102",
      "SegmentLength": "029",
      "ServiceLevel": "F",
      "NumberofProducts": "01",
      "ProductCode": "001",
      "UnitofMeasure": "G",
      "Quantity": "01",
      "UnitPrice": "21503",
      "ProductAmount": "1503"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "040",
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
          "VariableInformationIndicator": "039",
          "VariableInformationLength": "008",
          "VariableInformation": "27469739"  // ❌ ACTUAL "27469739" → ✅ EXPECTED: valid DDMMCCYY date  [D-VI-034]
        }
      ]
    }
  }
}
```

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformation**<br>• **Actual** = `27469739` ❌<br>• **Expected** = valid DDMMCCYY date ✅<br>• **Note**: Table 039: '27469739' is not a valid DDMMCCYY date<br><br>**Check by hand:** [TD-TC-010093.json](<../../../Full-run-11_Dec/acormida_bp_paypoint_fleet/test_data/TD-TC-010093.json>) → `/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation` → [PDF p.582](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=582>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 4 occurrences of D-VI-034 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>27469739</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-010093</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>45452296</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-010198</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>70223221</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-010134</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>73257888</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-010165</td></tr></tbody></table>

</details>

---

## Defect 12: Universal Unique Identifier (Table 029) sent on a transaction that never received one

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

12

</td>
<td align="left" valign="top">

**4 test cases · 4 test data files** (4 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 4 · `needs_client_input` 4 · `requires_review` 4<br>**Example:** **TC-010117**<br>**Test case IDs:** TC-010117, TC-010154, TC-010187, TC-010219<br>

<details><summary>All 4 test cases (ID - name)</summary>

• **TC-010117** (BR29_TS1_TC21) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-010154 (BR29_TS2_TC19) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-010187 (BR29_TS3_TC20) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-010219 (BR29_TS4_TC20) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-054` · Medium

</td>
<td align="left" valign="top">

**Table 029 carries the UUID the host returned for the original transaction; it is sent only on subsequent transactions of such an original.**<br><br>**Why this is a defect:** 2026-5 allows Table 029 if, and only if, the original received a UUID, which the host returns only when the merchant sent Table 028 = Y.<br><br>**Effect:** The request quotes a UUID the host never issued (the same value in every BR), so the host cannot match it.<br><br>**Fix:** Remove Table 029 from initial requests; on a follow-up, send it only as a runtime link to the UUID returned for an original that sent Table 028 = Y.<br><br>**Review:** ❌ confirmed - Table 029 carries one constant UUID on initial transactions although p.567 allows it only on subsequent transactions whose original received a UUID (requested with Table 028 = Y).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.567 (I-18)**, Appendix I Universal Unique Identifier (Table 029): "This table must be sent on subsequent transactions if, and only if, the original transaction received a UUID in Segment 112, Table 027." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=567>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.567 (I-18)**, Appendix I Use Unique ID (Table 028): "The Universal Unique Identifier is returned in the response if a merchant sends the Use Unique Identifier with value ‘Y’." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=567>)

</td>
<td align="left" valign="top">

**Worked example - TC-010117** (BR29_TS1_TC21) · Positive · response_check<br>**Name:** *BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-010117.json](<../../../Full-run-11_Dec/acormida_bp_paypoint_fleet/test_data/TD-TC-010117.json>))

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "165",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "053"
      },
      "AccountNumber": "171593587954181006011376",
      "CardDiscretionaryBlockData": "233005548532708203266300412970223289777236498930096",
      "EncryptedPINBlockData": "68B8E8DC809AC917DEA0A85A3765BC61F51C",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "101171",
      "ApprovalNumber": "TGFCKI",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "8426570418",
      "JobNumber": "5376906102",
      "DriverIdentificationNumber": "8059292047",
      "FleetEmployeeNumber": "4357548576",
      "License": "8757487957",
      "JobID": "586388671670",
      "Department": "775724391151",
      "CustomerData": "537713698202",
      "UserID": "155127572167",
      "VehicleID": "27201019",
      "FleetTag1": "",
      "FleetTag2": "",
      "FleetTag3": "",
      "FleetTag4": "",
      "FleetTag5": ""
    },
    "Product Code Data Segment": {
      "SegmentType": "102",
      "SegmentLength": "029",
      "ServiceLevel": "F",
      "NumberofProducts": "01",
      "ProductCode": "001",
      "UnitofMeasure": "G",
      "Quantity": "01",
      "UnitPrice": "21503",
      "ProductAmount": "1503"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "073",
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
          "VariableInformationIndicator": "029",
          "VariableInformationLength": "041",
          "VariableInformation": "51TRQLSPF7KFX8TM9RTT5WJ2XSMRIT3ASMKCRB0OG"  // ❌ ACTUAL "51TRQLSPF7KFX8TM9RTT5WJ2XSMRIT3ASMKCRB0OG" → ✅ EXPECTED: no Table 029 - only on a subsequent transaction whose original received a UUID (requested with Table 028 = Y)  [D-VI-054]
        }
      ]
    }
  }
}
```

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformation**<br>• **Actual** = `51TRQLSPF7KFX8TM9RTT5WJ2XSMRIT3ASMKCRB0OG` ❌<br>• **Expected** = no Table 029 - only on a subsequent transaction whose original received a UUID (requested with Table 028 = Y) ✅<br>• **Note**: step 1: no earlier step requested a UUID with Table 028<br><br>**Check by hand:** [TD-TC-010117.json](<../../../Full-run-11_Dec/acormida_bp_paypoint_fleet/test_data/TD-TC-010117.json>) → `/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation` → [PDF p.567](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=567>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 4 occurrences of D-VI-054 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>51TRQLSPF7KFX8TM9RTT5WJ2XSMRIT3ASMKCRB0OG</code></td><td>no Table 029 - only on a subsequent transaction whose original received a UUID (requested with Table 028 = Y)</td><td>4</td><td>TC-010117, TC-010154, TC-010187, TC-010219</td></tr></tbody></table>

</details>

---

## Defect 13: Partial Approval Indicator in Table 009 contradicts Element 121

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

13

</td>
<td align="left" valign="top">

**4 test cases · 4 test data files** (4 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 4 · `needs_client_input` 4 · `requires_review` 4<br>**Example:** **TC-010089**<br>**Test case IDs:** TC-010089, TC-010130, TC-010161, TC-010194<br>

<details><summary>All 4 test cases (ID - name)</summary>

• **TC-010089** (BR29_TS1_TC4) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved<br>• TC-010130 (BR29_TS2_TC4) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-010161 (BR29_TS3_TC4) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-010194 (BR29_TS4_TC4) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-057` · Medium

</td>
<td align="left" valign="top">

**When Table 009 is sent, it states the same partial approval support as Element 121 of Segment 100.**<br><br>**Why this is a defect:** 2026-5 gives Table 009 and Element 121 the same meaning (whether the merchant supports partial approvals); the request says both 0 (not supported) and 1 (supported).<br><br>**Effect:** The host receives contradictory merchant capabilities, so the partial approval outcome of the test is unpredictable.<br><br>**Fix:** Send the same value in Table 009 and Element 121, or omit Table 009.<br><br>**Review:** ❌ confirmed - Table 009 says 0 (not supported) while Element 121 says 1 (supported) in the same request; both state the merchant's partial approval support (p.557, p.440).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.557 (I-8)**, Appendix I Partial Approval Indicator (Table 009): "Indicates whether or not a merchant supports credit/debit/fleet Partial Approvals." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=557>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.440 (13-100)**, 13.2 Element 121 Partial Approval Indicator: "Indicates whether or not a merchant supports credit/debit/fleet Partial Approvals." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=440>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.440 (13-100)**, 13.2 Element 121 Partial Approval Indicator: "Required on all transactions." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=440>)

</td>
<td align="left" valign="top">

**Worked example - TC-010089** (BR29_TS1_TC4) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-010089.json](<../../../Full-run-11_Dec/acormida_bp_paypoint_fleet/test_data/TD-TC-010089.json>))

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "165",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "053"
      },
      "AccountNumber": "171593587954181006011376",
      "CardDiscretionaryBlockData": "233005548532708203266300412970223289777236498930096",
      "EncryptedPINBlockData": "68B8E8DC809AC917DEA0A85A3765BC61F51C",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "100891",
      "ApprovalNumber": "TGFCKI",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "8426570418",
      "JobNumber": "5376906102",
      "DriverIdentificationNumber": "8059292047",
      "FleetEmployeeNumber": "4357548576",
      "License": "8757487957",
      "JobID": "586388671670",
      "Department": "775724391151",
      "CustomerData": "537713698202",
      "UserID": "155127572167",
      "VehicleID": "27201019",
      "FleetTag1": "",
      "FleetTag2": "",
      "FleetTag3": "",
      "FleetTag4": "",
      "FleetTag5": ""
    },
    "Product Code Data Segment": {
      "SegmentType": "102",
      "SegmentLength": "029",
      "ServiceLevel": "F",
      "NumberofProducts": "01",
      "ProductCode": "001",
      "UnitofMeasure": "G",
      "Quantity": "01",
      "UnitPrice": "21503",
      "ProductAmount": "1503"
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
          "VariableInformationIndicator": "009",
          "VariableInformationLength": "001",
          "VariableInformation": "0"  // ❌ ACTUAL "0" → ✅ EXPECTED: 1  [D-VI-057]
        }
      ]
    }
  }
}
```

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformation**<br>• **Actual** = `0` ❌<br>• **Expected** = 1 - the value of Element 121 in Segment 100 ✅<br>• **Corrected value** = `1`<br>• **Note**: Table 009 = 0, Element 121 = 1<br><br>**Check by hand:** [TD-TC-010089.json](<../../../Full-run-11_Dec/acormida_bp_paypoint_fleet/test_data/TD-TC-010089.json>) → `/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation` → [PDF p.557](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=557>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 4 occurrences of D-VI-057 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>0</code></td><td>1 - the value of Element 121 in Segment 100</td><td>4</td><td>TC-010089, TC-010130, TC-010161, TC-010194</td></tr></tbody></table>

</details>

---

## Defect 14: Token PAN Suffix is sent in the request although the authorizer returns it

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

14

</td>
<td align="left" valign="top">

**1 test cases · 1 test data files** (1 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 1 · `needs_client_input` 1 · `requires_review` 1<br>**Example:** **TC-010210**<br>**Test case IDs:** TC-010210<br>

<details><summary>All 1 test cases (ID - name)</summary>

• **TC-010210** (BR29_TS4_TC13) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field presence)<br>`D-PRS-006` · Medium

</td>
<td align="left" valign="top">

**Token PAN Suffix is supplied by the issuer/authorizer and returned in the response; a request leaves it empty.**<br><br>**Why this is a defect:** 2026-5 states that the Token PAN suffix is returned in the response if supplied by the authorizer, and only for Visa/MasterCard and Interlink/Maestro tokenized transactions.<br><br>**Effect:** The request carries an invented PAN suffix, so the test does not reflect a real device message and the receipt check is meaningless.<br><br>**Fix:** Leave Token PAN Suffix empty in the request (keep its Field Separator).<br><br>**Review:** ❌ confirmed - Token PAN Suffix is filled in requests although p.267 and p.483 state that the authorizer returns it in the response.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.267 (12-50)**, 12.19 NFC Payment Tokenization Data Segment: "The Token PAN suffix is returned in the response, if supplied by the authorizer." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.483 (13-143)**, 13.2 Element 197 Token PAN Suffix: "This Data Element is returned only for Visa/MasterCard, and Interlink/Maestro tokenized transactions" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=483>)

</td>
<td align="left" valign="top">

**Worked example - TC-010210** (BR29_TS4_TC13) · Positive · decision_table<br>**Name:** *BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)*<br>**Test case design:** PURCHASE / CONTACTLESS_MOBILE; step 1 purchase (Transaction Type 0, entry mode 82) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-010210.json](<../../../Full-run-11_Dec/acormida_bp_paypoint_fleet/test_data/TD-TC-010210.json>))

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "05",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "165",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "053"
      },
      "AccountNumber": "143767156556972275932447",
      "CardDiscretionaryBlockData": "748189569245357997598245918951554726856392562009940",
      "EncryptedPINBlockData": "FE46AD30DACDB4CEF972BDE34DFEAD7F6DF3",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "102101",
      "ApprovalNumber": "CCPWZF",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "7950792994",
      "JobNumber": "7420554743",
      "DriverIdentificationNumber": "6748023411",
      "FleetEmployeeNumber": "5294687932",
      "License": "5742509412",
      "JobID": "849174720965",
      "Department": "474246770023",
      "CustomerData": "513461730414",
      "UserID": "615660421173",
      "VehicleID": "69359181",
      "FleetTag1": "",
      "FleetTag2": "",
      "FleetTag3": "",
      "FleetTag4": "",
      "FleetTag5": ""
    },
    "Product Code Data Segment": {
      "SegmentType": "102",
      "SegmentLength": "029",
      "ServiceLevel": "F",
      "NumberofProducts": "01",
      "ProductCode": "001",
      "UnitofMeasure": "G",
      "Quantity": "01",
      "UnitPrice": "21503",
      "ProductAmount": "1503"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "026",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "821"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        }
      ]
    },
    "NFC Payment Tokenization Data Segment": {
      "SegmentType": "",
      "SegmentLength": "020",
      "CAVVRevisedFormat": "",
      "TokenRequestorID": "",
      "TokenPANSuffix": "8923",  // ❌ ACTUAL "8923" → ✅ EXPECTED: (empty) - the authorizer returns the Token PAN Suffix in the response  [D-PRS-006]
      "CryptogramTokenData": "",
      "SafeKeyData": "",
      "SafeKeyResponse": "",
      "TAVVCryptogram": "",
      "TAVVResultCode": ""
    }
  }
}
```

**What is wrong:** Step 1 **NFC Payment Tokenization Data Segment → TokenPANSuffix**<br>• **Actual** = `8923` ❌<br>• **Expected** = (empty) - the authorizer returns the Token PAN Suffix in the response ✅<br>• **Note**: Element 197 populated in a request<br><br>**Check by hand:** [TD-TC-010210.json](<../../../Full-run-11_Dec/acormida_bp_paypoint_fleet/test_data/TD-TC-010210.json>) → `/Financial Transaction Request/NFC Payment Tokenization Data Segment/TokenPANSuffix` → [PDF p.267](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 1 occurrences of D-PRS-006 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/NFC Payment Tokenization Data Segment/TokenPANSuffix</code></td><td><code>8923</code></td><td>(empty) - the authorizer returns the Token PAN Suffix in the response</td><td>1</td><td>TC-010210</td></tr></tbody></table>

</details>

---

## Defect 15: Step message label does not match the transaction actually sent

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

15

</td>
<td align="left" valign="top">

**1 test cases · 0 test data files** (0 positive / 1 negative)<br>**DEV status of these test cases:** `pending_sme` 1 · `needs_client_input` 1 · `requires_review` 1<br>**Example:** **TC-010274**<br>**Test case IDs:** TC-010274<br>

<details><summary>All 1 test cases (ID - name)</summary>

• **TC-010274** (BR29_TS9_TC8) - BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return (not supported for this card) → declined (to confirm)

</details>

</td>
<td align="left" valign="top">

**Test design defect**<br>(Test case design)<br>`D-DSN-002` · Low

</td>
<td align="left" valign="top">

**A step's declared message (request name or Appendix G transaction type name) must match the message and Transaction Type code sent for that step.**<br><br>**Why this is a defect:** 2026-5 Appendix G gives each Transaction Type code one name; a step labelled with another code's name misdescribes the request.<br><br>**Effect:** Readers and reports describe the step as a different transaction from the one sent.<br><br>**Fix:** Rename the step's message to the request name or the Appendix G name of the Transaction Type code actually sent.<br><br>**Review:** ❌ confirmed - The step label names a different transaction than the Transaction Type actually sent (Appendix G, pp.545-546).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.545 (G-1)**, Appendix G Valid Transaction Type Codes: "The Transaction Type code (one character) identifies the type of transaction being processed." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=545>)

</td>
<td align="left" valign="top">

**Worked example - TC-010274** (BR29_TS9_TC8) · Negative · single_rule_broken · negative class business_rule<br>**Name:** *BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return (not supported for this card) → declined (to confirm)*<br>**Test case design:** RETURN / MAGSTRIPE; step 1 return (Transaction Type 7, entry mode 90) → Financial Transaction Request; step 2 void_return (Transaction Type U, entry mode 90) → Financial Transaction Request<br>**Test case record (test_cases.jsonl → /tx_legs/1):**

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
    "100",
    "102"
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
  "requires_prior_outcome": "any",
  "prior_outcome_basis": {
    "why": "the spec states no outcome this step needs from the one it follows"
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

<br>**Step 1 - return - Financial Transaction Request** ([TD-TC-010274.step1.return.json](<../../../Full-run-11_Dec/acormida_bp_paypoint_fleet/test_data/TD-TC-010274.step1.return.json>))

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "165",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "7",
        "CardType": "053"
      },
      "AccountNumber": "296803827550213646731604",
      "CardDiscretionaryBlockData": "321881255862447836114485969833180495196846488846554",
      "EncryptedPINBlockData": "D45C3B61130C80BFA0A0B78F9B7749CF6FA8",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "102741",
      "ApprovalNumber": "Z0ILJY",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "1024428982",
      "JobNumber": "8497465115",
      "DriverIdentificationNumber": "9479531718",
      "FleetEmployeeNumber": "3003000863",
      "License": "6841008219",
      "JobID": "260953759368",
      "Department": "318762622668",
      "CustomerData": "882557060609",
      "UserID": "210005793096",
      "VehicleID": "88676432",
      "FleetTag1": "",
      "FleetTag2": "",
      "FleetTag3": "",
      "FleetTag4": "",
      "FleetTag5": ""
    },
    "Product Code Data Segment": {
      "SegmentType": "102",
      "SegmentLength": "029",
      "ServiceLevel": "F",
      "NumberofProducts": "01",
      "ProductCode": "001",
      "UnitofMeasure": "G",
      "Quantity": "01",
      "UnitPrice": "21503",
      "ProductAmount": "1503"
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

<br>**Step 2 - void_return - Financial Transaction Request** ([TD-TC-010274.step2.void-return.json](<../../../Full-run-11_Dec/acormida_bp_paypoint_fleet/test_data/TD-TC-010274.step2.void-return.json>))

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "165",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "U",
        "CardType": "053"
      },
      "AccountNumber": "296803827550213646731604",
      "CardDiscretionaryBlockData": "321881255862447836114485969833180495196846488846554",
      "EncryptedPINBlockData": "5EE79EFD1AEABD4E17EF58C763A895DE7289",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "102741",
      "ApprovalNumber": "A4G5FB",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "1083470525",
      "JobNumber": "4801649917",
      "DriverIdentificationNumber": "8212302122",
      "FleetEmployeeNumber": "7226978485",
      "License": "7937909345",
      "JobID": "721875624581",
      "Department": "424118618914",
      "CustomerData": "063824400086",
      "UserID": "884529925697",
      "VehicleID": "88279874",
      "FleetTag1": "",
      "FleetTag2": "",
      "FleetTag3": "",
      "FleetTag4": "",
      "FleetTag5": ""
    },
    "Product Code Data Segment": {
      "SegmentType": "102",
      "SegmentLength": "029",
      "ServiceLevel": "F",
      "NumberofProducts": "01",
      "ProductCode": "001",
      "UnitofMeasure": "G",
      "Quantity": "01",
      "UnitPrice": "21503",
      "ProductAmount": "1503"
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

**What is wrong:** `/tx_legs/1/message`<br>• **Actual** = `Purchase Reversal` ❌<br>• **Expected** = Void of a Merchandise Return ✅<br>• **Corrected value** = `Void of a Merchandise Return`<br>• **Note**: label names Appendix G code(s) 8 but the request sends U<br><br>**Check by hand:** [test_cases.jsonl](<../../../Full-run-11_Dec/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl>) → `/tx_legs/1/message` → [PDF p.545](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=545>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 1 occurrences of D-DSN-002 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/tx_legs/1/message</code></td><td><code>Purchase Reversal</code></td><td>Void of a Merchandise Return</td><td>1</td><td>TC-010274 (step 2)</td></tr></tbody></table>

</details>

---

## Not defects (recorded, not counted)

• 2 candidate(s) not reported: declared negative-test target (field)<br>• 8 candidate(s) not reported: stand-in or runtime-linked value judged on format only

Generated by atl105-request-validation 0.1.0 · rule book `EE63F5B207B0` · run `R20261213T011330Z` · 2026-12-13 01:13 UTC
