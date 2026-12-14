# Full-run-11_Dec - wex_iso_fleet (BR63 BUYPASS ATL105 WEX ISO Fleet): Defect Sheet - confirmed request-level defects (Spec BUYPASS_Platform_ATL105_Message 2026-5)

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

[Full-run-11_Dec/wex_iso_fleet](<../../../Full-run-11_Dec/wex_iso_fleet>) - BR `wex_iso_fleet` (BR63 BUYPASS ATL105 WEX ISO Fleet, build `full-atl105-edaee56394`), validated only from this run's own files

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
<tr><td>11</td><td><code>D-VI-054</code> Universal Unique Identifier (Table 029) sent on a transaction that never received one</td><td>Test data defect</td><td>Medium</td><td>4</td><td>4</td></tr>
<tr><td>12</td><td><code>D-VI-057</code> Partial Approval Indicator in Table 009 contradicts Element 121</td><td>Test data defect</td><td>Medium</td><td>4</td><td>4</td></tr>
<tr><td>13</td><td><code>D-VI-034</code> Fraud Enhanced Data (Table 039) is not a valid DDMMCCYY date</td><td>Test data defect</td><td>Medium</td><td>3</td><td>3</td></tr>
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

**157 test cases · 210 test data files** (142 positive / 15 negative)<br>**DEV status of these test cases:** `pending_sme` 157 · `needs_client_input` 157 · `requires_review` 157<br>**Example:** **TC-018094**<br>**Test case IDs:** TC-018094..TC-018095, TC-018097..TC-018100, TC-018102..TC-018103, TC-018109..TC-018113, TC-018116..TC-018122, TC-018126, TC-018128..TC-018136, TC-018138..TC-018141, TC-018143..TC-018144, TC-018149..TC-018152, TC-018155..TC-018159, TC-018162..TC-018163, TC-018165..TC-018167, TC-018169..TC-018172, TC-018174..TC-018175, TC-018181..TC-018184, TC-018187..TC-018192, TC-018195..TC-018196, TC-018198..TC-018200, TC-018202..TC-018205, TC-018207..TC-018208, TC-018213..TC-018216, TC-018219..TC-018224, TC-018227..TC-018228, TC-018230..TC-018239, TC-018241, TC-018243..TC-018262, TC-018264..TC-018281, TC-018283..TC-018301<br>

<details><summary>All 157 test cases (ID - name)</summary>

• **TC-018094** (BR63_TS1_TC1) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)<br>• TC-018095 (BR63_TS1_TC2) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 083]<br>• TC-018097 (BR63_TS1_TC3) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved<br>• TC-018098 (BR63_TS1_TC4) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved<br>• TC-018099 (BR63_TS1_TC5) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-018100 (BR63_TS1_TC6) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Customer Name → approved<br>• TC-018102 (BR63_TS1_TC7) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-018103 (BR63_TS1_TC8) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Cardholder Language → approved<br>• TC-018109 (BR63_TS1_TC9) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (US / Canada terminal with the table sent (not validated)) → approved (to confirm)<br>• TC-018110 (BR63_TS1_TC10) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm)<br>• TC-018111 (BR63_TS1_TC11) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved<br>• TC-018112 (BR63_TS1_TC12) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = online_pin → approved<br>• TC-018113 (BR63_TS1_TC13) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fleet Data Segment sent → approved (to confirm)<br>• TC-018116 (BR63_TS1_TC14) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 with the table sent) → approved<br>• TC-018117 (BR63_TS1_TC15) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 without the table) → declined (to confirm)<br>• TC-018118 (BR63_TS1_TC16) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-018119 (BR63_TS1_TC17) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-018120 (BR63_TS1_TC18) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-018121 (BR63_TS1_TC19) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-018122 (BR63_TS1_TC20) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-018126 (BR63_TS1_TC21) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-018128 (BR63_TS1_TC22) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-018129 (BR63_TS1_TC23) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-018130 (BR63_TS1_TC24) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-018131 (BR63_TS1_TC25) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Time-out Reversal (support to confirm) → outcome awaits SME<br>• TC-018132 (BR63_TS1_TC26) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → outcome awaits SME<br>• TC-018133 (BR63_TS1_TC27) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Balance Inquiry (support to confirm) → outcome awaits SME<br>• TC-018134 (BR63_TS1_TC28) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME<br>• TC-018135 (BR63_TS2_TC1) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-018136 (BR63_TS2_TC2) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 083] (support to confirm)<br>• TC-018138 (BR63_TS2_TC3) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-018139 (BR63_TS2_TC4) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-018140 (BR63_TS2_TC5) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-018141 (BR63_TS2_TC6) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-018143 (BR63_TS2_TC7) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-018144 (BR63_TS2_TC8) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-018149 (BR63_TS2_TC9) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-018150 (BR63_TS2_TC10) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-018151 (BR63_TS2_TC11) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-018152 (BR63_TS2_TC12) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fleet Data Segment sent → approved (to confirm) (support to confirm)<br>• TC-018155 (BR63_TS2_TC13) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-018156 (BR63_TS2_TC14) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-018157 (BR63_TS2_TC15) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-018158 (BR63_TS2_TC16) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-018159 (BR63_TS2_TC17) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-018162 (BR63_TS2_TC18) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-018163 (BR63_TS2_TC19) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-018165 (BR63_TS2_TC20) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-018166 (BR63_TS3_TC1) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-018167 (BR63_TS3_TC2) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) [Card Type 083] (support to confirm)<br>• TC-018169 (BR63_TS3_TC3) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-018170 (BR63_TS3_TC4) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-018171 (BR63_TS3_TC5) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-018172 (BR63_TS3_TC6) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-018174 (BR63_TS3_TC7) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-018175 (BR63_TS3_TC8) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-018181 (BR63_TS3_TC9) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-018182 (BR63_TS3_TC10) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-018183 (BR63_TS3_TC11) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-018184 (BR63_TS3_TC12) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Fleet Data Segment sent → approved (to confirm) (support to confirm)<br>• TC-018187 (BR63_TS3_TC13) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with track = 1 → approved (support to confirm)<br>• TC-018188 (BR63_TS3_TC14) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-018189 (BR63_TS3_TC15) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-018190 (BR63_TS3_TC16) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-018191 (BR63_TS3_TC17) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-018192 (BR63_TS3_TC18) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-018195 (BR63_TS3_TC19) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-018196 (BR63_TS3_TC20) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-018198 (BR63_TS3_TC21) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-018199 (BR63_TS4_TC1) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-018200 (BR63_TS4_TC2) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) [Card Type 083] (support to confirm)<br>• TC-018202 (BR63_TS4_TC3) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-018203 (BR63_TS4_TC4) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-018204 (BR63_TS4_TC5) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-018205 (BR63_TS4_TC6) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-018207 (BR63_TS4_TC7) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-018208 (BR63_TS4_TC8) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-018213 (BR63_TS4_TC9) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-018214 (BR63_TS4_TC10) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-018215 (BR63_TS4_TC11) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-018216 (BR63_TS4_TC12) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fleet Data Segment sent → approved (to confirm) (support to confirm)<br>• TC-018219 (BR63_TS4_TC13) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)<br>• TC-018220 (BR63_TS4_TC14) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-018221 (BR63_TS4_TC15) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-018222 (BR63_TS4_TC16) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-018223 (BR63_TS4_TC17) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-018224 (BR63_TS4_TC18) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-018227 (BR63_TS4_TC19) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-018228 (BR63_TS4_TC20) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-018230 (BR63_TS4_TC21) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-018231 (BR63_TS5_TC1) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm)<br>• TC-018232 (BR63_TS5_TC2) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm) [Card Type 083]<br>• TC-018233 (BR63_TS5_TC3) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only with Fleet Data Segment sent → approved (to confirm)<br>• TC-018234 (BR63_TS5_TC4) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved<br>• TC-018235 (BR63_TS5_TC5) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-018236 (BR63_TS5_TC6) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm)<br>• TC-018237 (BR63_TS5_TC7) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm)<br>• TC-018238 (BR63_TS5_TC8) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-018239 (BR63_TS5_TC9) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-018241 (BR63_TS5_TC10) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-018243 (BR63_TS6_TC2) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) (support to confirm)<br>• TC-018244 (BR63_TS6_TC3) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) [Card Type 083] (support to confirm)<br>• TC-018245 (BR63_TS6_TC4) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Fleet Data Segment sent → approved (to confirm) (support to confirm)<br>• TC-018246 (BR63_TS6_TC5) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-018247 (BR63_TS6_TC6) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-018248 (BR63_TS6_TC7) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-018249 (BR63_TS6_TC8) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-018250 (BR63_TS6_TC9) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-018251 (BR63_TS6_TC10) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-018252 (BR63_TS6_TC11) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-018253 (BR63_TS6_TC12) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-018254 (BR63_TS7_TC1) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Authorization Only → approved (to confirm) (support to confirm)<br>• TC-018255 (BR63_TS7_TC2) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Authorization Only → approved (to confirm) [Card Type 083] (support to confirm)<br>• TC-018256 (BR63_TS7_TC3) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Authorization Only with Fleet Data Segment sent → approved (to confirm) (support to confirm)<br>• TC-018257 (BR63_TS7_TC4) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-018258 (BR63_TS7_TC5) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-018259 (BR63_TS7_TC6) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-018260 (BR63_TS7_TC7) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-018261 (BR63_TS7_TC8) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-018262 (BR63_TS7_TC9) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-018264 (BR63_TS7_TC10) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-018265 (BR63_TS7_TC11) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-018266 (BR63_TS8_TC1) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (to confirm) (support to confirm)<br>• TC-018267 (BR63_TS8_TC2) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (to confirm) [Card Type 083] (support to confirm)<br>• TC-018268 (BR63_TS8_TC3) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Fleet Data Segment sent → approved (to confirm) (support to confirm)<br>• TC-018269 (BR63_TS8_TC4) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-018270 (BR63_TS8_TC5) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-018271 (BR63_TS8_TC6) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-018272 (BR63_TS8_TC7) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-018273 (BR63_TS8_TC8) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-018274 (BR63_TS8_TC9) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-018275 (BR63_TS8_TC10) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-018276 (BR63_TS8_TC11) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-018277 (BR63_TS9_TC3) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm)<br>• TC-018278 (BR63_TS9_TC4) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 083]<br>• TC-018279 (BR63_TS9_TC5) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved<br>• TC-018280 (BR63_TS9_TC6) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved<br>• TC-018281 (BR63_TS9_TC7) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-018283 (BR63_TS9_TC8) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return (not supported for this card) → declined (to confirm)<br>• TC-018284 (BR63_TS10_TC1) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-018285 (BR63_TS10_TC2) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 083] (support to confirm)<br>• TC-018286 (BR63_TS10_TC3) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved (support to confirm)<br>• TC-018287 (BR63_TS10_TC4) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved (support to confirm)<br>• TC-018288 (BR63_TS10_TC5) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-018289 (BR63_TS10_TC6) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-018290 (BR63_TS11_TC1) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-018291 (BR63_TS11_TC2) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return → approved (to confirm) [Card Type 083] (support to confirm)<br>• TC-018292 (BR63_TS11_TC3) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved (support to confirm)<br>• TC-018293 (BR63_TS11_TC4) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved (support to confirm)<br>• TC-018294 (BR63_TS11_TC5) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-018295 (BR63_TS11_TC6) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-018296 (BR63_TS12_TC1) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-018297 (BR63_TS12_TC2) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) [Card Type 083] (support to confirm)<br>• TC-018298 (BR63_TS12_TC3) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved (support to confirm)<br>• TC-018299 (BR63_TS12_TC4) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved (support to confirm)<br>• TC-018300 (BR63_TS12_TC5) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-018301 (BR63_TS12_TC6) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Message structure / Segment Length)<br>`D-MSG-007` · High

</td>
<td align="left" valign="top">

**The Segment Length of Segment 100 must equal the length of every transmitted field, including Segment Type and Segment Length, plus one Field Separator after each field; empty fields still count their separator.**<br><br>**Why this is a defect:** 2026-5 defines Segment Length as the length of all data elements plus all Field Separators, including the Segment Type length, and requires a separator even for fields that are not populated.<br><br>**Effect:** The host reads the segment boundary from this value; a wrong length makes the message structurally invalid and the request may be rejected or misparsed.<br><br>**Fix:** Recompute Segment Length from the fields as sent: add each field's length plus one separator per field, including Segment Type, Segment Length and empty fields, and write it as three digits.<br><br>**Review:** ❌ confirmed - Segment 100 Segment Length excludes the Field Separators that Element 84 (p.406) and the Segment 100 table (p.223) count; same generator pattern in every program.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.406 (13-66)**, 13.2 Element 84 Segment Length: "This figure is calculated using the lengths of all data elements in the segment plus all Field Separators/Product Data Field Delimiters related to those elements." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=406>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.223 (12-6)**, 12.1 Standard Message Data Segment: "Identifies the data segment's length, including Segment Type's length and Field Separators." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=223>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.223 (12-6)**, 12.1 Standard Message Data Segment: "only three fields should be transmitted with the third field followed by a Field Separator. The following table illustrates the layout of the Standard Message Data Segment: Note: All fields are separated by a Field Separator. When a field is not populated, still send the Field Separator." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=223>)

</td>
<td align="left" valign="top">

**Worked example - TC-018094** (BR63_TS1_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-018094.json](<../../../Full-run-11_Dec/wex_iso_fleet/test_data/TD-TC-018094.json>))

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
      "AccountNumber": "679101132394704659295324",
      "CardDiscretionaryBlockData": "588317774410399711543644424317745002120542147220495",
      "EncryptedPINBlockData": "E06788BE951366228291CAA3E1531892E211",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "180941",
      "ApprovalNumber": "COCDT7",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "9790208956",
      "JobNumber": "5535280612",
      "DriverIdentificationNumber": "0880298143",
      "FleetEmployeeNumber": "0119572592",
      "License": "2674258151",
      "JobID": "791293618161",
      "Department": "214291860591",
      "CustomerData": "295488155361",
      "UserID": "946588857993",
      "VehicleID": "34019425",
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

**What is wrong:** Step 1 **Standard Message Data Segment → SegmentLength**<br>• **Actual** = `165` ❌<br>• **Expected** = 183 ✅<br>• **Corrected value** = `183`<br>• **Note**: fields+separators=183; field data only=166<br><br>**Check by hand:** [TD-TC-018094.json](<../../../Full-run-11_Dec/wex_iso_fleet/test_data/TD-TC-018094.json>) → `/Financial Transaction Request/Standard Message Data Segment/SegmentLength` → [PDF p.406](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=406>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 210 occurrences of D-MSG-007 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>111</code></td><td>129</td><td>1</td><td>TC-018190 (step 2)</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>117</code></td><td>135</td><td>1</td><td>TC-018189 (step 2)</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>118</code></td><td>136</td><td>49</td><td>TC-018166, TC-018167, TC-018169, TC-018170, TC-018171, TC-018172, TC-018174, TC-018175, TC-018181, TC-018182, TC-018183, TC-018184, TC-018187, TC-018188, TC-018188 (step 2), TC-018189, TC-018190, TC-018191, TC-018191 (step 2), TC-018192, TC-018195, TC-018196, TC-018198, TC-018254, TC-018255, TC-018256, TC-018257, TC-018257 (step 2), TC-018258, TC-018258 (step 2), TC-018258 (step 3), TC-018259, TC-018259 (step 2), TC-018260, TC-018260 (step 2), TC-018261, TC-018261 (step 2), TC-018262, TC-018264, TC-018264 (step 2), TC-018265, TC-018290, TC-018291, TC-018292, TC-018292 (step 2), TC-018293, TC-018293 (step 2), TC-018294, TC-018295</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>158</code></td><td>176</td><td>3</td><td>TC-018120 (step 2), TC-018157 (step 2), TC-018222 (step 2)</td></tr><tr><td>5</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>164</code></td><td>182</td><td>3</td><td>TC-018119 (step 2), TC-018156 (step 2), TC-018221 (step 2)</td></tr><tr><td>6</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>165</code></td><td>183</td><td>153</td><td>TC-018094, TC-018095, TC-018097, TC-018098, TC-018099, TC-018100, TC-018102, TC-018103, TC-018109, TC-018110, TC-018111, TC-018112, TC-018113, TC-018116, TC-018117, TC-018118, TC-018118 (step 2), TC-018119, TC-018120, TC-018121, TC-018121 (step 2), TC-018122, TC-018126, TC-018128, TC-018129, TC-018130, TC-018131, TC-018132, TC-018133, TC-018134, TC-018135, TC-018136, TC-018138, TC-018139, TC-018140, TC-018141, TC-018143, TC-018144, TC-018149, TC-018150, TC-018151, TC-018152, TC-018155, TC-018155 (step 2), TC-018156, TC-018157, TC-018158, TC-018158 (step 2), TC-018159, TC-018162, TC-018163, TC-018165, TC-018199, TC-018200, TC-018202, TC-018203, TC-018204, TC-018205, TC-018207, TC-018208, TC-018213, TC-018214, TC-018215, TC-018216, TC-018219, TC-018220, TC-018220 (step 2), TC-018221, TC-018222, TC-018223, TC-018223 (step 2), TC-018224, TC-018227, TC-018228, TC-018230, TC-018231, TC-018232, TC-018233, TC-018234, TC-018234 (step 2), TC-018235, TC-018235 (step 2), TC-018235 (step 3), TC-018236, TC-018236 (step 2), TC-018237, TC-018237 (step 2), TC-018238, TC-018238 (step 2), TC-018239, TC-018241, TC-018241 (step 2), TC-018243, TC-018244, TC-018245, TC-018246, TC-018246 (step 2), TC-018247, TC-018247 (step 2), TC-018247 (step 3), TC-018248, TC-018248 (step 2), TC-018249, TC-018249 (step 2), TC-018250, TC-018250 (step 2), TC-018251, TC-018252, TC-018252 (step 2), TC-018253, TC-018266, TC-018267, TC-018268, TC-018269, TC-018269 (step 2), TC-018270, TC-018270 (step 2), TC-018270 (step 3), TC-018271, TC-018271 (step 2), TC-018272, TC-018272 (step 2), TC-018273, TC-018273 (step 2), TC-018274, TC-018275, TC-018275 (step 2), TC-018276, TC-018277, TC-018278, TC-018279, TC-018279 (step 2), TC-018280, TC-018280 (step 2), TC-018281, TC-018283, TC-018283 (step 2), TC-018284, TC-018285, TC-018286, TC-018286 (step 2), TC-018287, TC-018287 (step 2), TC-018288, TC-018289, TC-018296, TC-018297, TC-018298, TC-018298 (step 2), TC-018299, TC-018299 (step 2), TC-018300, TC-018301</td></tr></tbody></table>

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

**85 test cases · 112 test data files** (74 positive / 11 negative)<br>**DEV status of these test cases:** `pending_sme` 85 · `needs_client_input` 85 · `requires_review` 81<br>**Example:** **TC-018094**<br>**Test case IDs:** TC-018094..TC-018095, TC-018097..TC-018100, TC-018102..TC-018103, TC-018109..TC-018113, TC-018116..TC-018122, TC-018126, TC-018128..TC-018136, TC-018138..TC-018141, TC-018143..TC-018144, TC-018149..TC-018152, TC-018155..TC-018159, TC-018162..TC-018163, TC-018165, TC-018231..TC-018239, TC-018241, TC-018243..TC-018253, TC-018277..TC-018281, TC-018283..TC-018289, TC-018302..TC-018303, TC-018305..TC-018306<br>

<details><summary>All 85 test cases (ID - name)</summary>

• **TC-018094** (BR63_TS1_TC1) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)<br>• TC-018095 (BR63_TS1_TC2) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 083]<br>• TC-018097 (BR63_TS1_TC3) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved<br>• TC-018098 (BR63_TS1_TC4) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved<br>• TC-018099 (BR63_TS1_TC5) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-018100 (BR63_TS1_TC6) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Customer Name → approved<br>• TC-018102 (BR63_TS1_TC7) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-018103 (BR63_TS1_TC8) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Cardholder Language → approved<br>• TC-018109 (BR63_TS1_TC9) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (US / Canada terminal with the table sent (not validated)) → approved (to confirm)<br>• TC-018110 (BR63_TS1_TC10) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm)<br>• TC-018111 (BR63_TS1_TC11) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved<br>• TC-018112 (BR63_TS1_TC12) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = online_pin → approved<br>• TC-018113 (BR63_TS1_TC13) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fleet Data Segment sent → approved (to confirm)<br>• TC-018116 (BR63_TS1_TC14) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 with the table sent) → approved<br>• TC-018117 (BR63_TS1_TC15) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 without the table) → declined (to confirm)<br>• TC-018118 (BR63_TS1_TC16) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-018119 (BR63_TS1_TC17) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-018120 (BR63_TS1_TC18) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-018121 (BR63_TS1_TC19) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-018122 (BR63_TS1_TC20) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-018126 (BR63_TS1_TC21) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-018128 (BR63_TS1_TC22) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-018129 (BR63_TS1_TC23) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-018130 (BR63_TS1_TC24) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-018131 (BR63_TS1_TC25) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Time-out Reversal (support to confirm) → outcome awaits SME<br>• TC-018132 (BR63_TS1_TC26) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → outcome awaits SME<br>• TC-018133 (BR63_TS1_TC27) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Balance Inquiry (support to confirm) → outcome awaits SME<br>• TC-018134 (BR63_TS1_TC28) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME<br>• TC-018135 (BR63_TS2_TC1) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-018136 (BR63_TS2_TC2) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 083] (support to confirm)<br>• TC-018138 (BR63_TS2_TC3) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-018139 (BR63_TS2_TC4) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-018140 (BR63_TS2_TC5) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-018141 (BR63_TS2_TC6) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-018143 (BR63_TS2_TC7) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-018144 (BR63_TS2_TC8) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-018149 (BR63_TS2_TC9) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-018150 (BR63_TS2_TC10) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-018151 (BR63_TS2_TC11) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-018152 (BR63_TS2_TC12) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fleet Data Segment sent → approved (to confirm) (support to confirm)<br>• TC-018155 (BR63_TS2_TC13) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-018156 (BR63_TS2_TC14) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-018157 (BR63_TS2_TC15) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-018158 (BR63_TS2_TC16) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-018159 (BR63_TS2_TC17) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-018162 (BR63_TS2_TC18) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-018163 (BR63_TS2_TC19) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-018165 (BR63_TS2_TC20) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-018231 (BR63_TS5_TC1) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm)<br>• TC-018232 (BR63_TS5_TC2) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm) [Card Type 083]<br>• TC-018233 (BR63_TS5_TC3) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only with Fleet Data Segment sent → approved (to confirm)<br>• TC-018234 (BR63_TS5_TC4) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved<br>• TC-018235 (BR63_TS5_TC5) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-018236 (BR63_TS5_TC6) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm)<br>• TC-018237 (BR63_TS5_TC7) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm)<br>• TC-018238 (BR63_TS5_TC8) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-018239 (BR63_TS5_TC9) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-018241 (BR63_TS5_TC10) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-018243 (BR63_TS6_TC2) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) (support to confirm)<br>• TC-018244 (BR63_TS6_TC3) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) [Card Type 083] (support to confirm)<br>• TC-018245 (BR63_TS6_TC4) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Fleet Data Segment sent → approved (to confirm) (support to confirm)<br>• TC-018246 (BR63_TS6_TC5) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-018247 (BR63_TS6_TC6) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-018248 (BR63_TS6_TC7) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-018249 (BR63_TS6_TC8) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-018250 (BR63_TS6_TC9) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-018251 (BR63_TS6_TC10) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-018252 (BR63_TS6_TC11) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-018253 (BR63_TS6_TC12) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-018277 (BR63_TS9_TC3) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm)<br>• TC-018278 (BR63_TS9_TC4) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 083]<br>• TC-018279 (BR63_TS9_TC5) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved<br>• TC-018280 (BR63_TS9_TC6) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved<br>• TC-018281 (BR63_TS9_TC7) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-018283 (BR63_TS9_TC8) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return (not supported for this card) → declined (to confirm)<br>• TC-018284 (BR63_TS10_TC1) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-018285 (BR63_TS10_TC2) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 083] (support to confirm)<br>• TC-018286 (BR63_TS10_TC3) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved (support to confirm)<br>• TC-018287 (BR63_TS10_TC4) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved (support to confirm)<br>• TC-018288 (BR63_TS10_TC5) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-018289 (BR63_TS10_TC6) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-018302 (BR63_TS6_TC1) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only Product Code one byte over its documented maximum length (3) → declined (support to confirm)<br>• TC-018303 (BR63_TS9_TC1) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return Required field Account Number omitted → declined<br>• TC-018305 (BR63_TS57_TC1) - BUYPASS ATL105 WEX ISO Fleet SAMPLE Petroleum POS Magnetic Stripe Authorization Only Driver/Identification Number one byte over its documented maximum length (10) → declined<br>• TC-018306 (BR63_TS9_TC2) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return Required field Terminal Identifier omitted → declined

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field format)<br>`D-FLD-013` · High

</td>
<td align="left" valign="top">

**For a Track 2 read, Account Number plus Card Discretionary Block Data is at most 37 characters.**<br><br>**Why this is a defect:** 2026-5 limits the combined Account Number and Card Discretionary Block Data to 37 characters for Track 2 data.<br><br>**Effect:** The track data cannot come from a real card; the host rejects or truncates it, so card-present swipe tests use impossible data.<br><br>**Fix:** Use a realistic Track 2: account number + = + YYMM + service code + discretionary data, 37 characters at most.<br><br>**Review:** ❌ confirmed - Account Number (24) plus Card Discretionary Block Data (51) exceed the 37-character Track 2 limit (p.371) on magnetic-stripe track reads (PAN Entry Mode 90/91/80/02, p.638).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.371 (13-31)**, 13.2 Element 12 Card Discretionary Block Data: "Account Number and Card Discretionary Block Data combined do not exceed 76 characters for Track 1 or 37 characters for Track 2." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=371>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.638 (J-1)**, Appendix J Valid Point-of-Service Entry Mode Codes: "Magnetic stripe read with full track data1 sent to the host" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=638>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.638 (J-1)**, Appendix J Valid Point-of-Service Entry Mode Codes: "Full contactless magnetic stripe read with track data1 sent to the host" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=638>)

</td>
<td align="left" valign="top">

**Worked example - TC-018094** (BR63_TS1_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-018094.json](<../../../Full-run-11_Dec/wex_iso_fleet/test_data/TD-TC-018094.json>))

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
      "AccountNumber": "679101132394704659295324",
      "CardDiscretionaryBlockData": "588317774410399711543644424317745002120542147220495",  // ❌ ACTUAL "588317774410399711543644424317745002120542147220495" → ✅ EXPECTED: Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)  [D-FLD-013]
      "EncryptedPINBlockData": "E06788BE951366228291CAA3E1531892E211",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "180941",
      "ApprovalNumber": "COCDT7",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "9790208956",
      "JobNumber": "5535280612",
      "DriverIdentificationNumber": "0880298143",
      "FleetEmployeeNumber": "0119572592",
      "License": "2674258151",
      "JobID": "791293618161",
      "Department": "214291860591",
      "CustomerData": "295488155361",
      "UserID": "946588857993",
      "VehicleID": "34019425",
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

**What is wrong:** Step 1 **Standard Message Data Segment → CardDiscretionaryBlockData**<br>• **Actual** = `588317774410399711543644424317745002120542147220495` ❌<br>• **Expected** = Account Number + Card Discretionary Block Data of at most 37 characters (Track 2) ✅<br>• **Note**: PAN Entry Mode 90: Account Number 24 + Card Discretionary Block Data 51 = 75 characters<br><br>**Check by hand:** [TD-TC-018094.json](<../../../Full-run-11_Dec/wex_iso_fleet/test_data/TD-TC-018094.json>) → `/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData` → [PDF p.371](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=371>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 112 occurrences of D-FLD-013 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>074326797586714855338544128900668233882021589927617</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-018306</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>084935078137307396810693914517061259072567753939411</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-018249, TC-018249 (step 2)</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>095122633492890690787945538418404928198322297800042</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-018303</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>102658695426525753074526417140582602986133881082613</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-018279, TC-018279 (step 2)</td></tr><tr><td>5</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>113760689545270853707427414952657119171164640147540</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-018121, TC-018121 (step 2)</td></tr><tr><td>6</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>115075132516433200981000923779960479945104362670589</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-018233</td></tr><tr><td>7</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>176322924011067658976421568329150186887035925074908</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-018278</td></tr><tr><td>8</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>209502168075964664213847846237015640970848834397445</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-018280, TC-018280 (step 2)</td></tr><tr><td>9</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>218923528605259498631529669538274120253246249659196</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-018245</td></tr><tr><td>10</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>221843424377950551418483080843575452836134797726562</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-018157 (step 2)</td></tr><tr><td>11</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>238555825416979989700620175510853864875923882491940</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-018236, TC-018236 (step 2)</td></tr><tr><td>12</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>300040302919818292114262966035482633906910714394408</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-018246, TC-018246 (step 2)</td></tr><tr><td>13</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>303420142176849837127347211231079298852856774799424</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-018152</td></tr><tr><td>14</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>323060950866263840697333738748659772674727269533426</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-018159</td></tr><tr><td>15</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>334564250508906374418003357302077406958532890803888</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-018129</td></tr><tr><td>16</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>338666638501905133083471553067750858580843059069861</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-018156, TC-018156 (step 2)</td></tr><tr><td>17</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>359913190578340649168647060704196274969919457185538</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-018251</td></tr><tr><td>18</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>369681713575025595594703321309907040276546298200828</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-018136</td></tr><tr><td>19</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>371337484878254500687886082798896924663395045933711</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-018095</td></tr><tr><td>20</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>392033603350458319742230158505271065077741368910280</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-018288</td></tr><tr><td>21</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>395028937962481496381378148493231712713551645504753</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-018252, TC-018252 (step 2)</td></tr><tr><td>22</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>407041581968379743131708112933831279225485942377540</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-018120 (step 2)</td></tr><tr><td>23</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>410682727916128351833726386037406532207263434845210</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-018302</td></tr><tr><td>24</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>426677668481321357620127170147770254457758208982316</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-018234, TC-018234 (step 2)</td></tr><tr><td>25</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>436299786951001530584816539698383468935152496394612</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-018113</td></tr><tr><td>26</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>459422918992816274456138568416830616086232998195691</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-018130</td></tr><tr><td>27</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>476451978200506236880882064749690159876364565155409</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>13</td><td>TC-018135, TC-018138, TC-018139, TC-018140, TC-018141, TC-018143, TC-018144, TC-018149, TC-018150, TC-018151, TC-018162, TC-018163, TC-018165</td></tr><tr><td>28</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>484541809733983817433214667792641882149589726323785</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-018239</td></tr><tr><td>29</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>527869082879629811544306937952337548089697234119097</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-018235, TC-018235 (step 2), TC-018235 (step 3)</td></tr><tr><td>30</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>547503962756594586020071020431748849692760963291304</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-018284, TC-018289</td></tr><tr><td>31</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>557463495385695794350168315534499273779008137519918</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-018238, TC-018238 (step 2)</td></tr><tr><td>32</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>581139783289894563236885667364045604529919013329921</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-018119, TC-018119 (step 2)</td></tr><tr><td>33</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>587054310762289406830481032071491224738856807385355</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-018241, TC-018241 (step 2)</td></tr><tr><td>34</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>588317774410399711543644424317745002120542147220495</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>15</td><td>TC-018094, TC-018097, TC-018098, TC-018099, TC-018100, TC-018102, TC-018103, TC-018109, TC-018110, TC-018111, TC-018112, TC-018116, TC-018117, TC-018126, TC-018128</td></tr><tr><td>35</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>591650690904445511883008187643289698896830316833743</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-018155, TC-018155 (step 2)</td></tr><tr><td>36</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>600949647879497908817601542023614996768550762220100</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-018247, TC-018247 (step 2), TC-018247 (step 3)</td></tr><tr><td>37</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>601616897812350520065371140718891440184995761959114</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-018132</td></tr><tr><td>38</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>604007832345598328615238069894293738854733227311620</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-018250, TC-018250 (step 2)</td></tr><tr><td>39</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>604483093184277202355453417175379140719267386751520</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-018285</td></tr><tr><td>40</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>608211219312514335398535418901239606825526488808673</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-018287, TC-018287 (step 2)</td></tr><tr><td>41</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>662426114322479744446344460860073685806833796966415</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-018157</td></tr><tr><td>42</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>686644615336009086974440146109711856110815473767339</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-018120</td></tr><tr><td>43</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>712006827810762993973154924826007438446003708889845</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-018243, TC-018253</td></tr><tr><td>44</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>712039932858709088057065284443073045400099089958401</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-018231</td></tr><tr><td>45</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>715008694118627156614600710608907030171985860477210</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-018286, TC-018286 (step 2)</td></tr><tr><td>46</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>729354433176754099638042264671021624525127762663067</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-018305</td></tr><tr><td>47</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>730930814535878540369237673168779238094941106016908</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-018283, TC-018283 (step 2)</td></tr><tr><td>48</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>804924658753780882683347593892115646565763408428744</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-018158, TC-018158 (step 2)</td></tr><tr><td>49</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>855109084664611996985881999474203641609869975718781</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-018134</td></tr><tr><td>50</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>859791136884161651355394090902679649577964679810629</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-018237, TC-018237 (step 2)</td></tr><tr><td>51</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>910736727494069271169390698456223537089738891541193</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-018118, TC-018118 (step 2)</td></tr><tr><td>52</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>924235534903113709563129165013639535179247078379426</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-018281</td></tr><tr><td>53</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>926792626437703531375213717446558152133837834698512</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-018244</td></tr><tr><td>54</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>929020411956221422993127369004582760363896327498208</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-018131</td></tr><tr><td>55</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>930069841613134883965780926798618882159380774144460</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-018232</td></tr><tr><td>56</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>935193115878265579185838812746924933089347608904701</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-018248, TC-018248 (step 2)</td></tr><tr><td>57</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>965173628484886837223404732094433626743991053270872</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-018133</td></tr><tr><td>58</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>983952091673153988001391888583505756553651609967833</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-018277</td></tr><tr><td>59</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>998863141957040224150099703355199724177430491903368</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-018122</td></tr></tbody></table>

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

**85 test cases · 85 test data files** (81 positive / 4 negative)<br>**DEV status of these test cases:** `pending_sme` 85 · `needs_client_input` 85 · `requires_review` 85<br>**Example:** **TC-018094**<br>**Test case IDs:** TC-018094..TC-018095, TC-018097..TC-018100, TC-018102..TC-018103, TC-018109..TC-018113, TC-018116..TC-018122, TC-018126, TC-018128..TC-018129, TC-018135..TC-018136, TC-018138..TC-018141, TC-018143..TC-018144, TC-018149..TC-018152, TC-018155..TC-018159, TC-018162..TC-018163, TC-018165..TC-018167, TC-018169..TC-018172, TC-018174..TC-018175, TC-018181..TC-018184, TC-018187..TC-018192, TC-018195..TC-018196, TC-018198..TC-018200, TC-018202..TC-018205, TC-018207..TC-018208, TC-018213..TC-018216, TC-018219..TC-018224, TC-018227..TC-018228, TC-018230<br>

<details><summary>All 85 test cases (ID - name)</summary>

• **TC-018094** (BR63_TS1_TC1) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)<br>• TC-018095 (BR63_TS1_TC2) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 083]<br>• TC-018097 (BR63_TS1_TC3) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved<br>• TC-018098 (BR63_TS1_TC4) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved<br>• TC-018099 (BR63_TS1_TC5) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-018100 (BR63_TS1_TC6) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Customer Name → approved<br>• TC-018102 (BR63_TS1_TC7) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-018103 (BR63_TS1_TC8) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Cardholder Language → approved<br>• TC-018109 (BR63_TS1_TC9) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (US / Canada terminal with the table sent (not validated)) → approved (to confirm)<br>• TC-018110 (BR63_TS1_TC10) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm)<br>• TC-018111 (BR63_TS1_TC11) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved<br>• TC-018112 (BR63_TS1_TC12) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = online_pin → approved<br>• TC-018113 (BR63_TS1_TC13) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fleet Data Segment sent → approved (to confirm)<br>• TC-018116 (BR63_TS1_TC14) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 with the table sent) → approved<br>• TC-018117 (BR63_TS1_TC15) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 without the table) → declined (to confirm)<br>• TC-018118 (BR63_TS1_TC16) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-018119 (BR63_TS1_TC17) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-018120 (BR63_TS1_TC18) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-018121 (BR63_TS1_TC19) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-018122 (BR63_TS1_TC20) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-018126 (BR63_TS1_TC21) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-018128 (BR63_TS1_TC22) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-018129 (BR63_TS1_TC23) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-018135 (BR63_TS2_TC1) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-018136 (BR63_TS2_TC2) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 083] (support to confirm)<br>• TC-018138 (BR63_TS2_TC3) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-018139 (BR63_TS2_TC4) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-018140 (BR63_TS2_TC5) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-018141 (BR63_TS2_TC6) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-018143 (BR63_TS2_TC7) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-018144 (BR63_TS2_TC8) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-018149 (BR63_TS2_TC9) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-018150 (BR63_TS2_TC10) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-018151 (BR63_TS2_TC11) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-018152 (BR63_TS2_TC12) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fleet Data Segment sent → approved (to confirm) (support to confirm)<br>• TC-018155 (BR63_TS2_TC13) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-018156 (BR63_TS2_TC14) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-018157 (BR63_TS2_TC15) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-018158 (BR63_TS2_TC16) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-018159 (BR63_TS2_TC17) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-018162 (BR63_TS2_TC18) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-018163 (BR63_TS2_TC19) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-018165 (BR63_TS2_TC20) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-018166 (BR63_TS3_TC1) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-018167 (BR63_TS3_TC2) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) [Card Type 083] (support to confirm)<br>• TC-018169 (BR63_TS3_TC3) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-018170 (BR63_TS3_TC4) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-018171 (BR63_TS3_TC5) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-018172 (BR63_TS3_TC6) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-018174 (BR63_TS3_TC7) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-018175 (BR63_TS3_TC8) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-018181 (BR63_TS3_TC9) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-018182 (BR63_TS3_TC10) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-018183 (BR63_TS3_TC11) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-018184 (BR63_TS3_TC12) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Fleet Data Segment sent → approved (to confirm) (support to confirm)<br>• TC-018187 (BR63_TS3_TC13) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with track = 1 → approved (support to confirm)<br>• TC-018188 (BR63_TS3_TC14) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-018189 (BR63_TS3_TC15) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-018190 (BR63_TS3_TC16) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-018191 (BR63_TS3_TC17) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-018192 (BR63_TS3_TC18) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-018195 (BR63_TS3_TC19) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-018196 (BR63_TS3_TC20) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-018198 (BR63_TS3_TC21) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-018199 (BR63_TS4_TC1) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-018200 (BR63_TS4_TC2) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) [Card Type 083] (support to confirm)<br>• TC-018202 (BR63_TS4_TC3) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-018203 (BR63_TS4_TC4) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-018204 (BR63_TS4_TC5) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-018205 (BR63_TS4_TC6) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-018207 (BR63_TS4_TC7) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-018208 (BR63_TS4_TC8) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-018213 (BR63_TS4_TC9) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-018214 (BR63_TS4_TC10) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-018215 (BR63_TS4_TC11) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-018216 (BR63_TS4_TC12) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fleet Data Segment sent → approved (to confirm) (support to confirm)<br>• TC-018219 (BR63_TS4_TC13) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)<br>• TC-018220 (BR63_TS4_TC14) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-018221 (BR63_TS4_TC15) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-018222 (BR63_TS4_TC16) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-018223 (BR63_TS4_TC17) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-018224 (BR63_TS4_TC18) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-018227 (BR63_TS4_TC19) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-018228 (BR63_TS4_TC20) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-018230 (BR63_TS4_TC21) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field presence)<br>`D-PRS-002` · High

</td>
<td align="left" valign="top">

**An original purchase request (not a completion of a prior authorization) must not carry an Approval Number.**<br><br>**Why this is a defect:** 2026-5 states that a Purchase Request that includes an Approval Number is considered preauthorized and BUYPASS does not go out for authorization.<br><br>**Effect:** The host treats the purchase as an already-approved completion, so the issuer authorization the test intends to exercise never happens.<br><br>**Fix:** Leave Approval Number empty (keep its Field Separator) on original purchase requests; populate it only on completions and reversals that reference a prior approval.<br><br>**Review:** ❌ confirmed - A new purchase carries an Approval Number, so per Element 5 (p.368) the Purchase Request is treated as preauthorized and is not authorized online.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.368 (13-28)**, 13.2 Element 5 Approval Number: "If it is included in a Purchase Request, then the Purchase Request is considered preauthorized, and BUYPASS does not go out for authorization." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=368>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.545 (G-1)**, Appendix G Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=545>)

</td>
<td align="left" valign="top">

**Worked example - TC-018094** (BR63_TS1_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-018094.json](<../../../Full-run-11_Dec/wex_iso_fleet/test_data/TD-TC-018094.json>))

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
      "AccountNumber": "679101132394704659295324",
      "CardDiscretionaryBlockData": "588317774410399711543644424317745002120542147220495",
      "EncryptedPINBlockData": "E06788BE951366228291CAA3E1531892E211",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "180941",
      "ApprovalNumber": "COCDT7",  // ❌ ACTUAL "COCDT7" → ✅ EXPECTED: (not populated on an original Purchase request)  [D-PRS-002]
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "9790208956",
      "JobNumber": "5535280612",
      "DriverIdentificationNumber": "0880298143",
      "FleetEmployeeNumber": "0119572592",
      "License": "2674258151",
      "JobID": "791293618161",
      "Department": "214291860591",
      "CustomerData": "295488155361",
      "UserID": "946588857993",
      "VehicleID": "34019425",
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

**What is wrong:** Step 1 **Standard Message Data Segment → ApprovalNumber**<br>• **Actual** = `COCDT7` ❌<br>• **Expected** = (not populated on an original Purchase request) ✅<br><br>**Check by hand:** [TD-TC-018094.json](<../../../Full-run-11_Dec/wex_iso_fleet/test_data/TD-TC-018094.json>) → `/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber` → [PDF p.368](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=368>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 85 occurrences of D-PRS-002 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>09AB87</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-018120</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>0ZXM1Q</code></td><td>(not populated on an original Purchase request)</td><td>16</td><td>TC-018166, TC-018167, TC-018169, TC-018170, TC-018171, TC-018172, TC-018174, TC-018175, TC-018181, TC-018182, TC-018183, TC-018184, TC-018187, TC-018195, TC-018196, TC-018198</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>1G43YC</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-018190</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>250YVW</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-018155</td></tr><tr><td>5</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>B2TR89</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-018222</td></tr><tr><td>6</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>BKFIDP</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-018188</td></tr><tr><td>7</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>C5NEBN</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-018119</td></tr><tr><td>8</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>CNT7UF</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-018220</td></tr><tr><td>9</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>COCDT7</code></td><td>(not populated on an original Purchase request)</td><td>18</td><td>TC-018094, TC-018095, TC-018097, TC-018098, TC-018099, TC-018100, TC-018102, TC-018103, TC-018109, TC-018110, TC-018111, TC-018112, TC-018113, TC-018116, TC-018117, TC-018126, TC-018128, TC-018129</td></tr><tr><td>10</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>EDW9C4</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-018157</td></tr><tr><td>11</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>EVFDQX</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-018118</td></tr><tr><td>12</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>FHMMN3</code></td><td>(not populated on an original Purchase request)</td><td>15</td><td>TC-018135, TC-018136, TC-018138, TC-018139, TC-018140, TC-018141, TC-018143, TC-018144, TC-018149, TC-018150, TC-018151, TC-018152, TC-018162, TC-018163, TC-018165</td></tr><tr><td>13</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>GGXJQ1</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-018156</td></tr><tr><td>14</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>HN66ZL</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-018191</td></tr><tr><td>15</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>LN7QKC</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-018159</td></tr><tr><td>16</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>M6YDGA</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-018192</td></tr><tr><td>17</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>MJX2MP</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-018223</td></tr><tr><td>18</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>QWDXE0</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-018158</td></tr><tr><td>19</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>R80KSF</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-018221</td></tr><tr><td>20</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>RB42ED</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-018224</td></tr><tr><td>21</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>RX97RK</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-018189</td></tr><tr><td>22</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>SYV2Z8</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-018122</td></tr><tr><td>23</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>VRBHEP</code></td><td>(not populated on an original Purchase request)</td><td>16</td><td>TC-018199, TC-018200, TC-018202, TC-018203, TC-018204, TC-018205, TC-018207, TC-018208, TC-018213, TC-018214, TC-018215, TC-018216, TC-018219, TC-018227, TC-018228, TC-018230</td></tr><tr><td>24</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>W302DC</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-018121</td></tr></tbody></table>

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

**20 test cases · 20 test data files** (20 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 20 · `needs_client_input` 20 · `requires_review` 20<br>**Example:** **TC-018121**<br>**Test case IDs:** TC-018121..TC-018122, TC-018158..TC-018159, TC-018191..TC-018192, TC-018223..TC-018224, TC-018238..TC-018239, TC-018250..TC-018251, TC-018261..TC-018262, TC-018273..TC-018274, TC-018281, TC-018288, TC-018294, TC-018300<br>

<details><summary>All 20 test cases (ID - name)</summary>

• **TC-018121** (BR63_TS1_TC19) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-018122 (BR63_TS1_TC20) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-018158 (BR63_TS2_TC16) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-018159 (BR63_TS2_TC17) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-018191 (BR63_TS3_TC17) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-018192 (BR63_TS3_TC18) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-018223 (BR63_TS4_TC17) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-018224 (BR63_TS4_TC18) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-018238 (BR63_TS5_TC8) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-018239 (BR63_TS5_TC9) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-018250 (BR63_TS6_TC9) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-018251 (BR63_TS6_TC10) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-018261 (BR63_TS7_TC8) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-018262 (BR63_TS7_TC9) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-018273 (BR63_TS8_TC8) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-018274 (BR63_TS8_TC9) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-018281 (BR63_TS9_TC7) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-018288 (BR63_TS10_TC5) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-018294 (BR63_TS11_TC5) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-018300 (BR63_TS12_TC5) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 105 Totals data)<br>`D-TOT-010` · High

</td>
<td align="left" valign="top">

**Every Totals Request carries the merchant's totals password: up to six digits, right-aligned with spaces when shorter.**<br><br>**Why this is a defect:** ATL105 2026-5 states that the password is required for a totals request and is matched against the password in the merchant profile at BUYPASS.<br><br>**Effect:** Without the password the host cannot match the merchant profile, so the approved totals the test expects cannot be returned.<br><br>**Fix:** Populate Password with the merchant profile password, right-aligned with spaces to six characters.<br><br>**Review:** ❌ confirmed - The Totals Request has no Password although Element 65 (p.396) requires it for a totals request.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.396 (13-56)**, 13.2 Element 65 Password: "Password required for totals request or electronic mail request. This is matched against the password defined in the merchant's profile at BUYPASS. If entry is less than six characters long, right-align the entry using spaces." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=396>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.77 (9-13)**, 9.3 Host Totals: "When requesting host totals, the device displays a prompt for entering a password and date. The password must match the data in the BUYPASS merchant profile that is obtained via a Table Load." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=77>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.235 (12-18)**, 12.6 Totals Data Segment: "7 65 Password 6 C Identifies the end-of-day function's password." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=235>)

</td>
<td align="left" valign="top">

**Worked example - TC-018121** (BR63_TS1_TC19) · Positive · running_total<br>**Name:** *BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request; step 2 reversal (Transaction Type 8, entry mode 90) → Financial Transaction Request; step 3 totals (Transaction Type None, entry mode None) → Totals Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-018121.step1.purchase.json](<../../../Full-run-11_Dec/wex_iso_fleet/test_data/TD-TC-018121.step1.purchase.json>))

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
      "AccountNumber": "834596897231322470003004",
      "CardDiscretionaryBlockData": "113760689545270853707427414952657119171164640147540",
      "EncryptedPINBlockData": "BEBC8520A53EF9A1BE47B0336851E39A3654",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "181211",
      "ApprovalNumber": "W302DC",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "8917714731",
      "JobNumber": "0016211500",
      "DriverIdentificationNumber": "8777133626",
      "FleetEmployeeNumber": "0396059447",
      "License": "8104275360",
      "JobID": "533775106864",
      "Department": "198428948568",
      "CustomerData": "535008622979",
      "UserID": "988666919407",
      "VehicleID": "45368393",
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

<br>**Step 2 - reversal - Financial Transaction Request** ([TD-TC-018121.step2.reversal.json](<../../../Full-run-11_Dec/wex_iso_fleet/test_data/TD-TC-018121.step2.reversal.json>))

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
      "AccountNumber": "834596897231322470003004",
      "CardDiscretionaryBlockData": "113760689545270853707427414952657119171164640147540",
      "EncryptedPINBlockData": "1AE247526EECEBB712735EEE2F023A1579EE",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "181211",
      "ApprovalNumber": "WCFWG1",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "5764487600",
      "JobNumber": "4464551302",
      "DriverIdentificationNumber": "1846986491",
      "FleetEmployeeNumber": "0673453717",
      "License": "6622478042",
      "JobID": "081516494412",
      "Department": "974546932060",
      "CustomerData": "458930652608",
      "UserID": "761805015984",
      "VehicleID": "54120135",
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

<br>**Step 3 - totals - Totals Request** ([TD-TC-018121.step3.totals.json](<../../../Full-run-11_Dec/wex_iso_fleet/test_data/TD-TC-018121.step3.totals.json>))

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
      "HardwareVersion": "62AE1IOX",
      "SoftwareVersion": "4IO1CKDL",
      "FirmwareVersion": "V9VDLEBB",
      "SequenceNumber": "181212",
      "CurrencyCode": "840",
      "GrandTotal": "00000000"
    }
  }
}
```

**What is wrong:** Step 3 **Totals Data Segment → Password**<br>• **Actual** = `(empty)` ❌<br>• **Expected** = merchant password: up to 6 digits, right-aligned with spaces to 6 ✅<br>• **Note**: Password is required for a Totals Request<br><br>**Check by hand:** [TD-TC-018121.step3.totals.json](<../../../Full-run-11_Dec/wex_iso_fleet/test_data/TD-TC-018121.step3.totals.json>) → `/Totals Request/Totals Data Segment/Password` → [PDF p.396](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=396>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 20 occurrences of D-TOT-010 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Totals Request/Totals Data Segment/Password</code></td><td><code>(empty)</code></td><td>merchant password: up to 6 digits, right-aligned with spaces to 6</td><td>20</td><td>TC-018121 (step 3), TC-018122 (step 2), TC-018158 (step 3), TC-018159 (step 2), TC-018191 (step 3), TC-018192 (step 2), TC-018223 (step 3), TC-018224 (step 2), TC-018238 (step 3), TC-018239 (step 2), TC-018250 (step 3), TC-018251 (step 2), TC-018261 (step 3), TC-018262 (step 2), TC-018273 (step 3), TC-018274 (step 2), TC-018281 (step 2), TC-018288 (step 2), TC-018294 (step 2), TC-018300 (step 2)</td></tr></tbody></table>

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

**8 test cases · 8 test data files** (8 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 8 · `needs_client_input` 8 · `requires_review` 8<br>**Example:** **TC-018119**<br>**Test case IDs:** TC-018119..TC-018120, TC-018156..TC-018157, TC-018189..TC-018190, TC-018221..TC-018222<br>

<details><summary>All 8 test cases (ID - name)</summary>

• **TC-018119** (BR63_TS1_TC17) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-018120 (BR63_TS1_TC18) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-018156 (BR63_TS2_TC14) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-018157 (BR63_TS2_TC15) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-018189 (BR63_TS3_TC15) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-018190 (BR63_TS3_TC16) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-018221 (BR63_TS4_TC15) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-018222 (BR63_TS4_TC16) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 102 Product Code data)<br>`D-PRD-008` · High

</td>
<td align="left" valign="top">

**The Product Amounts in the Product Code Data Segment, with negative codes subtracted, add up to the sum of Fuel Purchase Amount, Nonfuel Amount, Tax Amount and Cash Amount in the Standard Message Data Segment.**<br><br>**Why this is a defect:** ATL105 2026-5 requires the total of product amounts in the segment to equal the total of the fuel, nonfuel, tax and cash amounts in the Standard Message Data Segment.<br><br>**Effect:** The request contradicts itself, so the host can reject it and the transaction amount under test is not the one described by the product data.<br><br>**Fix:** Align the product lines with the Standard Message amounts so that both totals are equal.<br><br>**Review:** ❌ confirmed - On follow-up steps the DEV fills Nonfuel Amount and the single Product Amount from the same response value (runtime link, provisional) but keeps Fuel Purchase, Tax and Cash Amount at the literal value 1, so the product total is 3 short of the Segment 100 total whatever the response value is (p.229).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.229 (12-12)**, 12.3 Product Code Data Segment: "The total of product amounts in the segment must equal the total of the amounts [Element No. 41 (Fuel Purchase Amount), Element No. 58 (Nonfuel Amount), Element No. 99 (Tax Amount) and Element No. 17 (Cash Amount)] in the Standard Message Data Segment (Data Segment No. 100)." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=229>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.230 (12-13)**, 12.3 Product Code Data Segment: "5 77 Product Code 3 R Identifies the type of product sold or applicable discounts and/or coupons (negative Product Codes)." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=230>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.543 (F-21)**, Appendix F. Valid Payment Systems Product Codes: "Negative Codes (Code Nos. 900-949)" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=543>)

</td>
<td align="left" valign="top">

**Worked example - TC-018119** (BR63_TS1_TC17) · Positive · valid_flow<br>**Name:** *BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request; step 2 void (Transaction Type 8, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-018119.step1.purchase.json](<../../../Full-run-11_Dec/wex_iso_fleet/test_data/TD-TC-018119.step1.purchase.json>))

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
      "AccountNumber": "497444638781478325702915",
      "CardDiscretionaryBlockData": "581139783289894563236885667364045604529919013329921",
      "EncryptedPINBlockData": "BA0D0112EBBB2BA07E342320F4701F71C446",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "181191",
      "ApprovalNumber": "C5NEBN",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "1863015838",
      "JobNumber": "9962509111",
      "DriverIdentificationNumber": "8028187171",
      "FleetEmployeeNumber": "6756706464",
      "License": "0416192135",
      "JobID": "925447255490",
      "Department": "590354883087",
      "CustomerData": "019026673440",
      "UserID": "748775281724",
      "VehicleID": "46633193",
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

<br>**Step 2 - void - Financial Transaction Request** ([TD-TC-018119.step2.void.json](<../../../Full-run-11_Dec/wex_iso_fleet/test_data/TD-TC-018119.step2.void.json>))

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
      "AccountNumber": "497444638781478325702915",
      "CardDiscretionaryBlockData": "581139783289894563236885667364045604529919013329921",
      "EncryptedPINBlockData": "8D85F505DA5FBB0555E0B434B30218BB9693",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "750",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "181191",
      "ApprovalNumber": "A0DMG8",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "2633364580",
      "JobNumber": "6593508871",
      "DriverIdentificationNumber": "2340778534",
      "FleetEmployeeNumber": "1153203798",
      "License": "3884182191",
      "JobID": "121854070568",
      "Department": "900624062544",
      "CustomerData": "400620738432",
      "UserID": "887727547888",
      "VehicleID": "33007536",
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

**What is wrong:** Step 2 **Product Code Data Segment → ProductAmount**<br>• **Actual** = `750` ❌<br>• **Expected** = 753 ✅<br>• **Note**: sum of product amounts 750 vs Segment 100 FuelPurchaseAmount=1 + NonfuelAmount=750 + TaxAmount=1 + CashAmount=1 = 753; the runtime-linked amounts are filled from the same response value on both sides and cancel out, so the request is off by -3 whatever that value is<br><br>**Check by hand:** [TD-TC-018119.step2.void.json](<../../../Full-run-11_Dec/wex_iso_fleet/test_data/TD-TC-018119.step2.void.json>) → `/Financial Transaction Request/Product Code Data Segment/ProductAmount` → [PDF p.229](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=229>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 8 occurrences of D-PRD-008 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Product Code Data Segment/ProductAmount</code></td><td><code>750</code></td><td>753</td><td>8</td><td>TC-018119 (step 2), TC-018120 (step 2), TC-018156 (step 2), TC-018157 (step 2), TC-018189 (step 2), TC-018190 (step 2), TC-018221 (step 2), TC-018222 (step 2)</td></tr></tbody></table>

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

**4 test cases · 4 test data files** (4 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 4 · `needs_client_input` 4 · `requires_review` 4<br>**Example:** **TC-018128**<br>**Test case IDs:** TC-018128, TC-018165, TC-018198, TC-018230<br>

<details><summary>All 4 test cases (ID - name)</summary>

• **TC-018128** (BR63_TS1_TC22) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-018165 (BR63_TS2_TC20) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-018198 (BR63_TS3_TC21) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-018230 (BR63_TS4_TC21) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-002` · High

</td>
<td align="left" valign="top">

**Each repetition's Variable Information Length must be exactly three digits equal to the number of characters of the Variable Information that follows it (for example 003 for a 3-character value).**<br><br>**Why this is a defect:** 2026-5 defines Element 112 as a fixed 3-byte field identifying the length of Variable Information (Element 113), and Segment 111 has no Field Separators between elements or repetitions, so the host finds each table's end only through this length.<br><br>**Effect:** A wrong or non-numeric length makes the host read too many or too few characters, so this table and every following table are misparsed and the request is rejected or processed with corrupted data.<br><br>**Fix:** Set Variable Information Length to the zero-padded character count of the Variable Information in the same repetition; never leave a placeholder there, because the length follows from the data. Then recompute the Segment Length.<br><br>**Review:** ❌ confirmed - Variable Information Length differs from the length of its own Variable Information (e.g. 002 for 4 characters).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.425 (13-85)**, 13.2 Element 112 Variable Information Length: "Identifies the length of Variable Information (Element No. 113) in the Variable Information Data Segment." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=425>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.425 (13-85)**, 13.2 Element 112 Variable Information Length: "Fixed length of 3 bytes" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=425>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.246 (12-29)**, 12.10 Variable Information Data Segment: "There is a Field Separator between Field Nos. 1 and 2 and between Field No. 2 and Variable Information Section.  Field Separators are not between the elements in Variable Information Section.  Field Separators are not between repetitions of Variable Information Section.  A Field Separator follows the final Variable Information Section." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=246>)

</td>
<td align="left" valign="top">

**Worked example - TC-018128** (BR63_TS1_TC22) · Positive · response_check<br>**Name:** *BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-018128.json](<../../../Full-run-11_Dec/wex_iso_fleet/test_data/TD-TC-018128.json>))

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
      "AccountNumber": "679101132394704659295324",
      "CardDiscretionaryBlockData": "588317774410399711543644424317745002120542147220495",
      "EncryptedPINBlockData": "E06788BE951366228291CAA3E1531892E211",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "181281",
      "ApprovalNumber": "COCDT7",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "9790208956",
      "JobNumber": "5535280612",
      "DriverIdentificationNumber": "0880298143",
      "FleetEmployeeNumber": "0119572592",
      "License": "2674258151",
      "JobID": "791293618161",
      "Department": "214291860591",
      "CustomerData": "295488155361",
      "UserID": "946588857993",
      "VehicleID": "34019425",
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
          "VariableInformation": "3875"
        }
      ]
    }
  }
}
```

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformationLength**<br>• **Actual** = `002` ❌<br>• **Expected** = 004 ✅<br>• **Corrected value** = `004`<br>• **Note**: Table 004: Variable Information has 4 character(s)<br><br>**Check by hand:** [TD-TC-018128.json](<../../../Full-run-11_Dec/wex_iso_fleet/test_data/TD-TC-018128.json>) → `/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformationLength` → [PDF p.425](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=425>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 4 occurrences of D-VI-002 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformationLength</code></td><td><code>002</code></td><td>004</td><td>4</td><td>TC-018128, TC-018165, TC-018198, TC-018230</td></tr></tbody></table>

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

**1 test cases · 1 test data files** (1 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 1 · `needs_client_input` 1 · `requires_review` 1<br>**Example:** **TC-018219**<br>**Test case IDs:** TC-018219<br>

<details><summary>All 1 test cases (ID - name)</summary>

• **TC-018219** (BR63_TS4_TC13) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Message structure / Segment Length)<br>`D-MSG-008` · High

</td>
<td align="left" valign="top">

**Field 1 of Data Segment No. 123 is the required Segment Type with the fixed value 123.**<br><br>**Why this is a defect:** 2026-5 defines Segment Type as required (R) with the fixed value 123 for the NFC Payment Tokenization Data Segment; an empty Segment Type does not identify the segment.<br><br>**Effect:** The host cannot recognise the segment, so the tokenization data is ignored or the request is rejected as malformed.<br><br>**Fix:** Set Segment Type to 123 and recompute the Segment Length.<br><br>**Review:** ❌ confirmed - The NFC Payment Tokenization Data Segment is sent with an empty Segment Type; p.267 defines Segment Type as required with the fixed value 123.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.267 (12-50)**, 12.19 NFC Payment Tokenization Data Segment: "This section describes Data Segment No. 123, NFC Payment Tokenization Data Segment" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.267 (12-50)**, 12.19 NFC Payment Tokenization Data Segment: "Identifies the type of data segment being formatted." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.267 (12-50)**, 12.19 NFC Payment Tokenization Data Segment: "Fixed value:  123" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)

</td>
<td align="left" valign="top">

**Worked example - TC-018219** (BR63_TS4_TC13) · Positive · decision_table<br>**Name:** *BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)*<br>**Test case design:** PURCHASE / CONTACTLESS_MOBILE; step 1 purchase (Transaction Type 0, entry mode 82) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-018219.json](<../../../Full-run-11_Dec/wex_iso_fleet/test_data/TD-TC-018219.json>))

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
      "AccountNumber": "253348615856925183589405",
      "CardDiscretionaryBlockData": "424806300152196331409003074074552760510405987697680",
      "EncryptedPINBlockData": "B71439AC5D92541AFDB2D02B428877324EC1",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "182191",
      "ApprovalNumber": "VRBHEP",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "2452824469",
      "JobNumber": "5715219677",
      "DriverIdentificationNumber": "4500482794",
      "FleetEmployeeNumber": "9781976566",
      "License": "2227343441",
      "JobID": "784303355921",
      "Department": "189964382998",
      "CustomerData": "858107761072",
      "UserID": "569676388016",
      "VehicleID": "39243549",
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
      "TokenPANSuffix": "4588",
      "CryptogramTokenData": "",
      "SafeKeyData": "",
      "SafeKeyResponse": "",
      "TAVVCryptogram": "",
      "TAVVResultCode": ""
    }
  }
}
```

**What is wrong:** Step 1 **NFC Payment Tokenization Data Segment → SegmentType**<br>• **Actual** = `(empty)` ❌<br>• **Expected** = 123 ✅<br>• **Corrected value** = `123`<br>• **Note**: NFC Payment Tokenization Data Segment (Data Segment No. 123)<br><br>**Check by hand:** [TD-TC-018219.json](<../../../Full-run-11_Dec/wex_iso_fleet/test_data/TD-TC-018219.json>) → `/Financial Transaction Request/NFC Payment Tokenization Data Segment/SegmentType` → [PDF p.267](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 1 occurrences of D-MSG-008 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/NFC Payment Tokenization Data Segment/SegmentType</code></td><td><code>(empty)</code></td><td>123</td><td>1</td><td>TC-018219</td></tr></tbody></table>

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

**8 test cases · 0 test data files** (8 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 8 · `needs_client_input` 8 · `requires_review` 8<br>**Example:** **TC-018279**<br>**Test case IDs:** TC-018279..TC-018280, TC-018286..TC-018287, TC-018292..TC-018293, TC-018298..TC-018299<br>

<details><summary>All 8 test cases (ID - name)</summary>

• **TC-018279** (BR63_TS9_TC5) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved<br>• TC-018280 (BR63_TS9_TC6) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved<br>• TC-018286 (BR63_TS10_TC3) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved (support to confirm)<br>• TC-018287 (BR63_TS10_TC4) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved (support to confirm)<br>• TC-018292 (BR63_TS11_TC3) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved (support to confirm)<br>• TC-018293 (BR63_TS11_TC4) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved (support to confirm)<br>• TC-018298 (BR63_TS12_TC3) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved (support to confirm)<br>• TC-018299 (BR63_TS12_TC4) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test design defect**<br>(Follow-on / lifecycle step)<br>`D-LIF-013` · High

</td>
<td align="left" valign="top">

**A Cancellation (S) and a preauthorized completion must follow an Authorization Only (3, 5 or B); a purchase reversal or void (8) a purchase or completion; a mail/phone reversal (C) a mail/phone purchase; a void of merchandise return (U) a merchandise return.**<br><br>**Why this is a defect:** ATL105 2026-5 Appendix G and the Authorization Only Reversal rules define which original each follow-up type cancels, reverses or completes.<br><br>**Effect:** The host cannot apply the follow-up to the original, so the flow is not a valid lifecycle.<br><br>**Fix:** Use the follow-up transaction type that matches the original (S for authorizations, 8 for purchases, C for mail/phone purchases, U for returns).<br><br>**Review:** ❌ confirmed - A follow-up references an original of the wrong type (e.g. Purchase Reversal 8 after a Merchandise Return 7, whose void is type U per Appendix G).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.546 (G-2)**, Appendix G Valid Transaction Type Codes: "Cancels a stored value card, credit Authorization Only transaction, and debit Authorization Only transaction." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=546>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.409 (13-69)**, 13.2 Element 86 Sequence Number: "The Authorization Only Reversal transaction enables a merchant to reverse the following credit card transactions within required timeframes: POS Authorization Only [Transaction Type code “3”]); POS Mail/Phone Authorization Only [Transaction Type code “B”]); and CAT Authorization Only [Transaction Type code “5”])." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=409>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.409 (13-69)**, 13.2 Element 86 Sequence Number: "In the case of a preauthorized transaction, the Sequence Number in the Purchase/Capture is the same Sequence Number as in the transaction’s Authorization Only request." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=409>)

</td>
<td align="left" valign="top">

**Worked example - TC-018279** (BR63_TS9_TC5) · Positive · valid_flow<br>**Name:** *BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved*<br>**Test case design:** RETURN / MAGSTRIPE; step 1 return (Transaction Type 7, entry mode 90) → Financial Transaction Request; step 2 reversal (Transaction Type 8, entry mode 90) → Financial Transaction Request<br>**Test case record (test_cases.jsonl → /tx_legs/1):**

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

<br>**Step 1 - return - Financial Transaction Request** ([TD-TC-018279.step1.return.json](<../../../Full-run-11_Dec/wex_iso_fleet/test_data/TD-TC-018279.step1.return.json>))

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
      "AccountNumber": "060190007749164583997972",
      "CardDiscretionaryBlockData": "102658695426525753074526417140582602986133881082613",
      "EncryptedPINBlockData": "BF4DAA2DEEF81BAD2C9C225E3F72176A243C",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "182791",
      "ApprovalNumber": "GBRMYK",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "9828407420",
      "JobNumber": "1401979091",
      "DriverIdentificationNumber": "2557740234",
      "FleetEmployeeNumber": "7567527951",
      "License": "7458694581",
      "JobID": "033088658045",
      "Department": "684846888618",
      "CustomerData": "782075213904",
      "UserID": "801915480438",
      "VehicleID": "91830794",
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

<br>**Step 2 - reversal - Financial Transaction Request** ([TD-TC-018279.step2.reversal.json](<../../../Full-run-11_Dec/wex_iso_fleet/test_data/TD-TC-018279.step2.reversal.json>))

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
      "AccountNumber": "060190007749164583997972",
      "CardDiscretionaryBlockData": "102658695426525753074526417140582602986133881082613",
      "EncryptedPINBlockData": "4932B231E334B2E5AC97651F6BBA18960D52",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "182791",
      "ApprovalNumber": "XDV6DA",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "4808218932",
      "JobNumber": "2375954603",
      "DriverIdentificationNumber": "1383988430",
      "FleetEmployeeNumber": "2092600899",
      "License": "8570277897",
      "JobID": "612937395964",
      "Department": "921623148778",
      "CustomerData": "501482362563",
      "UserID": "730203649696",
      "VehicleID": "27811325",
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

**What is wrong:** `/tx_legs/1/code`<br>• **Actual** = `reversal/void 8 (Purchase reversal) at step 2 follows step 1 7 (Merchandise return)` ❌<br>• **Expected** = reversal/void of a Purchase/Capture (0, 4 or 6) or a preauthorized completion ✅<br>• **Note**: follow-up type does not match its original<br><br>**Check by hand:** [test_cases.jsonl](<../../../Full-run-11_Dec/wex_iso_fleet/test_cases/test_cases.jsonl>) → `/tx_legs/1/code` → [PDF p.546](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=546>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 8 occurrences of D-LIF-013 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/tx_legs/1/code</code></td><td><code>reversal/void 8 (Purchase reversal) at step 2 follows step 1 7 (Merchandise return)</code></td><td>reversal/void of a Purchase/Capture (0, 4 or 6) or a preauthorized completion</td><td>8</td><td>TC-018279 (step 2), TC-018280 (step 2), TC-018286 (step 2), TC-018287 (step 2), TC-018292 (step 2), TC-018293 (step 2), TC-018298 (step 2), TC-018299 (step 2)</td></tr></tbody></table>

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

**157 test cases · 202 test data files** (142 positive / 15 negative)<br>**DEV status of these test cases:** `pending_sme` 157 · `needs_client_input` 157 · `requires_review` 157<br>**Example:** **TC-018094**<br>**Test case IDs:** TC-018094..TC-018095, TC-018097..TC-018100, TC-018102..TC-018103, TC-018109..TC-018113, TC-018116..TC-018122, TC-018126, TC-018128..TC-018136, TC-018138..TC-018141, TC-018143..TC-018144, TC-018149..TC-018152, TC-018155..TC-018159, TC-018162..TC-018163, TC-018165..TC-018167, TC-018169..TC-018172, TC-018174..TC-018175, TC-018181..TC-018184, TC-018187..TC-018192, TC-018195..TC-018196, TC-018198..TC-018200, TC-018202..TC-018205, TC-018207..TC-018208, TC-018213..TC-018216, TC-018219..TC-018224, TC-018227..TC-018228, TC-018230..TC-018239, TC-018241, TC-018243..TC-018262, TC-018264..TC-018281, TC-018283..TC-018301<br>

<details><summary>All 157 test cases (ID - name)</summary>

• **TC-018094** (BR63_TS1_TC1) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)<br>• TC-018095 (BR63_TS1_TC2) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 083]<br>• TC-018097 (BR63_TS1_TC3) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved<br>• TC-018098 (BR63_TS1_TC4) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved<br>• TC-018099 (BR63_TS1_TC5) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-018100 (BR63_TS1_TC6) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Customer Name → approved<br>• TC-018102 (BR63_TS1_TC7) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-018103 (BR63_TS1_TC8) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Cardholder Language → approved<br>• TC-018109 (BR63_TS1_TC9) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (US / Canada terminal with the table sent (not validated)) → approved (to confirm)<br>• TC-018110 (BR63_TS1_TC10) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm)<br>• TC-018111 (BR63_TS1_TC11) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved<br>• TC-018112 (BR63_TS1_TC12) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = online_pin → approved<br>• TC-018113 (BR63_TS1_TC13) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fleet Data Segment sent → approved (to confirm)<br>• TC-018116 (BR63_TS1_TC14) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 with the table sent) → approved<br>• TC-018117 (BR63_TS1_TC15) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 without the table) → declined (to confirm)<br>• TC-018118 (BR63_TS1_TC16) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-018119 (BR63_TS1_TC17) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-018120 (BR63_TS1_TC18) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-018121 (BR63_TS1_TC19) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-018122 (BR63_TS1_TC20) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-018126 (BR63_TS1_TC21) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-018128 (BR63_TS1_TC22) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-018129 (BR63_TS1_TC23) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-018130 (BR63_TS1_TC24) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-018131 (BR63_TS1_TC25) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Time-out Reversal (support to confirm) → outcome awaits SME<br>• TC-018132 (BR63_TS1_TC26) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → outcome awaits SME<br>• TC-018133 (BR63_TS1_TC27) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Balance Inquiry (support to confirm) → outcome awaits SME<br>• TC-018134 (BR63_TS1_TC28) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME<br>• TC-018135 (BR63_TS2_TC1) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-018136 (BR63_TS2_TC2) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 083] (support to confirm)<br>• TC-018138 (BR63_TS2_TC3) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-018139 (BR63_TS2_TC4) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-018140 (BR63_TS2_TC5) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-018141 (BR63_TS2_TC6) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-018143 (BR63_TS2_TC7) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-018144 (BR63_TS2_TC8) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-018149 (BR63_TS2_TC9) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-018150 (BR63_TS2_TC10) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-018151 (BR63_TS2_TC11) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-018152 (BR63_TS2_TC12) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fleet Data Segment sent → approved (to confirm) (support to confirm)<br>• TC-018155 (BR63_TS2_TC13) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-018156 (BR63_TS2_TC14) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-018157 (BR63_TS2_TC15) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-018158 (BR63_TS2_TC16) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-018159 (BR63_TS2_TC17) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-018162 (BR63_TS2_TC18) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-018163 (BR63_TS2_TC19) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-018165 (BR63_TS2_TC20) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-018166 (BR63_TS3_TC1) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-018167 (BR63_TS3_TC2) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) [Card Type 083] (support to confirm)<br>• TC-018169 (BR63_TS3_TC3) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-018170 (BR63_TS3_TC4) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-018171 (BR63_TS3_TC5) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-018172 (BR63_TS3_TC6) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-018174 (BR63_TS3_TC7) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-018175 (BR63_TS3_TC8) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-018181 (BR63_TS3_TC9) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-018182 (BR63_TS3_TC10) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-018183 (BR63_TS3_TC11) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-018184 (BR63_TS3_TC12) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Fleet Data Segment sent → approved (to confirm) (support to confirm)<br>• TC-018187 (BR63_TS3_TC13) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with track = 1 → approved (support to confirm)<br>• TC-018188 (BR63_TS3_TC14) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-018189 (BR63_TS3_TC15) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-018190 (BR63_TS3_TC16) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-018191 (BR63_TS3_TC17) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-018192 (BR63_TS3_TC18) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-018195 (BR63_TS3_TC19) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-018196 (BR63_TS3_TC20) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-018198 (BR63_TS3_TC21) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-018199 (BR63_TS4_TC1) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-018200 (BR63_TS4_TC2) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) [Card Type 083] (support to confirm)<br>• TC-018202 (BR63_TS4_TC3) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-018203 (BR63_TS4_TC4) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-018204 (BR63_TS4_TC5) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-018205 (BR63_TS4_TC6) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-018207 (BR63_TS4_TC7) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-018208 (BR63_TS4_TC8) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-018213 (BR63_TS4_TC9) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-018214 (BR63_TS4_TC10) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-018215 (BR63_TS4_TC11) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-018216 (BR63_TS4_TC12) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fleet Data Segment sent → approved (to confirm) (support to confirm)<br>• TC-018219 (BR63_TS4_TC13) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)<br>• TC-018220 (BR63_TS4_TC14) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-018221 (BR63_TS4_TC15) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-018222 (BR63_TS4_TC16) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-018223 (BR63_TS4_TC17) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-018224 (BR63_TS4_TC18) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-018227 (BR63_TS4_TC19) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-018228 (BR63_TS4_TC20) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-018230 (BR63_TS4_TC21) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-018231 (BR63_TS5_TC1) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm)<br>• TC-018232 (BR63_TS5_TC2) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm) [Card Type 083]<br>• TC-018233 (BR63_TS5_TC3) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only with Fleet Data Segment sent → approved (to confirm)<br>• TC-018234 (BR63_TS5_TC4) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved<br>• TC-018235 (BR63_TS5_TC5) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-018236 (BR63_TS5_TC6) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm)<br>• TC-018237 (BR63_TS5_TC7) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm)<br>• TC-018238 (BR63_TS5_TC8) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-018239 (BR63_TS5_TC9) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-018241 (BR63_TS5_TC10) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-018243 (BR63_TS6_TC2) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) (support to confirm)<br>• TC-018244 (BR63_TS6_TC3) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) [Card Type 083] (support to confirm)<br>• TC-018245 (BR63_TS6_TC4) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Fleet Data Segment sent → approved (to confirm) (support to confirm)<br>• TC-018246 (BR63_TS6_TC5) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-018247 (BR63_TS6_TC6) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-018248 (BR63_TS6_TC7) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-018249 (BR63_TS6_TC8) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-018250 (BR63_TS6_TC9) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-018251 (BR63_TS6_TC10) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-018252 (BR63_TS6_TC11) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-018253 (BR63_TS6_TC12) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-018254 (BR63_TS7_TC1) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Authorization Only → approved (to confirm) (support to confirm)<br>• TC-018255 (BR63_TS7_TC2) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Authorization Only → approved (to confirm) [Card Type 083] (support to confirm)<br>• TC-018256 (BR63_TS7_TC3) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Authorization Only with Fleet Data Segment sent → approved (to confirm) (support to confirm)<br>• TC-018257 (BR63_TS7_TC4) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-018258 (BR63_TS7_TC5) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-018259 (BR63_TS7_TC6) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-018260 (BR63_TS7_TC7) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-018261 (BR63_TS7_TC8) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-018262 (BR63_TS7_TC9) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-018264 (BR63_TS7_TC10) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-018265 (BR63_TS7_TC11) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-018266 (BR63_TS8_TC1) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (to confirm) (support to confirm)<br>• TC-018267 (BR63_TS8_TC2) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (to confirm) [Card Type 083] (support to confirm)<br>• TC-018268 (BR63_TS8_TC3) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Fleet Data Segment sent → approved (to confirm) (support to confirm)<br>• TC-018269 (BR63_TS8_TC4) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-018270 (BR63_TS8_TC5) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-018271 (BR63_TS8_TC6) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-018272 (BR63_TS8_TC7) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-018273 (BR63_TS8_TC8) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-018274 (BR63_TS8_TC9) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-018275 (BR63_TS8_TC10) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-018276 (BR63_TS8_TC11) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-018277 (BR63_TS9_TC3) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm)<br>• TC-018278 (BR63_TS9_TC4) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 083]<br>• TC-018279 (BR63_TS9_TC5) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved<br>• TC-018280 (BR63_TS9_TC6) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved<br>• TC-018281 (BR63_TS9_TC7) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-018283 (BR63_TS9_TC8) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return (not supported for this card) → declined (to confirm)<br>• TC-018284 (BR63_TS10_TC1) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-018285 (BR63_TS10_TC2) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 083] (support to confirm)<br>• TC-018286 (BR63_TS10_TC3) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved (support to confirm)<br>• TC-018287 (BR63_TS10_TC4) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved (support to confirm)<br>• TC-018288 (BR63_TS10_TC5) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-018289 (BR63_TS10_TC6) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-018290 (BR63_TS11_TC1) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-018291 (BR63_TS11_TC2) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return → approved (to confirm) [Card Type 083] (support to confirm)<br>• TC-018292 (BR63_TS11_TC3) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved (support to confirm)<br>• TC-018293 (BR63_TS11_TC4) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved (support to confirm)<br>• TC-018294 (BR63_TS11_TC5) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-018295 (BR63_TS11_TC6) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-018296 (BR63_TS12_TC1) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-018297 (BR63_TS12_TC2) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) [Card Type 083] (support to confirm)<br>• TC-018298 (BR63_TS12_TC3) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved (support to confirm)<br>• TC-018299 (BR63_TS12_TC4) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved (support to confirm)<br>• TC-018300 (BR63_TS12_TC5) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-018301 (BR63_TS12_TC6) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 102 Product Code data)<br>`D-PRD-009` · Medium

</td>
<td align="left" valign="top">

**Without discount, coupon or other negative product codes, the Product Amounts of the fuel product codes add up to the Fuel Purchase Amount in the Standard Message Data Segment.**<br><br>**Why this is a defect:** ATL105 2026-5 defines Fuel Purchase Amount as the total dollar amount of all fuel sold in the transaction and derives it from the sum of fuel products in Product Amount; Appendix F identifies the fuel codes.<br><br>**Effect:** The two segments disagree about how much fuel was sold, so fuel and nonfuel processing cannot be verified and the product data does not describe the transaction.<br><br>**Fix:** Make the product lines mirror the Standard Message amounts (fuel codes for the fuel amount, other codes for the other amounts) or correct the Fuel Purchase Amount.<br><br>**Review:** ❌ confirmed - The fuel product line carries the whole sale while Segment 100 Fuel Purchase Amount is a token value (Element 41, p.385).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.385 (13-45)**, 13.2 Element 41 Fuel Purchase Amount: "Identifies the total dollar amount of all fuel sold for this transaction." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=385>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.385 (13-45)**, 13.2 Element 41 Fuel Purchase Amount: "For a transaction involving only a fuel purchase and discounts and/or coupons, this amount is the net amount derived by subtracting the discount and/or coupon amount from the sum of fuel products in Product Amount (No. 76)." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=385>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.523 (F-1)**, Appendix F. Valid Payment Systems Product Codes: "Motor fuel codes (Code Nos. 001-099) Automotive product/service codes (Code Nos. 100-149) Aviation fuel codes (Code Nos. 150-174) Aviation product/service codes (Code Nos. 175-224) Marine fuel codes (Code Nos. 225-249) Marine product/service codes (Code Nos. 250-299) Other fuel codes (Code Nos. 300-399)" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=523>)

</td>
<td align="left" valign="top">

**Worked example - TC-018094** (BR63_TS1_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-018094.json](<../../../Full-run-11_Dec/wex_iso_fleet/test_data/TD-TC-018094.json>))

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
      "AccountNumber": "679101132394704659295324",
      "CardDiscretionaryBlockData": "588317774410399711543644424317745002120542147220495",
      "EncryptedPINBlockData": "E06788BE951366228291CAA3E1531892E211",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "180941",
      "ApprovalNumber": "COCDT7",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "9790208956",
      "JobNumber": "5535280612",
      "DriverIdentificationNumber": "0880298143",
      "FleetEmployeeNumber": "0119572592",
      "License": "2674258151",
      "JobID": "791293618161",
      "Department": "214291860591",
      "CustomerData": "295488155361",
      "UserID": "946588857993",
      "VehicleID": "34019425",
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

**What is wrong:** Step 1 **Product Code Data Segment → ProductAmount**<br>• **Actual** = `1503` ❌<br>• **Expected** = 1 ✅<br>• **Note**: fuel product codes 001 total 1503; Segment 100 Fuel Purchase Amount 1; Segment 100 total 1503<br><br>**Check by hand:** [TD-TC-018094.json](<../../../Full-run-11_Dec/wex_iso_fleet/test_data/TD-TC-018094.json>) → `/Financial Transaction Request/Product Code Data Segment/ProductAmount` → [PDF p.385](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=385>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 202 occurrences of D-PRD-009 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Product Code Data Segment/ProductAmount</code></td><td><code>1503</code></td><td>1</td><td>194</td><td>TC-018094, TC-018095, TC-018097, TC-018098, TC-018099, TC-018100, TC-018102, TC-018103, TC-018109, TC-018110, TC-018111, TC-018112, TC-018113, TC-018116, TC-018117, TC-018118, TC-018118 (step 2), TC-018119, TC-018120, TC-018121, TC-018121 (step 2), TC-018122, TC-018126, TC-018128, TC-018129, TC-018130, TC-018131, TC-018132, TC-018133, TC-018134, TC-018135, TC-018136, TC-018138, TC-018139, TC-018140, TC-018141, TC-018143, TC-018144, TC-018149, TC-018150, TC-018151, TC-018152, TC-018155, TC-018155 (step 2), TC-018156, TC-018157, TC-018158, TC-018158 (step 2), TC-018159, TC-018162, TC-018163, TC-018165, TC-018166, TC-018167, TC-018169, TC-018170, TC-018171, TC-018172, TC-018174, TC-018175, TC-018181, TC-018182, TC-018183, TC-018184, TC-018187, TC-018188, TC-018188 (step 2), TC-018189, TC-018190, TC-018191, TC-018191 (step 2), TC-018192, TC-018195, TC-018196, TC-018198, TC-018199, TC-018200, TC-018202, TC-018203, TC-018204, TC-018205, TC-018207, TC-018208, TC-018213, TC-018214, TC-018215, TC-018216, TC-018219, TC-018220, TC-018220 (step 2), TC-018221, TC-018222, TC-018223, TC-018223 (step 2), TC-018224, TC-018227, TC-018228, TC-018230, TC-018231, TC-018232, TC-018233, TC-018234, TC-018234 (step 2), TC-018235, TC-018235 (step 2), TC-018235 (step 3), TC-018236, TC-018237, TC-018238, TC-018238 (step 2), TC-018239, TC-018241, TC-018241 (step 2), TC-018243, TC-018244, TC-018245, TC-018246, TC-018246 (step 2), TC-018247, TC-018247 (step 2), TC-018247 (step 3), TC-018248, TC-018249, TC-018250, TC-018250 (step 2), TC-018251, TC-018252, TC-018252 (step 2), TC-018253, TC-018254, TC-018255, TC-018256, TC-018257, TC-018257 (step 2), TC-018258, TC-018258 (step 2), TC-018258 (step 3), TC-018259, TC-018260, TC-018261, TC-018261 (step 2), TC-018262, TC-018264, TC-018264 (step 2), TC-018265, TC-018266, TC-018267, TC-018268, TC-018269, TC-018269 (step 2), TC-018270, TC-018270 (step 2), TC-018270 (step 3), TC-018271, TC-018272, TC-018273, TC-018273 (step 2), TC-018274, TC-018275, TC-018275 (step 2), TC-018276, TC-018277, TC-018278, TC-018279, TC-018279 (step 2), TC-018280, TC-018280 (step 2), TC-018281, TC-018283, TC-018283 (step 2), TC-018284, TC-018285, TC-018286, TC-018286 (step 2), TC-018287, TC-018287 (step 2), TC-018288, TC-018289, TC-018290, TC-018291, TC-018292, TC-018292 (step 2), TC-018293, TC-018293 (step 2), TC-018294, TC-018295, TC-018296, TC-018297, TC-018298, TC-018298 (step 2), TC-018299, TC-018299 (step 2), TC-018300, TC-018301</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Product Code Data Segment/ProductAmount</code></td><td><code>1803</code></td><td>1</td><td>4</td><td>TC-018236 (step 2), TC-018248 (step 2), TC-018259 (step 2), TC-018271 (step 2)</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Product Code Data Segment/ProductAmount</code></td><td><code>753</code></td><td>1</td><td>4</td><td>TC-018237 (step 2), TC-018249 (step 2), TC-018260 (step 2), TC-018272 (step 2)</td></tr></tbody></table>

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

**84 test cases · 97 test data files** (73 positive / 11 negative)<br>**DEV status of these test cases:** `pending_sme` 84 · `needs_client_input` 84 · `requires_review` 84<br>**Example:** **TC-018231**<br>**Test case IDs:** TC-018118..TC-018119, TC-018121, TC-018129..TC-018130, TC-018132..TC-018134, TC-018155..TC-018156, TC-018158, TC-018188..TC-018189, TC-018191, TC-018220..TC-018221, TC-018223, TC-018231..TC-018239, TC-018241, TC-018243..TC-018262, TC-018264..TC-018281, TC-018283..TC-018301<br>

<details><summary>All 84 test cases (ID - name)</summary>

• TC-018118 (BR63_TS1_TC16) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-018119 (BR63_TS1_TC17) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-018121 (BR63_TS1_TC19) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-018129 (BR63_TS1_TC23) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-018130 (BR63_TS1_TC24) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-018132 (BR63_TS1_TC26) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → outcome awaits SME<br>• TC-018133 (BR63_TS1_TC27) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Balance Inquiry (support to confirm) → outcome awaits SME<br>• TC-018134 (BR63_TS1_TC28) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME<br>• TC-018155 (BR63_TS2_TC13) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-018156 (BR63_TS2_TC14) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-018158 (BR63_TS2_TC16) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-018188 (BR63_TS3_TC14) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-018189 (BR63_TS3_TC15) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-018191 (BR63_TS3_TC17) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-018220 (BR63_TS4_TC14) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-018221 (BR63_TS4_TC15) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-018223 (BR63_TS4_TC17) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• **TC-018231** (BR63_TS5_TC1) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm)<br>• TC-018232 (BR63_TS5_TC2) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm) [Card Type 083]<br>• TC-018233 (BR63_TS5_TC3) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only with Fleet Data Segment sent → approved (to confirm)<br>• TC-018234 (BR63_TS5_TC4) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved<br>• TC-018235 (BR63_TS5_TC5) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-018236 (BR63_TS5_TC6) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm)<br>• TC-018237 (BR63_TS5_TC7) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm)<br>• TC-018238 (BR63_TS5_TC8) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-018239 (BR63_TS5_TC9) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-018241 (BR63_TS5_TC10) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-018243 (BR63_TS6_TC2) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) (support to confirm)<br>• TC-018244 (BR63_TS6_TC3) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) [Card Type 083] (support to confirm)<br>• TC-018245 (BR63_TS6_TC4) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Fleet Data Segment sent → approved (to confirm) (support to confirm)<br>• TC-018246 (BR63_TS6_TC5) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-018247 (BR63_TS6_TC6) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-018248 (BR63_TS6_TC7) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-018249 (BR63_TS6_TC8) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-018250 (BR63_TS6_TC9) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-018251 (BR63_TS6_TC10) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-018252 (BR63_TS6_TC11) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-018253 (BR63_TS6_TC12) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-018254 (BR63_TS7_TC1) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Authorization Only → approved (to confirm) (support to confirm)<br>• TC-018255 (BR63_TS7_TC2) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Authorization Only → approved (to confirm) [Card Type 083] (support to confirm)<br>• TC-018256 (BR63_TS7_TC3) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Authorization Only with Fleet Data Segment sent → approved (to confirm) (support to confirm)<br>• TC-018257 (BR63_TS7_TC4) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-018258 (BR63_TS7_TC5) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-018259 (BR63_TS7_TC6) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-018260 (BR63_TS7_TC7) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-018261 (BR63_TS7_TC8) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-018262 (BR63_TS7_TC9) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-018264 (BR63_TS7_TC10) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-018265 (BR63_TS7_TC11) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-018266 (BR63_TS8_TC1) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (to confirm) (support to confirm)<br>• TC-018267 (BR63_TS8_TC2) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (to confirm) [Card Type 083] (support to confirm)<br>• TC-018268 (BR63_TS8_TC3) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Fleet Data Segment sent → approved (to confirm) (support to confirm)<br>• TC-018269 (BR63_TS8_TC4) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-018270 (BR63_TS8_TC5) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-018271 (BR63_TS8_TC6) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-018272 (BR63_TS8_TC7) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-018273 (BR63_TS8_TC8) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-018274 (BR63_TS8_TC9) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-018275 (BR63_TS8_TC10) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-018276 (BR63_TS8_TC11) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-018277 (BR63_TS9_TC3) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm)<br>• TC-018278 (BR63_TS9_TC4) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 083]<br>• TC-018279 (BR63_TS9_TC5) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved<br>• TC-018280 (BR63_TS9_TC6) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved<br>• TC-018281 (BR63_TS9_TC7) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-018283 (BR63_TS9_TC8) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return (not supported for this card) → declined (to confirm)<br>• TC-018284 (BR63_TS10_TC1) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-018285 (BR63_TS10_TC2) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 083] (support to confirm)<br>• TC-018286 (BR63_TS10_TC3) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved (support to confirm)<br>• TC-018287 (BR63_TS10_TC4) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved (support to confirm)<br>• TC-018288 (BR63_TS10_TC5) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-018289 (BR63_TS10_TC6) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-018290 (BR63_TS11_TC1) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-018291 (BR63_TS11_TC2) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return → approved (to confirm) [Card Type 083] (support to confirm)<br>• TC-018292 (BR63_TS11_TC3) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved (support to confirm)<br>• TC-018293 (BR63_TS11_TC4) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved (support to confirm)<br>• TC-018294 (BR63_TS11_TC5) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-018295 (BR63_TS11_TC6) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-018296 (BR63_TS12_TC1) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-018297 (BR63_TS12_TC2) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) [Card Type 083] (support to confirm)<br>• TC-018298 (BR63_TS12_TC3) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved (support to confirm)<br>• TC-018299 (BR63_TS12_TC4) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved (support to confirm)<br>• TC-018300 (BR63_TS12_TC5) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-018301 (BR63_TS12_TC6) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Follow-on / lifecycle step)<br>`D-LIF-015` · Medium

</td>
<td align="left" valign="top">

**Local Date and Local Time is sent only on POS and customer-activated Capture transactions and on time-out reversals (and debit cancellations); it must be empty on authorizations, returns, reversals, cancellations, inquiries and similar requests.**<br><br>**Why this is a defect:** ATL105 2026-5 Element 49 says the local date and local time is only sent in a POS and CAT Capture transaction, and that merchants should also send it for Debit Cancellation and Time-out Reversal transactions.<br><br>**Effect:** The request carries a preauthorization date and time that does not apply to its transaction type.<br><br>**Fix:** Leave Local Date and Local Time empty on this step.<br><br>**Review:** ❌ confirmed - Local Date and Local Time is sent on a transaction that is not a POS/CAT capture, time-out reversal or debit cancellation (Element 49, p.388); no program section of 2026-5 adds other uses.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.388 (13-48)**, 13.2 Element 49 Local Date and Local Time: "The local date and local time is only sent in a POS and CAT Capture transaction. Merchant should also send terminal local date and time for Debit Cancellation and Time out Reversal transactions." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=388>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.388 (13-48)**, 13.2 Element 49 Local Date and Local Time: "Identifies the local date (MMDDYY) and local time (HHMM) of a preauthorized transaction." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=388>)

</td>
<td align="left" valign="top">

**Worked example - TC-018231** (BR63_TS5_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm)*<br>**Test case design:** AUTH_ONLY / MAGSTRIPE; step 1 auth_only (Transaction Type 3, entry mode 90) → Financial Transaction Request<br>**Step 1 - auth_only - Financial Transaction Request** ([TD-TC-018231.json](<../../../Full-run-11_Dec/wex_iso_fleet/test_data/TD-TC-018231.json>))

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
      "AccountNumber": "184509607008332305048960",
      "CardDiscretionaryBlockData": "712039932858709088057065284443073045400099089958401",
      "EncryptedPINBlockData": "83A939A9C4D6E668AEA18BFEBB23EF43112C",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "182311",
      "ApprovalNumber": "CRTSPW",
      "LocalDateandLocalTime": "0615251430",  // ❌ ACTUAL "0615251430" → ✅ EXPECTED: empty: Local Date and Local Time is sent only in POS/CAT Capture transactions and time-out reversals  [D-LIF-015]
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "5012604366",
      "JobNumber": "3810513067",
      "DriverIdentificationNumber": "1596735310",
      "FleetEmployeeNumber": "1295215081",
      "License": "6378117066",
      "JobID": "418739016261",
      "Department": "770912338794",
      "CustomerData": "207999630667",
      "UserID": "470460055043",
      "VehicleID": "95237483",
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

**What is wrong:** Step 1 **Standard Message Data Segment → LocalDateandLocalTime**<br>• **Actual** = `0615251430` ❌<br>• **Expected** = empty: Local Date and Local Time is sent only in POS/CAT Capture transactions and time-out reversals ✅<br>• **Note**: new transaction at step 1 (3 (POS Authorization Only))<br><br>**Check by hand:** [TD-TC-018231.json](<../../../Full-run-11_Dec/wex_iso_fleet/test_data/TD-TC-018231.json>) → `/Financial Transaction Request/Standard Message Data Segment/LocalDateandLocalTime` → [PDF p.388](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=388>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 97 occurrences of D-LIF-015 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/LocalDateandLocalTime</code></td><td><code>0615251430</code></td><td>empty: Local Date and Local Time is sent only in POS/CAT Capture transactions and time-out reversals</td><td>97</td><td>TC-018118 (step 2), TC-018119 (step 2), TC-018121 (step 2), TC-018129, TC-018130, TC-018132, TC-018133, TC-018134, TC-018155 (step 2), TC-018156 (step 2), TC-018158 (step 2), TC-018188 (step 2), TC-018189 (step 2), TC-018191 (step 2), TC-018220 (step 2), TC-018221 (step 2), TC-018223 (step 2), TC-018231, TC-018232, TC-018233, TC-018234, TC-018235, TC-018235 (step 3), TC-018236, TC-018237, TC-018238, TC-018239, TC-018241, TC-018243, TC-018244, TC-018245, TC-018246, TC-018247, TC-018247 (step 3), TC-018248, TC-018249, TC-018250, TC-018251, TC-018252, TC-018253, TC-018254, TC-018255, TC-018256, TC-018257, TC-018258, TC-018258 (step 3), TC-018259, TC-018260, TC-018261, TC-018262, TC-018264, TC-018265, TC-018266, TC-018267, TC-018268, TC-018269, TC-018270, TC-018270 (step 3), TC-018271, TC-018272, TC-018273, TC-018274, TC-018275, TC-018276, TC-018277, TC-018278, TC-018279, TC-018279 (step 2), TC-018280, TC-018280 (step 2), TC-018281, TC-018283, TC-018283 (step 2), TC-018284, TC-018285, TC-018286, TC-018286 (step 2), TC-018287, TC-018287 (step 2), TC-018288, TC-018289, TC-018290, TC-018291, TC-018292, TC-018292 (step 2), TC-018293, TC-018293 (step 2), TC-018294, TC-018295, TC-018296, TC-018297, TC-018298, TC-018298 (step 2), TC-018299, TC-018299 (step 2), TC-018300, TC-018301</td></tr></tbody></table>

</details>

---

## Defect 11: Universal Unique Identifier (Table 029) sent on a transaction that never received one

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

**4 test cases · 4 test data files** (4 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 4 · `needs_client_input` 4 · `requires_review` 4<br>**Example:** **TC-018126**<br>**Test case IDs:** TC-018126, TC-018163, TC-018196, TC-018228<br>

<details><summary>All 4 test cases (ID - name)</summary>

• **TC-018126** (BR63_TS1_TC21) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-018163 (BR63_TS2_TC19) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-018196 (BR63_TS3_TC20) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-018228 (BR63_TS4_TC20) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-054` · Medium

</td>
<td align="left" valign="top">

**Table 029 carries the UUID the host returned for the original transaction; it is sent only on subsequent transactions of such an original.**<br><br>**Why this is a defect:** 2026-5 allows Table 029 if, and only if, the original received a UUID, which the host returns only when the merchant sent Table 028 = Y.<br><br>**Effect:** The request quotes a UUID the host never issued (the same value in every BR), so the host cannot match it.<br><br>**Fix:** Remove Table 029 from initial requests; on a follow-up, send it only as a runtime link to the UUID returned for an original that sent Table 028 = Y.<br><br>**Review:** ❌ confirmed - Table 029 carries one constant UUID on initial transactions although p.567 allows it only on subsequent transactions whose original received a UUID (requested with Table 028 = Y).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.567 (I-18)**, Appendix I Universal Unique Identifier (Table 029): "This table must be sent on subsequent transactions if, and only if, the original transaction received a UUID in Segment 112, Table 027." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=567>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.567 (I-18)**, Appendix I Use Unique ID (Table 028): "The Universal Unique Identifier is returned in the response if a merchant sends the Use Unique Identifier with value ‘Y’." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=567>)

</td>
<td align="left" valign="top">

**Worked example - TC-018126** (BR63_TS1_TC21) · Positive · response_check<br>**Name:** *BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-018126.json](<../../../Full-run-11_Dec/wex_iso_fleet/test_data/TD-TC-018126.json>))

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
      "AccountNumber": "679101132394704659295324",
      "CardDiscretionaryBlockData": "588317774410399711543644424317745002120542147220495",
      "EncryptedPINBlockData": "E06788BE951366228291CAA3E1531892E211",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "181261",
      "ApprovalNumber": "COCDT7",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "9790208956",
      "JobNumber": "5535280612",
      "DriverIdentificationNumber": "0880298143",
      "FleetEmployeeNumber": "0119572592",
      "License": "2674258151",
      "JobID": "791293618161",
      "Department": "214291860591",
      "CustomerData": "295488155361",
      "UserID": "946588857993",
      "VehicleID": "34019425",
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

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformation**<br>• **Actual** = `51TRQLSPF7KFX8TM9RTT5WJ2XSMRIT3ASMKCRB0OG` ❌<br>• **Expected** = no Table 029 - only on a subsequent transaction whose original received a UUID (requested with Table 028 = Y) ✅<br>• **Note**: step 1: no earlier step requested a UUID with Table 028<br><br>**Check by hand:** [TD-TC-018126.json](<../../../Full-run-11_Dec/wex_iso_fleet/test_data/TD-TC-018126.json>) → `/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation` → [PDF p.567](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=567>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 4 occurrences of D-VI-054 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>51TRQLSPF7KFX8TM9RTT5WJ2XSMRIT3ASMKCRB0OG</code></td><td>no Table 029 - only on a subsequent transaction whose original received a UUID (requested with Table 028 = Y)</td><td>4</td><td>TC-018126, TC-018163, TC-018196, TC-018228</td></tr></tbody></table>

</details>

---

## Defect 12: Partial Approval Indicator in Table 009 contradicts Element 121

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

**4 test cases · 4 test data files** (4 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 4 · `needs_client_input` 4 · `requires_review` 4<br>**Example:** **TC-018098**<br>**Test case IDs:** TC-018098, TC-018139, TC-018170, TC-018203<br>

<details><summary>All 4 test cases (ID - name)</summary>

• **TC-018098** (BR63_TS1_TC4) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved<br>• TC-018139 (BR63_TS2_TC4) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-018170 (BR63_TS3_TC4) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-018203 (BR63_TS4_TC4) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-057` · Medium

</td>
<td align="left" valign="top">

**When Table 009 is sent, it states the same partial approval support as Element 121 of Segment 100.**<br><br>**Why this is a defect:** 2026-5 gives Table 009 and Element 121 the same meaning (whether the merchant supports partial approvals); the request says both 0 (not supported) and 1 (supported).<br><br>**Effect:** The host receives contradictory merchant capabilities, so the partial approval outcome of the test is unpredictable.<br><br>**Fix:** Send the same value in Table 009 and Element 121, or omit Table 009.<br><br>**Review:** ❌ confirmed - Table 009 says 0 (not supported) while Element 121 says 1 (supported) in the same request; both state the merchant's partial approval support (p.557, p.440).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.557 (I-8)**, Appendix I Partial Approval Indicator (Table 009): "Indicates whether or not a merchant supports credit/debit/fleet Partial Approvals." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=557>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.440 (13-100)**, 13.2 Element 121 Partial Approval Indicator: "Indicates whether or not a merchant supports credit/debit/fleet Partial Approvals." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=440>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.440 (13-100)**, 13.2 Element 121 Partial Approval Indicator: "Required on all transactions." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=440>)

</td>
<td align="left" valign="top">

**Worked example - TC-018098** (BR63_TS1_TC4) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-018098.json](<../../../Full-run-11_Dec/wex_iso_fleet/test_data/TD-TC-018098.json>))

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
      "AccountNumber": "679101132394704659295324",
      "CardDiscretionaryBlockData": "588317774410399711543644424317745002120542147220495",
      "EncryptedPINBlockData": "E06788BE951366228291CAA3E1531892E211",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "180981",
      "ApprovalNumber": "COCDT7",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "9790208956",
      "JobNumber": "5535280612",
      "DriverIdentificationNumber": "0880298143",
      "FleetEmployeeNumber": "0119572592",
      "License": "2674258151",
      "JobID": "791293618161",
      "Department": "214291860591",
      "CustomerData": "295488155361",
      "UserID": "946588857993",
      "VehicleID": "34019425",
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

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformation**<br>• **Actual** = `0` ❌<br>• **Expected** = 1 - the value of Element 121 in Segment 100 ✅<br>• **Corrected value** = `1`<br>• **Note**: Table 009 = 0, Element 121 = 1<br><br>**Check by hand:** [TD-TC-018098.json](<../../../Full-run-11_Dec/wex_iso_fleet/test_data/TD-TC-018098.json>) → `/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation` → [PDF p.557](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=557>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 4 occurrences of D-VI-057 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>0</code></td><td>1 - the value of Element 121 in Segment 100</td><td>4</td><td>TC-018098, TC-018139, TC-018170, TC-018203</td></tr></tbody></table>

</details>

---

## Defect 13: Fraud Enhanced Data (Table 039) is not a valid DDMMCCYY date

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

**3 test cases · 3 test data files** (3 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 3 · `needs_client_input` 3 · `requires_review` 3<br>**Example:** **TC-018143**<br>**Test case IDs:** TC-018143, TC-018174, TC-018207<br>

<details><summary>All 3 test cases (ID - name)</summary>

• **TC-018143** (BR63_TS2_TC7) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-018174 (BR63_TS3_TC7) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-018207 (BR63_TS4_TC7) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-034` · Medium

</td>
<td align="left" valign="top">

**Table 039 data must be 8 digits forming a real calendar date in DDMMCCYY order.**<br><br>**Why this is a defect:** Appendix I defines Fraud Enhanced Data as an 8-byte field holding the last registered user profile change date and states that it must be in DDMMCCYY format.<br><br>**Effect:** A value that is not a valid date cannot be used for fraud scoring, so the network may reject the field.<br><br>**Fix:** Send a real date in DDMMCCYY form (for example 15012025) and keep Variable Information Length 008.<br><br>**Review:** ❌ confirmed - Table 039 value is not a valid DDMMCCYY date (p.583).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.582 (I-33)**, Appendix I Variable Information Data Layouts - Fraud Enhanced Data (Table 039): "Fixed length of 8 bytes." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=582>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.583 (I-34)**, Appendix I Variable Information Data Layouts - Fraud Enhanced Data (Table 039): "Last registered user profile change date. It must be in DDMMCCYY format." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=583>)

</td>
<td align="left" valign="top">

**Worked example - TC-018143** (BR63_TS2_TC7) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)*<br>**Test case design:** PURCHASE / CONTACTLESS_MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 91) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-018143.json](<../../../Full-run-11_Dec/wex_iso_fleet/test_data/TD-TC-018143.json>))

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
      "AccountNumber": "700236795218733326375074",
      "CardDiscretionaryBlockData": "476451978200506236880882064749690159876364565155409",
      "EncryptedPINBlockData": "0EBD894DFD6B4C61F6800D14047C2E101960",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "181431",
      "ApprovalNumber": "FHMMN3",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "7206659539",
      "JobNumber": "4592615896",
      "DriverIdentificationNumber": "8290596654",
      "FleetEmployeeNumber": "3993581310",
      "License": "3548391239",
      "JobID": "302665905063",
      "Department": "481215698465",
      "CustomerData": "045797059601",
      "UserID": "739237710729",
      "VehicleID": "03896499",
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
          "VariableInformation": "911"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        },
        {
          "VariableInformationIndicator": "039",
          "VariableInformationLength": "008",
          "VariableInformation": "41468740"  // ❌ ACTUAL "41468740" → ✅ EXPECTED: valid DDMMCCYY date  [D-VI-034]
        }
      ]
    }
  }
}
```

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformation**<br>• **Actual** = `41468740` ❌<br>• **Expected** = valid DDMMCCYY date ✅<br>• **Note**: Table 039: '41468740' is not a valid DDMMCCYY date<br><br>**Check by hand:** [TD-TC-018143.json](<../../../Full-run-11_Dec/wex_iso_fleet/test_data/TD-TC-018143.json>) → `/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation` → [PDF p.582](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=582>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 3 occurrences of D-VI-034 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>25310021</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-018207</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>41468740</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-018143</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>68385947</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-018174</td></tr></tbody></table>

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

**1 test cases · 1 test data files** (1 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 1 · `needs_client_input` 1 · `requires_review` 1<br>**Example:** **TC-018219**<br>**Test case IDs:** TC-018219<br>

<details><summary>All 1 test cases (ID - name)</summary>

• **TC-018219** (BR63_TS4_TC13) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field presence)<br>`D-PRS-006` · Medium

</td>
<td align="left" valign="top">

**Token PAN Suffix is supplied by the issuer/authorizer and returned in the response; a request leaves it empty.**<br><br>**Why this is a defect:** 2026-5 states that the Token PAN suffix is returned in the response if supplied by the authorizer, and only for Visa/MasterCard and Interlink/Maestro tokenized transactions.<br><br>**Effect:** The request carries an invented PAN suffix, so the test does not reflect a real device message and the receipt check is meaningless.<br><br>**Fix:** Leave Token PAN Suffix empty in the request (keep its Field Separator).<br><br>**Review:** ❌ confirmed - Token PAN Suffix is filled in requests although p.267 and p.483 state that the authorizer returns it in the response.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.267 (12-50)**, 12.19 NFC Payment Tokenization Data Segment: "The Token PAN suffix is returned in the response, if supplied by the authorizer." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.483 (13-143)**, 13.2 Element 197 Token PAN Suffix: "This Data Element is returned only for Visa/MasterCard, and Interlink/Maestro tokenized transactions" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=483>)

</td>
<td align="left" valign="top">

**Worked example - TC-018219** (BR63_TS4_TC13) · Positive · decision_table<br>**Name:** *BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)*<br>**Test case design:** PURCHASE / CONTACTLESS_MOBILE; step 1 purchase (Transaction Type 0, entry mode 82) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-018219.json](<../../../Full-run-11_Dec/wex_iso_fleet/test_data/TD-TC-018219.json>))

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
      "AccountNumber": "253348615856925183589405",
      "CardDiscretionaryBlockData": "424806300152196331409003074074552760510405987697680",
      "EncryptedPINBlockData": "B71439AC5D92541AFDB2D02B428877324EC1",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "182191",
      "ApprovalNumber": "VRBHEP",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "2452824469",
      "JobNumber": "5715219677",
      "DriverIdentificationNumber": "4500482794",
      "FleetEmployeeNumber": "9781976566",
      "License": "2227343441",
      "JobID": "784303355921",
      "Department": "189964382998",
      "CustomerData": "858107761072",
      "UserID": "569676388016",
      "VehicleID": "39243549",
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
      "TokenPANSuffix": "4588",  // ❌ ACTUAL "4588" → ✅ EXPECTED: (empty) - the authorizer returns the Token PAN Suffix in the response  [D-PRS-006]
      "CryptogramTokenData": "",
      "SafeKeyData": "",
      "SafeKeyResponse": "",
      "TAVVCryptogram": "",
      "TAVVResultCode": ""
    }
  }
}
```

**What is wrong:** Step 1 **NFC Payment Tokenization Data Segment → TokenPANSuffix**<br>• **Actual** = `4588` ❌<br>• **Expected** = (empty) - the authorizer returns the Token PAN Suffix in the response ✅<br>• **Note**: Element 197 populated in a request<br><br>**Check by hand:** [TD-TC-018219.json](<../../../Full-run-11_Dec/wex_iso_fleet/test_data/TD-TC-018219.json>) → `/Financial Transaction Request/NFC Payment Tokenization Data Segment/TokenPANSuffix` → [PDF p.267](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 1 occurrences of D-PRS-006 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/NFC Payment Tokenization Data Segment/TokenPANSuffix</code></td><td><code>4588</code></td><td>(empty) - the authorizer returns the Token PAN Suffix in the response</td><td>1</td><td>TC-018219</td></tr></tbody></table>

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

**1 test cases · 0 test data files** (0 positive / 1 negative)<br>**DEV status of these test cases:** `pending_sme` 1 · `needs_client_input` 1 · `requires_review` 1<br>**Example:** **TC-018283**<br>**Test case IDs:** TC-018283<br>

<details><summary>All 1 test cases (ID - name)</summary>

• **TC-018283** (BR63_TS9_TC8) - BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return (not supported for this card) → declined (to confirm)

</details>

</td>
<td align="left" valign="top">

**Test design defect**<br>(Test case design)<br>`D-DSN-002` · Low

</td>
<td align="left" valign="top">

**A step's declared message (request name or Appendix G transaction type name) must match the message and Transaction Type code sent for that step.**<br><br>**Why this is a defect:** 2026-5 Appendix G gives each Transaction Type code one name; a step labelled with another code's name misdescribes the request.<br><br>**Effect:** Readers and reports describe the step as a different transaction from the one sent.<br><br>**Fix:** Rename the step's message to the request name or the Appendix G name of the Transaction Type code actually sent.<br><br>**Review:** ❌ confirmed - The step label names a different transaction than the Transaction Type actually sent (Appendix G, pp.545-546).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.545 (G-1)**, Appendix G Valid Transaction Type Codes: "The Transaction Type code (one character) identifies the type of transaction being processed." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=545>)

</td>
<td align="left" valign="top">

**Worked example - TC-018283** (BR63_TS9_TC8) · Negative · single_rule_broken · negative class business_rule<br>**Name:** *BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return (not supported for this card) → declined (to confirm)*<br>**Test case design:** RETURN / MAGSTRIPE; step 1 return (Transaction Type 7, entry mode 90) → Financial Transaction Request; step 2 void_return (Transaction Type U, entry mode 90) → Financial Transaction Request<br>**Test case record (test_cases.jsonl → /tx_legs/1):**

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

<br>**Step 1 - return - Financial Transaction Request** ([TD-TC-018283.step1.return.json](<../../../Full-run-11_Dec/wex_iso_fleet/test_data/TD-TC-018283.step1.return.json>))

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
      "AccountNumber": "411522046776691510107627",
      "CardDiscretionaryBlockData": "730930814535878540369237673168779238094941106016908",
      "EncryptedPINBlockData": "7B92D02F10C30522AA6AE916AF0DB7452E9A",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "182831",
      "ApprovalNumber": "8K6QGN",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "9385711398",
      "JobNumber": "4146922242",
      "DriverIdentificationNumber": "3362283689",
      "FleetEmployeeNumber": "3517712216",
      "License": "9728070489",
      "JobID": "419425741444",
      "Department": "064430793052",
      "CustomerData": "992511007713",
      "UserID": "271116853340",
      "VehicleID": "82004585",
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

<br>**Step 2 - void_return - Financial Transaction Request** ([TD-TC-018283.step2.void-return.json](<../../../Full-run-11_Dec/wex_iso_fleet/test_data/TD-TC-018283.step2.void-return.json>))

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
      "AccountNumber": "411522046776691510107627",
      "CardDiscretionaryBlockData": "730930814535878540369237673168779238094941106016908",
      "EncryptedPINBlockData": "692C5890439A1FC891A6D5F44F227C258EC7",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "182831",
      "ApprovalNumber": "V8B6KF",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "6304546803",
      "JobNumber": "6388835106",
      "DriverIdentificationNumber": "2253042941",
      "FleetEmployeeNumber": "6457624838",
      "License": "0319994728",
      "JobID": "156969691387",
      "Department": "819951227972",
      "CustomerData": "777879109900",
      "UserID": "953929575474",
      "VehicleID": "80509266",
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

**What is wrong:** `/tx_legs/1/message`<br>• **Actual** = `Purchase Reversal` ❌<br>• **Expected** = Void of a Merchandise Return ✅<br>• **Corrected value** = `Void of a Merchandise Return`<br>• **Note**: label names Appendix G code(s) 8 but the request sends U<br><br>**Check by hand:** [test_cases.jsonl](<../../../Full-run-11_Dec/wex_iso_fleet/test_cases/test_cases.jsonl>) → `/tx_legs/1/message` → [PDF p.545](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=545>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 1 occurrences of D-DSN-002 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/tx_legs/1/message</code></td><td><code>Purchase Reversal</code></td><td>Void of a Merchandise Return</td><td>1</td><td>TC-018283 (step 2)</td></tr></tbody></table>

</details>

---

## Not defects (recorded, not counted)

• 2 candidate(s) not reported: declared negative-test target (field)<br>• 8 candidate(s) not reported: stand-in or runtime-linked value judged on format only

Generated by atl105-request-validation 0.1.0 · rule book `EE63F5B207B0` · run `R20261213T011749Z` · 2026-12-13 01:17 UTC
