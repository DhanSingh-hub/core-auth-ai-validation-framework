# Full-run-11_Dec - valero_fleet (BR6 BUYPASS ATL105 Valero Fleet): Defect Sheet - confirmed request-level defects (Spec BUYPASS_Platform_ATL105_Message 2026-5)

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

[Full-run-11_Dec/valero_fleet](<../../../Full-run-11_Dec/valero_fleet>) - BR `valero_fleet` (BR6 BUYPASS ATL105 Valero Fleet, build `full-atl105-6372825dc5`), validated only from this run's own files

</td>
</tr>
<tr>
<td align="left" valign="top">

Test cases / test data

</td>
<td align="left" valign="top">

150 TCs (130 positive / 20 negative; 61 multi-step) · 223 test data files · 88 scenarios · 1 BR

</td>
</tr>
<tr>
<td align="left" valign="top">

DEV status of the test cases

</td>
<td align="left" valign="top">

Every test case was validated, whatever its DEV status. **status:** `pending_sme` 150; **status_reasons:** `pending_sme` 150 · `needs_client_input` 150 · `requires_review` 145 (of 150 test cases). A DEV status is not itself reported as a defect; the defects in this sheet are in 149 of these test cases (status_reasons: `pending_sme` 149 · `needs_client_input` 149 · `requires_review` 145).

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

Rules on 100%: 223/223 test data files and 150/150 test cases evaluated by 142 rules; AI review: 30/30 failure patterns reviewed

</td>
</tr>
<tr>
<td align="left" valign="top">

Result

</td>
<td align="left" valign="top">

**15 defects** (13 test data · 2 test design · 0 BR / scenario) in 149 test cases and 222 test data files; High 8 · Medium 6 · Low 1. The `D-` numbers are the same in the consolidated sheet, where a defect found in several BRs is listed once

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
<tr><td>1</td><td><code>D-MSG-007</code> Standard Message Data Segment length does not match its fields and separators</td><td>Test data defect</td><td>High</td><td>145</td><td>198</td></tr>
<tr><td>2</td><td><code>D-FLD-013</code> Track 2 data is longer than 37 characters</td><td>Test data defect</td><td>High</td><td>79</td><td>106</td></tr>
<tr><td>3</td><td><code>D-PRS-002</code> Approval Number sent on an original purchase request</td><td>Test data defect</td><td>High</td><td>81</td><td>81</td></tr>
<tr><td>4</td><td><code>D-TOT-010</code> Totals Request is sent without the merchant password</td><td>Test data defect</td><td>High</td><td>20</td><td>20</td></tr>
<tr><td>5</td><td><code>D-PRD-008</code> Product amounts do not add up to the Standard Message amounts</td><td>Test data defect</td><td>High</td><td>8</td><td>8</td></tr>
<tr><td>6</td><td><code>D-VI-002</code> Variable Information Length is not the 3-digit length of its Variable Information</td><td>Test data defect</td><td>High</td><td>4</td><td>4</td></tr>
<tr><td>7</td><td><code>D-MSG-008</code> NFC Payment Tokenization Data Segment is sent without its Segment Type 123</td><td>Test data defect</td><td>High</td><td>1</td><td>1</td></tr>
<tr><td>8</td><td><code>D-LIF-013</code> Follow-up references an original transaction of the wrong type</td><td>Test design defect</td><td>High</td><td>8</td><td>0</td></tr>
<tr><td>9</td><td><code>D-PRD-009</code> Fuel product amounts do not add up to the Fuel Purchase Amount</td><td>Test data defect</td><td>Medium</td><td>145</td><td>190</td></tr>
<tr><td>10</td><td><code>D-LIF-015</code> Local Date and Local Time sent on a transaction that does not carry it</td><td>Test data defect</td><td>Medium</td><td>76</td><td>89</td></tr>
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

**145 test cases · 198 test data files** (130 positive / 15 negative)<br>**DEV status of these test cases:** `pending_sme` 145 · `needs_client_input` 145 · `requires_review` 145<br>**Example:** **TC-003372**<br>**Test case IDs:** TC-003372, TC-003374..TC-003377, TC-003379..TC-003380, TC-003386..TC-003390, TC-003393..TC-003399, TC-003403, TC-003405..TC-003412, TC-003414..TC-003417, TC-003419..TC-003420, TC-003425..TC-003428, TC-003431..TC-003435, TC-003438..TC-003439, TC-003441..TC-003442, TC-003444..TC-003447, TC-003449..TC-003450, TC-003456..TC-003459, TC-003462..TC-003467, TC-003470..TC-003471, TC-003473..TC-003474, TC-003476..TC-003479, TC-003481..TC-003482, TC-003487..TC-003490, TC-003493..TC-003498, TC-003501..TC-003502, TC-003504..TC-003512, TC-003514, TC-003516..TC-003533, TC-003535..TC-003550, TC-003552..TC-003567<br>

<details><summary>All 145 test cases (ID - name)</summary>

• **TC-003372** (BR6_TS1_TC1) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)<br>• TC-003374 (BR6_TS1_TC2) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved<br>• TC-003375 (BR6_TS1_TC3) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved<br>• TC-003376 (BR6_TS1_TC4) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-003377 (BR6_TS1_TC5) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Customer Name → approved<br>• TC-003379 (BR6_TS1_TC6) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-003380 (BR6_TS1_TC7) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Cardholder Language → approved<br>• TC-003386 (BR6_TS1_TC8) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (US / Canada terminal with the table sent (not validated)) → approved (to confirm)<br>• TC-003387 (BR6_TS1_TC9) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm)<br>• TC-003388 (BR6_TS1_TC10) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved<br>• TC-003389 (BR6_TS1_TC11) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = online_pin → approved<br>• TC-003390 (BR6_TS1_TC12) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fleet Data Segment sent → approved (to confirm)<br>• TC-003393 (BR6_TS1_TC13) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 with the table sent) → approved<br>• TC-003394 (BR6_TS1_TC14) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 without the table) → declined (to confirm)<br>• TC-003395 (BR6_TS1_TC15) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-003396 (BR6_TS1_TC16) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-003397 (BR6_TS1_TC17) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-003398 (BR6_TS1_TC18) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-003399 (BR6_TS1_TC19) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-003403 (BR6_TS1_TC20) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-003405 (BR6_TS1_TC21) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-003406 (BR6_TS1_TC22) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-003407 (BR6_TS1_TC23) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-003408 (BR6_TS1_TC24) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Time-out Reversal (support to confirm) → outcome awaits SME<br>• TC-003409 (BR6_TS1_TC25) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → outcome awaits SME<br>• TC-003410 (BR6_TS1_TC26) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Balance Inquiry (support to confirm) → outcome awaits SME<br>• TC-003411 (BR6_TS1_TC27) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME<br>• TC-003412 (BR6_TS2_TC1) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-003414 (BR6_TS2_TC2) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-003415 (BR6_TS2_TC3) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-003416 (BR6_TS2_TC4) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-003417 (BR6_TS2_TC5) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-003419 (BR6_TS2_TC6) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-003420 (BR6_TS2_TC7) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-003425 (BR6_TS2_TC8) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-003426 (BR6_TS2_TC9) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-003427 (BR6_TS2_TC10) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-003428 (BR6_TS2_TC11) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fleet Data Segment sent → approved (to confirm) (support to confirm)<br>• TC-003431 (BR6_TS2_TC12) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-003432 (BR6_TS2_TC13) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-003433 (BR6_TS2_TC14) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-003434 (BR6_TS2_TC15) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-003435 (BR6_TS2_TC16) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-003438 (BR6_TS2_TC17) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-003439 (BR6_TS2_TC18) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-003441 (BR6_TS2_TC19) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-003442 (BR6_TS3_TC1) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-003444 (BR6_TS3_TC2) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-003445 (BR6_TS3_TC3) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-003446 (BR6_TS3_TC4) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-003447 (BR6_TS3_TC5) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-003449 (BR6_TS3_TC6) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-003450 (BR6_TS3_TC7) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-003456 (BR6_TS3_TC8) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-003457 (BR6_TS3_TC9) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-003458 (BR6_TS3_TC10) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-003459 (BR6_TS3_TC11) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Fleet Data Segment sent → approved (to confirm) (support to confirm)<br>• TC-003462 (BR6_TS3_TC12) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with track = 1 → approved (support to confirm)<br>• TC-003463 (BR6_TS3_TC13) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-003464 (BR6_TS3_TC14) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-003465 (BR6_TS3_TC15) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-003466 (BR6_TS3_TC16) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-003467 (BR6_TS3_TC17) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-003470 (BR6_TS3_TC18) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-003471 (BR6_TS3_TC19) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-003473 (BR6_TS3_TC20) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-003474 (BR6_TS4_TC1) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-003476 (BR6_TS4_TC2) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-003477 (BR6_TS4_TC3) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-003478 (BR6_TS4_TC4) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-003479 (BR6_TS4_TC5) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-003481 (BR6_TS4_TC6) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-003482 (BR6_TS4_TC7) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-003487 (BR6_TS4_TC8) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-003488 (BR6_TS4_TC9) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-003489 (BR6_TS4_TC10) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-003490 (BR6_TS4_TC11) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fleet Data Segment sent → approved (to confirm) (support to confirm)<br>• TC-003493 (BR6_TS4_TC12) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)<br>• TC-003494 (BR6_TS4_TC13) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-003495 (BR6_TS4_TC14) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-003496 (BR6_TS4_TC15) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-003497 (BR6_TS4_TC16) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-003498 (BR6_TS4_TC17) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-003501 (BR6_TS4_TC18) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-003502 (BR6_TS4_TC19) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-003504 (BR6_TS4_TC20) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-003505 (BR6_TS5_TC1) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm)<br>• TC-003506 (BR6_TS5_TC2) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only with Fleet Data Segment sent → approved (to confirm)<br>• TC-003507 (BR6_TS5_TC3) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved<br>• TC-003508 (BR6_TS5_TC4) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-003509 (BR6_TS5_TC5) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm)<br>• TC-003510 (BR6_TS5_TC6) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm)<br>• TC-003511 (BR6_TS5_TC7) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-003512 (BR6_TS5_TC8) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-003514 (BR6_TS5_TC9) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-003516 (BR6_TS6_TC2) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) (support to confirm)<br>• TC-003517 (BR6_TS6_TC3) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Fleet Data Segment sent → approved (to confirm) (support to confirm)<br>• TC-003518 (BR6_TS6_TC4) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-003519 (BR6_TS6_TC5) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-003520 (BR6_TS6_TC6) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-003521 (BR6_TS6_TC7) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-003522 (BR6_TS6_TC8) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-003523 (BR6_TS6_TC9) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-003524 (BR6_TS6_TC10) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-003525 (BR6_TS6_TC11) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-003526 (BR6_TS7_TC1) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Manual / Keyed Authorization Only → approved (to confirm) (support to confirm)<br>• TC-003527 (BR6_TS7_TC2) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Manual / Keyed Authorization Only with Fleet Data Segment sent → approved (to confirm) (support to confirm)<br>• TC-003528 (BR6_TS7_TC3) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-003529 (BR6_TS7_TC4) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-003530 (BR6_TS7_TC5) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-003531 (BR6_TS7_TC6) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-003532 (BR6_TS7_TC7) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-003533 (BR6_TS7_TC8) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-003535 (BR6_TS7_TC9) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-003536 (BR6_TS7_TC10) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Manual / Keyed Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-003537 (BR6_TS8_TC1) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (to confirm) (support to confirm)<br>• TC-003538 (BR6_TS8_TC2) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Fleet Data Segment sent → approved (to confirm) (support to confirm)<br>• TC-003539 (BR6_TS8_TC3) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-003540 (BR6_TS8_TC4) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-003541 (BR6_TS8_TC5) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-003542 (BR6_TS8_TC6) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-003543 (BR6_TS8_TC7) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-003544 (BR6_TS8_TC8) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-003545 (BR6_TS8_TC9) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-003546 (BR6_TS8_TC10) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-003547 (BR6_TS9_TC3) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm)<br>• TC-003548 (BR6_TS9_TC4) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved<br>• TC-003549 (BR6_TS9_TC5) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved<br>• TC-003550 (BR6_TS9_TC6) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-003552 (BR6_TS9_TC7) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return (not supported for this card) → declined (to confirm)<br>• TC-003553 (BR6_TS10_TC1) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-003554 (BR6_TS10_TC2) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved (support to confirm)<br>• TC-003555 (BR6_TS10_TC3) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved (support to confirm)<br>• TC-003556 (BR6_TS10_TC4) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-003557 (BR6_TS10_TC5) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-003558 (BR6_TS11_TC1) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-003559 (BR6_TS11_TC2) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved (support to confirm)<br>• TC-003560 (BR6_TS11_TC3) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved (support to confirm)<br>• TC-003561 (BR6_TS11_TC4) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-003562 (BR6_TS11_TC5) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-003563 (BR6_TS12_TC1) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-003564 (BR6_TS12_TC2) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved (support to confirm)<br>• TC-003565 (BR6_TS12_TC3) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved (support to confirm)<br>• TC-003566 (BR6_TS12_TC4) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-003567 (BR6_TS12_TC5) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Message structure / Segment Length)<br>`D-MSG-007` · High

</td>
<td align="left" valign="top">

**The Segment Length of Segment 100 must equal the length of every transmitted field, including Segment Type and Segment Length, plus one Field Separator after each field; empty fields still count their separator.**<br><br>**Why this is a defect:** 2026-5 defines Segment Length as the length of all data elements plus all Field Separators, including the Segment Type length, and requires a separator even for fields that are not populated.<br><br>**Effect:** The host reads the segment boundary from this value; a wrong length makes the message structurally invalid and the request may be rejected or misparsed.<br><br>**Fix:** Recompute Segment Length from the fields as sent: add each field's length plus one separator per field, including Segment Type, Segment Length and empty fields, and write it as three digits.<br><br>**Review:** ❌ confirmed - Segment 100 Segment Length excludes the Field Separators that Element 84 (p.406) and the Segment 100 table (p.223) count; same generator pattern in every program.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.406 (13-66)**, 13.2 Element 84 Segment Length: "This figure is calculated using the lengths of all data elements in the segment plus all Field Separators/Product Data Field Delimiters related to those elements." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=406>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.223 (12-6)**, 12.1 Standard Message Data Segment: "Identifies the data segment's length, including Segment Type's length and Field Separators." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=223>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.223 (12-6)**, 12.1 Standard Message Data Segment: "only three fields should be transmitted with the third field followed by a Field Separator. The following table illustrates the layout of the Standard Message Data Segment: Note: All fields are separated by a Field Separator. When a field is not populated, still send the Field Separator." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=223>)

</td>
<td align="left" valign="top">

**Worked example - TC-003372** (BR6_TS1_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-003372.json](<../../../Full-run-11_Dec/valero_fleet/test_data/TD-TC-003372.json>))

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
        "CardType": "070"
      },
      "AccountNumber": "018016614679819754045276",
      "CardDiscretionaryBlockData": "250197302431169509280362273113051457129085392533097",
      "EncryptedPINBlockData": "E312763B6DB57B7C0035FDED1F65CCF84EC3",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "033721",
      "ApprovalNumber": "LG0R9H",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "3355503751",
      "JobNumber": "2636790753",
      "DriverIdentificationNumber": "7923309466",
      "FleetEmployeeNumber": "3839855842",
      "License": "0705845476",
      "JobID": "135571152319",
      "Department": "484188204717",
      "CustomerData": "294039328833",
      "UserID": "842230231354",
      "VehicleID": "45841042",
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

**What is wrong:** Step 1 **Standard Message Data Segment → SegmentLength**<br>• **Actual** = `165` ❌<br>• **Expected** = 183 ✅<br>• **Corrected value** = `183`<br>• **Note**: fields+separators=183; field data only=166<br><br>**Check by hand:** [TD-TC-003372.json](<../../../Full-run-11_Dec/valero_fleet/test_data/TD-TC-003372.json>) → `/Financial Transaction Request/Standard Message Data Segment/SegmentLength` → [PDF p.406](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=406>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 198 occurrences of D-MSG-007 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>111</code></td><td>129</td><td>1</td><td>TC-003465 (step 2)</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>117</code></td><td>135</td><td>1</td><td>TC-003464 (step 2)</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>118</code></td><td>136</td><td>46</td><td>TC-003442, TC-003444, TC-003445, TC-003446, TC-003447, TC-003449, TC-003450, TC-003456, TC-003457, TC-003458, TC-003459, TC-003462, TC-003463, TC-003463 (step 2), TC-003464, TC-003465, TC-003466, TC-003466 (step 2), TC-003467, TC-003470, TC-003471, TC-003473, TC-003526, TC-003527, TC-003528, TC-003528 (step 2), TC-003529, TC-003529 (step 2), TC-003529 (step 3), TC-003530, TC-003530 (step 2), TC-003531, TC-003531 (step 2), TC-003532, TC-003532 (step 2), TC-003533, TC-003535, TC-003535 (step 2), TC-003536, TC-003558, TC-003559, TC-003559 (step 2), TC-003560, TC-003560 (step 2), TC-003561, TC-003562</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>158</code></td><td>176</td><td>3</td><td>TC-003397 (step 2), TC-003433 (step 2), TC-003496 (step 2)</td></tr><tr><td>5</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>164</code></td><td>182</td><td>3</td><td>TC-003396 (step 2), TC-003432 (step 2), TC-003495 (step 2)</td></tr><tr><td>6</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>165</code></td><td>183</td><td>144</td><td>TC-003372, TC-003374, TC-003375, TC-003376, TC-003377, TC-003379, TC-003380, TC-003386, TC-003387, TC-003388, TC-003389, TC-003390, TC-003393, TC-003394, TC-003395, TC-003395 (step 2), TC-003396, TC-003397, TC-003398, TC-003398 (step 2), TC-003399, TC-003403, TC-003405, TC-003406, TC-003407, TC-003408, TC-003409, TC-003410, TC-003411, TC-003412, TC-003414, TC-003415, TC-003416, TC-003417, TC-003419, TC-003420, TC-003425, TC-003426, TC-003427, TC-003428, TC-003431, TC-003431 (step 2), TC-003432, TC-003433, TC-003434, TC-003434 (step 2), TC-003435, TC-003438, TC-003439, TC-003441, TC-003474, TC-003476, TC-003477, TC-003478, TC-003479, TC-003481, TC-003482, TC-003487, TC-003488, TC-003489, TC-003490, TC-003493, TC-003494, TC-003494 (step 2), TC-003495, TC-003496, TC-003497, TC-003497 (step 2), TC-003498, TC-003501, TC-003502, TC-003504, TC-003505, TC-003506, TC-003507, TC-003507 (step 2), TC-003508, TC-003508 (step 2), TC-003508 (step 3), TC-003509, TC-003509 (step 2), TC-003510, TC-003510 (step 2), TC-003511, TC-003511 (step 2), TC-003512, TC-003514, TC-003514 (step 2), TC-003516, TC-003517, TC-003518, TC-003518 (step 2), TC-003519, TC-003519 (step 2), TC-003519 (step 3), TC-003520, TC-003520 (step 2), TC-003521, TC-003521 (step 2), TC-003522, TC-003522 (step 2), TC-003523, TC-003524, TC-003524 (step 2), TC-003525, TC-003537, TC-003538, TC-003539, TC-003539 (step 2), TC-003540, TC-003540 (step 2), TC-003540 (step 3), TC-003541, TC-003541 (step 2), TC-003542, TC-003542 (step 2), TC-003543, TC-003543 (step 2), TC-003544, TC-003545, TC-003545 (step 2), TC-003546, TC-003547, TC-003548, TC-003548 (step 2), TC-003549, TC-003549 (step 2), TC-003550, TC-003552, TC-003552 (step 2), TC-003553, TC-003554, TC-003554 (step 2), TC-003555, TC-003555 (step 2), TC-003556, TC-003557, TC-003563, TC-003564, TC-003564 (step 2), TC-003565, TC-003565 (step 2), TC-003566, TC-003567</td></tr></tbody></table>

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

**79 test cases · 106 test data files** (68 positive / 11 negative)<br>**DEV status of these test cases:** `pending_sme` 79 · `needs_client_input` 79 · `requires_review` 75<br>**Example:** **TC-003372**<br>**Test case IDs:** TC-003372, TC-003374..TC-003377, TC-003379..TC-003380, TC-003386..TC-003390, TC-003393..TC-003399, TC-003403, TC-003405..TC-003412, TC-003414..TC-003417, TC-003419..TC-003420, TC-003425..TC-003428, TC-003431..TC-003435, TC-003438..TC-003439, TC-003441, TC-003505..TC-003512, TC-003514, TC-003516..TC-003525, TC-003547..TC-003550, TC-003552..TC-003557, TC-003568..TC-003569, TC-003571..TC-003572<br>

<details><summary>All 79 test cases (ID - name)</summary>

• **TC-003372** (BR6_TS1_TC1) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)<br>• TC-003374 (BR6_TS1_TC2) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved<br>• TC-003375 (BR6_TS1_TC3) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved<br>• TC-003376 (BR6_TS1_TC4) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-003377 (BR6_TS1_TC5) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Customer Name → approved<br>• TC-003379 (BR6_TS1_TC6) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-003380 (BR6_TS1_TC7) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Cardholder Language → approved<br>• TC-003386 (BR6_TS1_TC8) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (US / Canada terminal with the table sent (not validated)) → approved (to confirm)<br>• TC-003387 (BR6_TS1_TC9) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm)<br>• TC-003388 (BR6_TS1_TC10) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved<br>• TC-003389 (BR6_TS1_TC11) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = online_pin → approved<br>• TC-003390 (BR6_TS1_TC12) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fleet Data Segment sent → approved (to confirm)<br>• TC-003393 (BR6_TS1_TC13) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 with the table sent) → approved<br>• TC-003394 (BR6_TS1_TC14) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 without the table) → declined (to confirm)<br>• TC-003395 (BR6_TS1_TC15) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-003396 (BR6_TS1_TC16) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-003397 (BR6_TS1_TC17) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-003398 (BR6_TS1_TC18) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-003399 (BR6_TS1_TC19) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-003403 (BR6_TS1_TC20) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-003405 (BR6_TS1_TC21) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-003406 (BR6_TS1_TC22) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-003407 (BR6_TS1_TC23) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-003408 (BR6_TS1_TC24) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Time-out Reversal (support to confirm) → outcome awaits SME<br>• TC-003409 (BR6_TS1_TC25) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → outcome awaits SME<br>• TC-003410 (BR6_TS1_TC26) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Balance Inquiry (support to confirm) → outcome awaits SME<br>• TC-003411 (BR6_TS1_TC27) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME<br>• TC-003412 (BR6_TS2_TC1) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-003414 (BR6_TS2_TC2) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-003415 (BR6_TS2_TC3) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-003416 (BR6_TS2_TC4) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-003417 (BR6_TS2_TC5) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-003419 (BR6_TS2_TC6) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-003420 (BR6_TS2_TC7) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-003425 (BR6_TS2_TC8) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-003426 (BR6_TS2_TC9) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-003427 (BR6_TS2_TC10) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-003428 (BR6_TS2_TC11) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fleet Data Segment sent → approved (to confirm) (support to confirm)<br>• TC-003431 (BR6_TS2_TC12) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-003432 (BR6_TS2_TC13) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-003433 (BR6_TS2_TC14) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-003434 (BR6_TS2_TC15) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-003435 (BR6_TS2_TC16) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-003438 (BR6_TS2_TC17) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-003439 (BR6_TS2_TC18) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-003441 (BR6_TS2_TC19) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-003505 (BR6_TS5_TC1) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm)<br>• TC-003506 (BR6_TS5_TC2) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only with Fleet Data Segment sent → approved (to confirm)<br>• TC-003507 (BR6_TS5_TC3) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved<br>• TC-003508 (BR6_TS5_TC4) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-003509 (BR6_TS5_TC5) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm)<br>• TC-003510 (BR6_TS5_TC6) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm)<br>• TC-003511 (BR6_TS5_TC7) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-003512 (BR6_TS5_TC8) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-003514 (BR6_TS5_TC9) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-003516 (BR6_TS6_TC2) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) (support to confirm)<br>• TC-003517 (BR6_TS6_TC3) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Fleet Data Segment sent → approved (to confirm) (support to confirm)<br>• TC-003518 (BR6_TS6_TC4) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-003519 (BR6_TS6_TC5) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-003520 (BR6_TS6_TC6) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-003521 (BR6_TS6_TC7) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-003522 (BR6_TS6_TC8) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-003523 (BR6_TS6_TC9) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-003524 (BR6_TS6_TC10) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-003525 (BR6_TS6_TC11) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-003547 (BR6_TS9_TC3) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm)<br>• TC-003548 (BR6_TS9_TC4) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved<br>• TC-003549 (BR6_TS9_TC5) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved<br>• TC-003550 (BR6_TS9_TC6) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-003552 (BR6_TS9_TC7) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return (not supported for this card) → declined (to confirm)<br>• TC-003553 (BR6_TS10_TC1) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-003554 (BR6_TS10_TC2) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved (support to confirm)<br>• TC-003555 (BR6_TS10_TC3) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved (support to confirm)<br>• TC-003556 (BR6_TS10_TC4) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-003557 (BR6_TS10_TC5) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-003568 (BR6_TS6_TC1) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only Product Code one byte over its documented maximum length (3) → declined (support to confirm)<br>• TC-003569 (BR6_TS9_TC1) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return Required field Account Number omitted → declined<br>• TC-003571 (BR6_TS57_TC1) - BUYPASS ATL105 Valero Fleet SAMPLE Petroleum POS Magnetic Stripe Authorization Only Driver/Identification Number one byte over its documented maximum length (10) → declined<br>• TC-003572 (BR6_TS9_TC2) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return Required field Terminal Identifier omitted → declined

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field format)<br>`D-FLD-013` · High

</td>
<td align="left" valign="top">

**For a Track 2 read, Account Number plus Card Discretionary Block Data is at most 37 characters.**<br><br>**Why this is a defect:** 2026-5 limits the combined Account Number and Card Discretionary Block Data to 37 characters for Track 2 data.<br><br>**Effect:** The track data cannot come from a real card; the host rejects or truncates it, so card-present swipe tests use impossible data.<br><br>**Fix:** Use a realistic Track 2: account number + = + YYMM + service code + discretionary data, 37 characters at most.<br><br>**Review:** ❌ confirmed - Account Number (24) plus Card Discretionary Block Data (51) exceed the 37-character Track 2 limit (p.371) on magnetic-stripe track reads (PAN Entry Mode 90/91/80/02, p.638).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.371 (13-31)**, 13.2 Element 12 Card Discretionary Block Data: "Account Number and Card Discretionary Block Data combined do not exceed 76 characters for Track 1 or 37 characters for Track 2." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=371>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.638 (J-1)**, Appendix J Valid Point-of-Service Entry Mode Codes: "Magnetic stripe read with full track data1 sent to the host" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=638>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.638 (J-1)**, Appendix J Valid Point-of-Service Entry Mode Codes: "Full contactless magnetic stripe read with track data1 sent to the host" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=638>)

</td>
<td align="left" valign="top">

**Worked example - TC-003372** (BR6_TS1_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-003372.json](<../../../Full-run-11_Dec/valero_fleet/test_data/TD-TC-003372.json>))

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
        "CardType": "070"
      },
      "AccountNumber": "018016614679819754045276",
      "CardDiscretionaryBlockData": "250197302431169509280362273113051457129085392533097",  // ❌ ACTUAL "250197302431169509280362273113051457129085392533097" → ✅ EXPECTED: Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)  [D-FLD-013]
      "EncryptedPINBlockData": "E312763B6DB57B7C0035FDED1F65CCF84EC3",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "033721",
      "ApprovalNumber": "LG0R9H",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "3355503751",
      "JobNumber": "2636790753",
      "DriverIdentificationNumber": "7923309466",
      "FleetEmployeeNumber": "3839855842",
      "License": "0705845476",
      "JobID": "135571152319",
      "Department": "484188204717",
      "CustomerData": "294039328833",
      "UserID": "842230231354",
      "VehicleID": "45841042",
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

**What is wrong:** Step 1 **Standard Message Data Segment → CardDiscretionaryBlockData**<br>• **Actual** = `250197302431169509280362273113051457129085392533097` ❌<br>• **Expected** = Account Number + Card Discretionary Block Data of at most 37 characters (Track 2) ✅<br>• **Note**: PAN Entry Mode 90: Account Number 24 + Card Discretionary Block Data 51 = 75 characters<br><br>**Check by hand:** [TD-TC-003372.json](<../../../Full-run-11_Dec/valero_fleet/test_data/TD-TC-003372.json>) → `/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData` → [PDF p.371](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=371>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 106 occurrences of D-FLD-013 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>014378943356250176248923325884424178418040809480667</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-003390</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>045634810388384827747986334083899855900359602777141</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-003431, TC-003431 (step 2)</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>084831848271994910428427783839659436448557102920602</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-003523</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>107009700505540339463215034963453857204617879855051</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>13</td><td>TC-003412, TC-003414, TC-003415, TC-003416, TC-003417, TC-003419, TC-003420, TC-003425, TC-003426, TC-003427, TC-003438, TC-003439, TC-003441</td></tr><tr><td>5</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>110629800166219680867561913160925951230429761886628</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-003395, TC-003395 (step 2)</td></tr><tr><td>6</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>121449912458330737806006033687419444670260004292725</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-003522, TC-003522 (step 2)</td></tr><tr><td>7</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>131125565142686697510279097458372202705735111810653</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-003549, TC-003549 (step 2)</td></tr><tr><td>8</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>158947921832529099854812556156395180194124798984438</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-003428</td></tr><tr><td>9</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>167769442485161117152759824221821723658222542244917</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-003519, TC-003519 (step 2), TC-003519 (step 3)</td></tr><tr><td>10</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>169085061448030114872303727230749873079758533787600</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-003512</td></tr><tr><td>11</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>181783227839506225241762164724850572623905548485663</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-003571</td></tr><tr><td>12</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>186013915762511420561851345427365463110008860052455</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-003552, TC-003552 (step 2)</td></tr><tr><td>13</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>188017838675226820514076945795081565618104868111635</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-003510, TC-003510 (step 2)</td></tr><tr><td>14</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>189548413578500780422797177710723037175380152438271</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-003511, TC-003511 (step 2)</td></tr><tr><td>15</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>212593991073686450430003174720722030045166872197492</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-003517</td></tr><tr><td>16</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>250197302431169509280362273113051457129085392533097</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>15</td><td>TC-003372, TC-003374, TC-003375, TC-003376, TC-003377, TC-003379, TC-003380, TC-003386, TC-003387, TC-003388, TC-003389, TC-003393, TC-003394, TC-003403, TC-003405</td></tr><tr><td>17</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>301681319547319038774199757070185697091280751787553</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-003410</td></tr><tr><td>18</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>311038152197545779416606054930782840161624343051584</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-003432, TC-003432 (step 2)</td></tr><tr><td>19</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>313778428189584890410962888278840360811131534888011</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-003568</td></tr><tr><td>20</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>326108531055562017736180774551759315647035146587709</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-003516, TC-003525</td></tr><tr><td>21</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>329320562726727928598611923104360904539530127094035</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-003509, TC-003509 (step 2)</td></tr><tr><td>22</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>341722043574918130536880764558422246887400577583739</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-003406</td></tr><tr><td>23</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>349945769125057362230503777362525643020442713282674</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-003434, TC-003434 (step 2)</td></tr><tr><td>24</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>359422480924857312512189783680868297630005987127173</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-003433 (step 2)</td></tr><tr><td>25</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>408195735238037030702125483618751179647586643540779</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-003507, TC-003507 (step 2)</td></tr><tr><td>26</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>425055787253592884275603252301891130820733168665216</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-003556</td></tr><tr><td>27</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>463790224737651976421715400380327557759385992348137</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-003407</td></tr><tr><td>28</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>469949277765156331954058909407970733419577928719469</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-003505</td></tr><tr><td>29</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>488059131202507513864832547820467861869648772579385</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-003398, TC-003398 (step 2)</td></tr><tr><td>30</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>488572727746352025747936747087758289676451797733909</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-003397 (step 2)</td></tr><tr><td>31</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>554165666130672172646989816531339542888268416706859</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-003508, TC-003508 (step 2), TC-003508 (step 3)</td></tr><tr><td>32</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>570102141132765677520930525944909455158865423665748</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-003506</td></tr><tr><td>33</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>577768057955430275162270239534738036573746682707856</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-003411</td></tr><tr><td>34</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>585046865175428558873186289888880768818666784348213</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-003555, TC-003555 (step 2)</td></tr><tr><td>35</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>636811732825447396137398458648325964471833200861030</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-003409</td></tr><tr><td>36</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>638472331641662470919408243296811749558007432797822</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-003397</td></tr><tr><td>37</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>639415143247288040544368430698503556623551232751417</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-003572</td></tr><tr><td>38</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>665152313525314973761871203405118732359322006494755</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-003520, TC-003520 (step 2)</td></tr><tr><td>39</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>707096596835408883146151218443709139848855165356703</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-003548, TC-003548 (step 2)</td></tr><tr><td>40</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>709874202572493548508347808723142342510941429330399</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-003524, TC-003524 (step 2)</td></tr><tr><td>41</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>747776350770582758571916218366773753097191117053262</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-003550</td></tr><tr><td>42</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>752793331413732070675434203987627393443259819234965</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-003518, TC-003518 (step 2)</td></tr><tr><td>43</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>784559574687736764277638845196015718385345587338690</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-003554, TC-003554 (step 2)</td></tr><tr><td>44</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>812836908245925440242505185179847628186463101388095</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-003408</td></tr><tr><td>45</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>847428517154758128117932451952711713402680543165186</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-003569</td></tr><tr><td>46</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>862030896411953425691895504873431943999340914207069</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-003396, TC-003396 (step 2)</td></tr><tr><td>47</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>867999476778897523746075838973328853321374017557805</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-003547</td></tr><tr><td>48</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>876676237767554236232305447650623526120541247049674</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-003514, TC-003514 (step 2)</td></tr><tr><td>49</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>882603017470606932642219998823202987742130913330951</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-003435</td></tr><tr><td>50</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>895827050920559521270814015014182597556962618521761</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-003399</td></tr><tr><td>51</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>960396200596433175131738624378735091760481586007725</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-003521, TC-003521 (step 2)</td></tr><tr><td>52</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>974873444862172793591758489881389088846987208993301</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-003433</td></tr><tr><td>53</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>997942485846762344976141440402867805410841676808955</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-003553, TC-003557</td></tr></tbody></table>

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

**81 test cases · 81 test data files** (77 positive / 4 negative)<br>**DEV status of these test cases:** `pending_sme` 81 · `needs_client_input` 81 · `requires_review` 81<br>**Example:** **TC-003372**<br>**Test case IDs:** TC-003372, TC-003374..TC-003377, TC-003379..TC-003380, TC-003386..TC-003390, TC-003393..TC-003399, TC-003403, TC-003405..TC-003406, TC-003412, TC-003414..TC-003417, TC-003419..TC-003420, TC-003425..TC-003428, TC-003431..TC-003435, TC-003438..TC-003439, TC-003441..TC-003442, TC-003444..TC-003447, TC-003449..TC-003450, TC-003456..TC-003459, TC-003462..TC-003467, TC-003470..TC-003471, TC-003473..TC-003474, TC-003476..TC-003479, TC-003481..TC-003482, TC-003487..TC-003490, TC-003493..TC-003498, TC-003501..TC-003502, TC-003504<br>

<details><summary>All 81 test cases (ID - name)</summary>

• **TC-003372** (BR6_TS1_TC1) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)<br>• TC-003374 (BR6_TS1_TC2) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved<br>• TC-003375 (BR6_TS1_TC3) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved<br>• TC-003376 (BR6_TS1_TC4) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-003377 (BR6_TS1_TC5) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Customer Name → approved<br>• TC-003379 (BR6_TS1_TC6) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-003380 (BR6_TS1_TC7) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Cardholder Language → approved<br>• TC-003386 (BR6_TS1_TC8) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (US / Canada terminal with the table sent (not validated)) → approved (to confirm)<br>• TC-003387 (BR6_TS1_TC9) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm)<br>• TC-003388 (BR6_TS1_TC10) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved<br>• TC-003389 (BR6_TS1_TC11) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = online_pin → approved<br>• TC-003390 (BR6_TS1_TC12) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fleet Data Segment sent → approved (to confirm)<br>• TC-003393 (BR6_TS1_TC13) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 with the table sent) → approved<br>• TC-003394 (BR6_TS1_TC14) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 without the table) → declined (to confirm)<br>• TC-003395 (BR6_TS1_TC15) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-003396 (BR6_TS1_TC16) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-003397 (BR6_TS1_TC17) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-003398 (BR6_TS1_TC18) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-003399 (BR6_TS1_TC19) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-003403 (BR6_TS1_TC20) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-003405 (BR6_TS1_TC21) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-003406 (BR6_TS1_TC22) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-003412 (BR6_TS2_TC1) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-003414 (BR6_TS2_TC2) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-003415 (BR6_TS2_TC3) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-003416 (BR6_TS2_TC4) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-003417 (BR6_TS2_TC5) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-003419 (BR6_TS2_TC6) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-003420 (BR6_TS2_TC7) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-003425 (BR6_TS2_TC8) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-003426 (BR6_TS2_TC9) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-003427 (BR6_TS2_TC10) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-003428 (BR6_TS2_TC11) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fleet Data Segment sent → approved (to confirm) (support to confirm)<br>• TC-003431 (BR6_TS2_TC12) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-003432 (BR6_TS2_TC13) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-003433 (BR6_TS2_TC14) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-003434 (BR6_TS2_TC15) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-003435 (BR6_TS2_TC16) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-003438 (BR6_TS2_TC17) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-003439 (BR6_TS2_TC18) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-003441 (BR6_TS2_TC19) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-003442 (BR6_TS3_TC1) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-003444 (BR6_TS3_TC2) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-003445 (BR6_TS3_TC3) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-003446 (BR6_TS3_TC4) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-003447 (BR6_TS3_TC5) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-003449 (BR6_TS3_TC6) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-003450 (BR6_TS3_TC7) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-003456 (BR6_TS3_TC8) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-003457 (BR6_TS3_TC9) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-003458 (BR6_TS3_TC10) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-003459 (BR6_TS3_TC11) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Fleet Data Segment sent → approved (to confirm) (support to confirm)<br>• TC-003462 (BR6_TS3_TC12) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with track = 1 → approved (support to confirm)<br>• TC-003463 (BR6_TS3_TC13) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-003464 (BR6_TS3_TC14) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-003465 (BR6_TS3_TC15) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-003466 (BR6_TS3_TC16) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-003467 (BR6_TS3_TC17) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-003470 (BR6_TS3_TC18) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-003471 (BR6_TS3_TC19) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-003473 (BR6_TS3_TC20) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-003474 (BR6_TS4_TC1) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-003476 (BR6_TS4_TC2) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-003477 (BR6_TS4_TC3) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-003478 (BR6_TS4_TC4) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-003479 (BR6_TS4_TC5) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-003481 (BR6_TS4_TC6) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-003482 (BR6_TS4_TC7) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-003487 (BR6_TS4_TC8) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-003488 (BR6_TS4_TC9) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-003489 (BR6_TS4_TC10) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-003490 (BR6_TS4_TC11) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fleet Data Segment sent → approved (to confirm) (support to confirm)<br>• TC-003493 (BR6_TS4_TC12) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)<br>• TC-003494 (BR6_TS4_TC13) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-003495 (BR6_TS4_TC14) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-003496 (BR6_TS4_TC15) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-003497 (BR6_TS4_TC16) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-003498 (BR6_TS4_TC17) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-003501 (BR6_TS4_TC18) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-003502 (BR6_TS4_TC19) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-003504 (BR6_TS4_TC20) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field presence)<br>`D-PRS-002` · High

</td>
<td align="left" valign="top">

**An original purchase request (not a completion of a prior authorization) must not carry an Approval Number.**<br><br>**Why this is a defect:** 2026-5 states that a Purchase Request that includes an Approval Number is considered preauthorized and BUYPASS does not go out for authorization.<br><br>**Effect:** The host treats the purchase as an already-approved completion, so the issuer authorization the test intends to exercise never happens.<br><br>**Fix:** Leave Approval Number empty (keep its Field Separator) on original purchase requests; populate it only on completions and reversals that reference a prior approval.<br><br>**Review:** ❌ confirmed - A new purchase carries an Approval Number, so per Element 5 (p.368) the Purchase Request is treated as preauthorized and is not authorized online.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.368 (13-28)**, 13.2 Element 5 Approval Number: "If it is included in a Purchase Request, then the Purchase Request is considered preauthorized, and BUYPASS does not go out for authorization." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=368>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.545 (G-1)**, Appendix G Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=545>)

</td>
<td align="left" valign="top">

**Worked example - TC-003372** (BR6_TS1_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-003372.json](<../../../Full-run-11_Dec/valero_fleet/test_data/TD-TC-003372.json>))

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
        "CardType": "070"
      },
      "AccountNumber": "018016614679819754045276",
      "CardDiscretionaryBlockData": "250197302431169509280362273113051457129085392533097",
      "EncryptedPINBlockData": "E312763B6DB57B7C0035FDED1F65CCF84EC3",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "033721",
      "ApprovalNumber": "LG0R9H",  // ❌ ACTUAL "LG0R9H" → ✅ EXPECTED: (not populated on an original Purchase request)  [D-PRS-002]
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "3355503751",
      "JobNumber": "2636790753",
      "DriverIdentificationNumber": "7923309466",
      "FleetEmployeeNumber": "3839855842",
      "License": "0705845476",
      "JobID": "135571152319",
      "Department": "484188204717",
      "CustomerData": "294039328833",
      "UserID": "842230231354",
      "VehicleID": "45841042",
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

**What is wrong:** Step 1 **Standard Message Data Segment → ApprovalNumber**<br>• **Actual** = `LG0R9H` ❌<br>• **Expected** = (not populated on an original Purchase request) ✅<br><br>**Check by hand:** [TD-TC-003372.json](<../../../Full-run-11_Dec/valero_fleet/test_data/TD-TC-003372.json>) → `/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber` → [PDF p.368](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=368>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 81 occurrences of D-PRS-002 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>0U1Q4N</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-003431</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>33DC3F</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-003495</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>38J7YS</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-003396</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>3SQMCK</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-003395</td></tr><tr><td>5</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>5BZ1DS</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-003498</td></tr><tr><td>6</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>79HUMN</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-003466</td></tr><tr><td>7</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>9Z92KS</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-003434</td></tr><tr><td>8</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>A5WV75</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-003435</td></tr><tr><td>9</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>BR6NSJ</code></td><td>(not populated on an original Purchase request)</td><td>15</td><td>TC-003442, TC-003444, TC-003445, TC-003446, TC-003447, TC-003449, TC-003450, TC-003456, TC-003457, TC-003458, TC-003459, TC-003462, TC-003470, TC-003471, TC-003473</td></tr><tr><td>10</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>CLMQYC</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-003399</td></tr><tr><td>11</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>EXXMDI</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-003496</td></tr><tr><td>12</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>F1WUXG</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-003494</td></tr><tr><td>13</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>G6MKJY</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-003467</td></tr><tr><td>14</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>H2F7RQ</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-003432</td></tr><tr><td>15</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>JV4DLC</code></td><td>(not populated on an original Purchase request)</td><td>15</td><td>TC-003474, TC-003476, TC-003477, TC-003478, TC-003479, TC-003481, TC-003482, TC-003487, TC-003488, TC-003489, TC-003490, TC-003493, TC-003501, TC-003502, TC-003504</td></tr><tr><td>16</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>L82RP5</code></td><td>(not populated on an original Purchase request)</td><td>14</td><td>TC-003412, TC-003414, TC-003415, TC-003416, TC-003417, TC-003419, TC-003420, TC-003425, TC-003426, TC-003427, TC-003428, TC-003438, TC-003439, TC-003441</td></tr><tr><td>17</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>LG0R9H</code></td><td>(not populated on an original Purchase request)</td><td>17</td><td>TC-003372, TC-003374, TC-003375, TC-003376, TC-003377, TC-003379, TC-003380, TC-003386, TC-003387, TC-003388, TC-003389, TC-003390, TC-003393, TC-003394, TC-003403, TC-003405, TC-003406</td></tr><tr><td>18</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>M3NFH0</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-003398</td></tr><tr><td>19</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>OI3UAJ</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-003433</td></tr><tr><td>20</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>OQLKRS</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-003497</td></tr><tr><td>21</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>RN418Y</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-003397</td></tr><tr><td>22</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>WGOZ6P</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-003463</td></tr><tr><td>23</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>ZF8JVA</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-003465</td></tr><tr><td>24</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>ZW3H16</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-003464</td></tr></tbody></table>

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

**20 test cases · 20 test data files** (20 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 20 · `needs_client_input` 20 · `requires_review` 20<br>**Example:** **TC-003398**<br>**Test case IDs:** TC-003398..TC-003399, TC-003434..TC-003435, TC-003466..TC-003467, TC-003497..TC-003498, TC-003511..TC-003512, TC-003522..TC-003523, TC-003532..TC-003533, TC-003543..TC-003544, TC-003550, TC-003556, TC-003561, TC-003566<br>

<details><summary>All 20 test cases (ID - name)</summary>

• **TC-003398** (BR6_TS1_TC18) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-003399 (BR6_TS1_TC19) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-003434 (BR6_TS2_TC15) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-003435 (BR6_TS2_TC16) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-003466 (BR6_TS3_TC16) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-003467 (BR6_TS3_TC17) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-003497 (BR6_TS4_TC16) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-003498 (BR6_TS4_TC17) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-003511 (BR6_TS5_TC7) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-003512 (BR6_TS5_TC8) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-003522 (BR6_TS6_TC8) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-003523 (BR6_TS6_TC9) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-003532 (BR6_TS7_TC7) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-003533 (BR6_TS7_TC8) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-003543 (BR6_TS8_TC7) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-003544 (BR6_TS8_TC8) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-003550 (BR6_TS9_TC6) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-003556 (BR6_TS10_TC4) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-003561 (BR6_TS11_TC4) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-003566 (BR6_TS12_TC4) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 105 Totals data)<br>`D-TOT-010` · High

</td>
<td align="left" valign="top">

**Every Totals Request carries the merchant's totals password: up to six digits, right-aligned with spaces when shorter.**<br><br>**Why this is a defect:** ATL105 2026-5 states that the password is required for a totals request and is matched against the password in the merchant profile at BUYPASS.<br><br>**Effect:** Without the password the host cannot match the merchant profile, so the approved totals the test expects cannot be returned.<br><br>**Fix:** Populate Password with the merchant profile password, right-aligned with spaces to six characters.<br><br>**Review:** ❌ confirmed - The Totals Request has no Password although Element 65 (p.396) requires it for a totals request.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.396 (13-56)**, 13.2 Element 65 Password: "Password required for totals request or electronic mail request. This is matched against the password defined in the merchant's profile at BUYPASS. If entry is less than six characters long, right-align the entry using spaces." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=396>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.77 (9-13)**, 9.3 Host Totals: "When requesting host totals, the device displays a prompt for entering a password and date. The password must match the data in the BUYPASS merchant profile that is obtained via a Table Load." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=77>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.235 (12-18)**, 12.6 Totals Data Segment: "7 65 Password 6 C Identifies the end-of-day function's password." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=235>)

</td>
<td align="left" valign="top">

**Worked example - TC-003398** (BR6_TS1_TC18) · Positive · running_total<br>**Name:** *BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request; step 2 reversal (Transaction Type 8, entry mode 90) → Financial Transaction Request; step 3 totals (Transaction Type None, entry mode None) → Totals Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-003398.step1.purchase.json](<../../../Full-run-11_Dec/valero_fleet/test_data/TD-TC-003398.step1.purchase.json>))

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
        "CardType": "070"
      },
      "AccountNumber": "223204173694732824138355",
      "CardDiscretionaryBlockData": "488059131202507513864832547820467861869648772579385",
      "EncryptedPINBlockData": "AC7DEFD3755EF9CEB801D96222FA454AF60C",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "033981",
      "ApprovalNumber": "M3NFH0",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "0993606090",
      "JobNumber": "5004948265",
      "DriverIdentificationNumber": "0317418989",
      "FleetEmployeeNumber": "7831588870",
      "License": "0420509154",
      "JobID": "181268040745",
      "Department": "359154949518",
      "CustomerData": "495121935219",
      "UserID": "899774599179",
      "VehicleID": "21397942",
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

<br>**Step 2 - reversal - Financial Transaction Request** ([TD-TC-003398.step2.reversal.json](<../../../Full-run-11_Dec/valero_fleet/test_data/TD-TC-003398.step2.reversal.json>))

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
        "CardType": "070"
      },
      "AccountNumber": "223204173694732824138355",
      "CardDiscretionaryBlockData": "488059131202507513864832547820467861869648772579385",
      "EncryptedPINBlockData": "1E59C160817BD74517D1FD498B78B5DBF2BC",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "033981",
      "ApprovalNumber": "GMVRPM",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "4431414466",
      "JobNumber": "8836728059",
      "DriverIdentificationNumber": "5884063116",
      "FleetEmployeeNumber": "9787597441",
      "License": "9453778918",
      "JobID": "572571441377",
      "Department": "533117902455",
      "CustomerData": "454905197633",
      "UserID": "919669386937",
      "VehicleID": "61896202",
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

<br>**Step 3 - totals - Totals Request** ([TD-TC-003398.step3.totals.json](<../../../Full-run-11_Dec/valero_fleet/test_data/TD-TC-003398.step3.totals.json>))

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
      "HardwareVersion": "2L8M6SBA",
      "SoftwareVersion": "UCYFT4M9",
      "FirmwareVersion": "9B2DJ5ZM",
      "SequenceNumber": "033982",
      "CurrencyCode": "840",
      "GrandTotal": "00000000"
    }
  }
}
```

**What is wrong:** Step 3 **Totals Data Segment → Password**<br>• **Actual** = `(empty)` ❌<br>• **Expected** = merchant password: up to 6 digits, right-aligned with spaces to 6 ✅<br>• **Note**: Password is required for a Totals Request<br><br>**Check by hand:** [TD-TC-003398.step3.totals.json](<../../../Full-run-11_Dec/valero_fleet/test_data/TD-TC-003398.step3.totals.json>) → `/Totals Request/Totals Data Segment/Password` → [PDF p.396](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=396>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 20 occurrences of D-TOT-010 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Totals Request/Totals Data Segment/Password</code></td><td><code>(empty)</code></td><td>merchant password: up to 6 digits, right-aligned with spaces to 6</td><td>20</td><td>TC-003398 (step 3), TC-003399 (step 2), TC-003434 (step 3), TC-003435 (step 2), TC-003466 (step 3), TC-003467 (step 2), TC-003497 (step 3), TC-003498 (step 2), TC-003511 (step 3), TC-003512 (step 2), TC-003522 (step 3), TC-003523 (step 2), TC-003532 (step 3), TC-003533 (step 2), TC-003543 (step 3), TC-003544 (step 2), TC-003550 (step 2), TC-003556 (step 2), TC-003561 (step 2), TC-003566 (step 2)</td></tr></tbody></table>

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

**8 test cases · 8 test data files** (8 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 8 · `needs_client_input` 8 · `requires_review` 8<br>**Example:** **TC-003396**<br>**Test case IDs:** TC-003396..TC-003397, TC-003432..TC-003433, TC-003464..TC-003465, TC-003495..TC-003496<br>

<details><summary>All 8 test cases (ID - name)</summary>

• **TC-003396** (BR6_TS1_TC16) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-003397 (BR6_TS1_TC17) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-003432 (BR6_TS2_TC13) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-003433 (BR6_TS2_TC14) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-003464 (BR6_TS3_TC14) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-003465 (BR6_TS3_TC15) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-003495 (BR6_TS4_TC14) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-003496 (BR6_TS4_TC15) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 102 Product Code data)<br>`D-PRD-008` · High

</td>
<td align="left" valign="top">

**The Product Amounts in the Product Code Data Segment, with negative codes subtracted, add up to the sum of Fuel Purchase Amount, Nonfuel Amount, Tax Amount and Cash Amount in the Standard Message Data Segment.**<br><br>**Why this is a defect:** ATL105 2026-5 requires the total of product amounts in the segment to equal the total of the fuel, nonfuel, tax and cash amounts in the Standard Message Data Segment.<br><br>**Effect:** The request contradicts itself, so the host can reject it and the transaction amount under test is not the one described by the product data.<br><br>**Fix:** Align the product lines with the Standard Message amounts so that both totals are equal.<br><br>**Review:** ❌ confirmed - On follow-up steps the DEV fills Nonfuel Amount and the single Product Amount from the same response value (runtime link, provisional) but keeps Fuel Purchase, Tax and Cash Amount at the literal value 1, so the product total is 3 short of the Segment 100 total whatever the response value is (p.229).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.229 (12-12)**, 12.3 Product Code Data Segment: "The total of product amounts in the segment must equal the total of the amounts [Element No. 41 (Fuel Purchase Amount), Element No. 58 (Nonfuel Amount), Element No. 99 (Tax Amount) and Element No. 17 (Cash Amount)] in the Standard Message Data Segment (Data Segment No. 100)." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=229>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.230 (12-13)**, 12.3 Product Code Data Segment: "5 77 Product Code 3 R Identifies the type of product sold or applicable discounts and/or coupons (negative Product Codes)." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=230>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.543 (F-21)**, Appendix F. Valid Payment Systems Product Codes: "Negative Codes (Code Nos. 900-949)" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=543>)

</td>
<td align="left" valign="top">

**Worked example - TC-003396** (BR6_TS1_TC16) · Positive · valid_flow<br>**Name:** *BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request; step 2 void (Transaction Type 8, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-003396.step1.purchase.json](<../../../Full-run-11_Dec/valero_fleet/test_data/TD-TC-003396.step1.purchase.json>))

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
        "CardType": "070"
      },
      "AccountNumber": "567796394190547213241274",
      "CardDiscretionaryBlockData": "862030896411953425691895504873431943999340914207069",
      "EncryptedPINBlockData": "C1534B2CC6CAAFB3F5AAD2C41E1FCDFFFD51",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "033961",
      "ApprovalNumber": "38J7YS",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "1236325154",
      "JobNumber": "1589976164",
      "DriverIdentificationNumber": "9762781359",
      "FleetEmployeeNumber": "6318235570",
      "License": "3152152994",
      "JobID": "276546864300",
      "Department": "922377046192",
      "CustomerData": "702771927715",
      "UserID": "026602147987",
      "VehicleID": "00952340",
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

<br>**Step 2 - void - Financial Transaction Request** ([TD-TC-003396.step2.void.json](<../../../Full-run-11_Dec/valero_fleet/test_data/TD-TC-003396.step2.void.json>))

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
        "CardType": "070"
      },
      "AccountNumber": "567796394190547213241274",
      "CardDiscretionaryBlockData": "862030896411953425691895504873431943999340914207069",
      "EncryptedPINBlockData": "E51A00079272540F4175C215F9DD985A3A2D",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "750",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "033961",
      "ApprovalNumber": "27ZHDA",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "5748335536",
      "JobNumber": "3038891628",
      "DriverIdentificationNumber": "5791206004",
      "FleetEmployeeNumber": "8976330061",
      "License": "7603667899",
      "JobID": "292434306513",
      "Department": "862474488366",
      "CustomerData": "641245922894",
      "UserID": "056298249721",
      "VehicleID": "11805896",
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

**What is wrong:** Step 2 **Product Code Data Segment → ProductAmount**<br>• **Actual** = `750` ❌<br>• **Expected** = 753 ✅<br>• **Note**: sum of product amounts 750 vs Segment 100 FuelPurchaseAmount=1 + NonfuelAmount=750 + TaxAmount=1 + CashAmount=1 = 753; the runtime-linked amounts are filled from the same response value on both sides and cancel out, so the request is off by -3 whatever that value is<br><br>**Check by hand:** [TD-TC-003396.step2.void.json](<../../../Full-run-11_Dec/valero_fleet/test_data/TD-TC-003396.step2.void.json>) → `/Financial Transaction Request/Product Code Data Segment/ProductAmount` → [PDF p.229](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=229>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 8 occurrences of D-PRD-008 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Product Code Data Segment/ProductAmount</code></td><td><code>750</code></td><td>753</td><td>8</td><td>TC-003396 (step 2), TC-003397 (step 2), TC-003432 (step 2), TC-003433 (step 2), TC-003464 (step 2), TC-003465 (step 2), TC-003495 (step 2), TC-003496 (step 2)</td></tr></tbody></table>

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

**4 test cases · 4 test data files** (4 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 4 · `needs_client_input` 4 · `requires_review` 4<br>**Example:** **TC-003405**<br>**Test case IDs:** TC-003405, TC-003441, TC-003473, TC-003504<br>

<details><summary>All 4 test cases (ID - name)</summary>

• **TC-003405** (BR6_TS1_TC21) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-003441 (BR6_TS2_TC19) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-003473 (BR6_TS3_TC20) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-003504 (BR6_TS4_TC20) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-002` · High

</td>
<td align="left" valign="top">

**Each repetition's Variable Information Length must be exactly three digits equal to the number of characters of the Variable Information that follows it (for example 003 for a 3-character value).**<br><br>**Why this is a defect:** 2026-5 defines Element 112 as a fixed 3-byte field identifying the length of Variable Information (Element 113), and Segment 111 has no Field Separators between elements or repetitions, so the host finds each table's end only through this length.<br><br>**Effect:** A wrong or non-numeric length makes the host read too many or too few characters, so this table and every following table are misparsed and the request is rejected or processed with corrupted data.<br><br>**Fix:** Set Variable Information Length to the zero-padded character count of the Variable Information in the same repetition; never leave a placeholder there, because the length follows from the data. Then recompute the Segment Length.<br><br>**Review:** ❌ confirmed - Variable Information Length differs from the length of its own Variable Information (e.g. 002 for 4 characters).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.425 (13-85)**, 13.2 Element 112 Variable Information Length: "Identifies the length of Variable Information (Element No. 113) in the Variable Information Data Segment." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=425>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.425 (13-85)**, 13.2 Element 112 Variable Information Length: "Fixed length of 3 bytes" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=425>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.246 (12-29)**, 12.10 Variable Information Data Segment: "There is a Field Separator between Field Nos. 1 and 2 and between Field No. 2 and Variable Information Section.  Field Separators are not between the elements in Variable Information Section.  Field Separators are not between repetitions of Variable Information Section.  A Field Separator follows the final Variable Information Section." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=246>)

</td>
<td align="left" valign="top">

**Worked example - TC-003405** (BR6_TS1_TC21) · Positive · response_check<br>**Name:** *BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-003405.json](<../../../Full-run-11_Dec/valero_fleet/test_data/TD-TC-003405.json>))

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
        "CardType": "070"
      },
      "AccountNumber": "018016614679819754045276",
      "CardDiscretionaryBlockData": "250197302431169509280362273113051457129085392533097",
      "EncryptedPINBlockData": "E312763B6DB57B7C0035FDED1F65CCF84EC3",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "034051",
      "ApprovalNumber": "LG0R9H",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "3355503751",
      "JobNumber": "2636790753",
      "DriverIdentificationNumber": "7923309466",
      "FleetEmployeeNumber": "3839855842",
      "License": "0705845476",
      "JobID": "135571152319",
      "Department": "484188204717",
      "CustomerData": "294039328833",
      "UserID": "842230231354",
      "VehicleID": "45841042",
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
          "VariableInformation": "8548"
        }
      ]
    }
  }
}
```

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformationLength**<br>• **Actual** = `002` ❌<br>• **Expected** = 004 ✅<br>• **Corrected value** = `004`<br>• **Note**: Table 004: Variable Information has 4 character(s)<br><br>**Check by hand:** [TD-TC-003405.json](<../../../Full-run-11_Dec/valero_fleet/test_data/TD-TC-003405.json>) → `/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformationLength` → [PDF p.425](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=425>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 4 occurrences of D-VI-002 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformationLength</code></td><td><code>002</code></td><td>004</td><td>4</td><td>TC-003405, TC-003441, TC-003473, TC-003504</td></tr></tbody></table>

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

**1 test cases · 1 test data files** (1 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 1 · `needs_client_input` 1 · `requires_review` 1<br>**Example:** **TC-003493**<br>**Test case IDs:** TC-003493<br>

<details><summary>All 1 test cases (ID - name)</summary>

• **TC-003493** (BR6_TS4_TC12) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Message structure / Segment Length)<br>`D-MSG-008` · High

</td>
<td align="left" valign="top">

**Field 1 of Data Segment No. 123 is the required Segment Type with the fixed value 123.**<br><br>**Why this is a defect:** 2026-5 defines Segment Type as required (R) with the fixed value 123 for the NFC Payment Tokenization Data Segment; an empty Segment Type does not identify the segment.<br><br>**Effect:** The host cannot recognise the segment, so the tokenization data is ignored or the request is rejected as malformed.<br><br>**Fix:** Set Segment Type to 123 and recompute the Segment Length.<br><br>**Review:** ❌ confirmed - The NFC Payment Tokenization Data Segment is sent with an empty Segment Type; p.267 defines Segment Type as required with the fixed value 123.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.267 (12-50)**, 12.19 NFC Payment Tokenization Data Segment: "This section describes Data Segment No. 123, NFC Payment Tokenization Data Segment" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.267 (12-50)**, 12.19 NFC Payment Tokenization Data Segment: "Identifies the type of data segment being formatted." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.267 (12-50)**, 12.19 NFC Payment Tokenization Data Segment: "Fixed value:  123" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)

</td>
<td align="left" valign="top">

**Worked example - TC-003493** (BR6_TS4_TC12) · Positive · decision_table<br>**Name:** *BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)*<br>**Test case design:** PURCHASE / CONTACTLESS_MOBILE; step 1 purchase (Transaction Type 0, entry mode 82) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-003493.json](<../../../Full-run-11_Dec/valero_fleet/test_data/TD-TC-003493.json>))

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
        "CardType": "070"
      },
      "AccountNumber": "285123263233670002755527",
      "CardDiscretionaryBlockData": "327799876226078380011452685200925075064010071855569",
      "EncryptedPINBlockData": "8D3A66C541A29488CF8245E38C9E1C9D2123",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "034931",
      "ApprovalNumber": "JV4DLC",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "8513933425",
      "JobNumber": "9874829516",
      "DriverIdentificationNumber": "2191081531",
      "FleetEmployeeNumber": "4319589643",
      "License": "4290584032",
      "JobID": "042959004808",
      "Department": "074394749208",
      "CustomerData": "826303305650",
      "UserID": "037690731071",
      "VehicleID": "65885584",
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
      "TokenPANSuffix": "5994",
      "CryptogramTokenData": "",
      "SafeKeyData": "",
      "SafeKeyResponse": "",
      "TAVVCryptogram": "",
      "TAVVResultCode": ""
    }
  }
}
```

**What is wrong:** Step 1 **NFC Payment Tokenization Data Segment → SegmentType**<br>• **Actual** = `(empty)` ❌<br>• **Expected** = 123 ✅<br>• **Corrected value** = `123`<br>• **Note**: NFC Payment Tokenization Data Segment (Data Segment No. 123)<br><br>**Check by hand:** [TD-TC-003493.json](<../../../Full-run-11_Dec/valero_fleet/test_data/TD-TC-003493.json>) → `/Financial Transaction Request/NFC Payment Tokenization Data Segment/SegmentType` → [PDF p.267](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 1 occurrences of D-MSG-008 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/NFC Payment Tokenization Data Segment/SegmentType</code></td><td><code>(empty)</code></td><td>123</td><td>1</td><td>TC-003493</td></tr></tbody></table>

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

**8 test cases · 0 test data files** (8 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 8 · `needs_client_input` 8 · `requires_review` 8<br>**Example:** **TC-003548**<br>**Test case IDs:** TC-003548..TC-003549, TC-003554..TC-003555, TC-003559..TC-003560, TC-003564..TC-003565<br>

<details><summary>All 8 test cases (ID - name)</summary>

• **TC-003548** (BR6_TS9_TC4) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved<br>• TC-003549 (BR6_TS9_TC5) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved<br>• TC-003554 (BR6_TS10_TC2) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved (support to confirm)<br>• TC-003555 (BR6_TS10_TC3) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved (support to confirm)<br>• TC-003559 (BR6_TS11_TC2) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved (support to confirm)<br>• TC-003560 (BR6_TS11_TC3) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved (support to confirm)<br>• TC-003564 (BR6_TS12_TC2) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved (support to confirm)<br>• TC-003565 (BR6_TS12_TC3) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test design defect**<br>(Follow-on / lifecycle step)<br>`D-LIF-013` · High

</td>
<td align="left" valign="top">

**A Cancellation (S) and a preauthorized completion must follow an Authorization Only (3, 5 or B); a purchase reversal or void (8) a purchase or completion; a mail/phone reversal (C) a mail/phone purchase; a void of merchandise return (U) a merchandise return.**<br><br>**Why this is a defect:** ATL105 2026-5 Appendix G and the Authorization Only Reversal rules define which original each follow-up type cancels, reverses or completes.<br><br>**Effect:** The host cannot apply the follow-up to the original, so the flow is not a valid lifecycle.<br><br>**Fix:** Use the follow-up transaction type that matches the original (S for authorizations, 8 for purchases, C for mail/phone purchases, U for returns).<br><br>**Review:** ❌ confirmed - A follow-up references an original of the wrong type (e.g. Purchase Reversal 8 after a Merchandise Return 7, whose void is type U per Appendix G).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.546 (G-2)**, Appendix G Valid Transaction Type Codes: "Cancels a stored value card, credit Authorization Only transaction, and debit Authorization Only transaction." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=546>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.409 (13-69)**, 13.2 Element 86 Sequence Number: "The Authorization Only Reversal transaction enables a merchant to reverse the following credit card transactions within required timeframes: POS Authorization Only [Transaction Type code “3”]); POS Mail/Phone Authorization Only [Transaction Type code “B”]); and CAT Authorization Only [Transaction Type code “5”])." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=409>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.409 (13-69)**, 13.2 Element 86 Sequence Number: "In the case of a preauthorized transaction, the Sequence Number in the Purchase/Capture is the same Sequence Number as in the transaction’s Authorization Only request." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=409>)

</td>
<td align="left" valign="top">

**Worked example - TC-003548** (BR6_TS9_TC4) · Positive · valid_flow<br>**Name:** *BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved*<br>**Test case design:** RETURN / MAGSTRIPE; step 1 return (Transaction Type 7, entry mode 90) → Financial Transaction Request; step 2 reversal (Transaction Type 8, entry mode 90) → Financial Transaction Request<br>**Test case record (test_cases.jsonl → /tx_legs/1):**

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

<br>**Step 1 - return - Financial Transaction Request** ([TD-TC-003548.step1.return.json](<../../../Full-run-11_Dec/valero_fleet/test_data/TD-TC-003548.step1.return.json>))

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
        "CardType": "070"
      },
      "AccountNumber": "697538186111073302248671",
      "CardDiscretionaryBlockData": "707096596835408883146151218443709139848855165356703",
      "EncryptedPINBlockData": "BAF1564B53E67E03EA7D0D312A49DB9B6E58",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "035481",
      "ApprovalNumber": "RKKHFO",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "7197690111",
      "JobNumber": "1621878295",
      "DriverIdentificationNumber": "8533104014",
      "FleetEmployeeNumber": "5028823246",
      "License": "4256495976",
      "JobID": "083539978677",
      "Department": "605441253162",
      "CustomerData": "044489983659",
      "UserID": "613968661755",
      "VehicleID": "47274340",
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

<br>**Step 2 - reversal - Financial Transaction Request** ([TD-TC-003548.step2.reversal.json](<../../../Full-run-11_Dec/valero_fleet/test_data/TD-TC-003548.step2.reversal.json>))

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
        "CardType": "070"
      },
      "AccountNumber": "697538186111073302248671",
      "CardDiscretionaryBlockData": "707096596835408883146151218443709139848855165356703",
      "EncryptedPINBlockData": "65797D87BD06E45BD2B3CE24F81C364A8522",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "035481",
      "ApprovalNumber": "G41G21",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "0099293761",
      "JobNumber": "2614239790",
      "DriverIdentificationNumber": "1867726854",
      "FleetEmployeeNumber": "3907955909",
      "License": "0699239080",
      "JobID": "972451344483",
      "Department": "453286691752",
      "CustomerData": "107065423828",
      "UserID": "514482361815",
      "VehicleID": "28020772",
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

**What is wrong:** `/tx_legs/1/code`<br>• **Actual** = `reversal/void 8 (Purchase reversal) at step 2 follows step 1 7 (Merchandise return)` ❌<br>• **Expected** = reversal/void of a Purchase/Capture (0, 4 or 6) or a preauthorized completion ✅<br>• **Note**: follow-up type does not match its original<br><br>**Check by hand:** [test_cases.jsonl](<../../../Full-run-11_Dec/valero_fleet/test_cases/test_cases.jsonl>) → `/tx_legs/1/code` → [PDF p.546](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=546>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 8 occurrences of D-LIF-013 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/tx_legs/1/code</code></td><td><code>reversal/void 8 (Purchase reversal) at step 2 follows step 1 7 (Merchandise return)</code></td><td>reversal/void of a Purchase/Capture (0, 4 or 6) or a preauthorized completion</td><td>8</td><td>TC-003548 (step 2), TC-003549 (step 2), TC-003554 (step 2), TC-003555 (step 2), TC-003559 (step 2), TC-003560 (step 2), TC-003564 (step 2), TC-003565 (step 2)</td></tr></tbody></table>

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

**145 test cases · 190 test data files** (130 positive / 15 negative)<br>**DEV status of these test cases:** `pending_sme` 145 · `needs_client_input` 145 · `requires_review` 145<br>**Example:** **TC-003372**<br>**Test case IDs:** TC-003372, TC-003374..TC-003377, TC-003379..TC-003380, TC-003386..TC-003390, TC-003393..TC-003399, TC-003403, TC-003405..TC-003412, TC-003414..TC-003417, TC-003419..TC-003420, TC-003425..TC-003428, TC-003431..TC-003435, TC-003438..TC-003439, TC-003441..TC-003442, TC-003444..TC-003447, TC-003449..TC-003450, TC-003456..TC-003459, TC-003462..TC-003467, TC-003470..TC-003471, TC-003473..TC-003474, TC-003476..TC-003479, TC-003481..TC-003482, TC-003487..TC-003490, TC-003493..TC-003498, TC-003501..TC-003502, TC-003504..TC-003512, TC-003514, TC-003516..TC-003533, TC-003535..TC-003550, TC-003552..TC-003567<br>

<details><summary>All 145 test cases (ID - name)</summary>

• **TC-003372** (BR6_TS1_TC1) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)<br>• TC-003374 (BR6_TS1_TC2) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved<br>• TC-003375 (BR6_TS1_TC3) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved<br>• TC-003376 (BR6_TS1_TC4) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-003377 (BR6_TS1_TC5) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Customer Name → approved<br>• TC-003379 (BR6_TS1_TC6) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-003380 (BR6_TS1_TC7) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Cardholder Language → approved<br>• TC-003386 (BR6_TS1_TC8) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (US / Canada terminal with the table sent (not validated)) → approved (to confirm)<br>• TC-003387 (BR6_TS1_TC9) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm)<br>• TC-003388 (BR6_TS1_TC10) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved<br>• TC-003389 (BR6_TS1_TC11) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = online_pin → approved<br>• TC-003390 (BR6_TS1_TC12) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fleet Data Segment sent → approved (to confirm)<br>• TC-003393 (BR6_TS1_TC13) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 with the table sent) → approved<br>• TC-003394 (BR6_TS1_TC14) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 without the table) → declined (to confirm)<br>• TC-003395 (BR6_TS1_TC15) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-003396 (BR6_TS1_TC16) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-003397 (BR6_TS1_TC17) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-003398 (BR6_TS1_TC18) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-003399 (BR6_TS1_TC19) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-003403 (BR6_TS1_TC20) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-003405 (BR6_TS1_TC21) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-003406 (BR6_TS1_TC22) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-003407 (BR6_TS1_TC23) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-003408 (BR6_TS1_TC24) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Time-out Reversal (support to confirm) → outcome awaits SME<br>• TC-003409 (BR6_TS1_TC25) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → outcome awaits SME<br>• TC-003410 (BR6_TS1_TC26) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Balance Inquiry (support to confirm) → outcome awaits SME<br>• TC-003411 (BR6_TS1_TC27) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME<br>• TC-003412 (BR6_TS2_TC1) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-003414 (BR6_TS2_TC2) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-003415 (BR6_TS2_TC3) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-003416 (BR6_TS2_TC4) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-003417 (BR6_TS2_TC5) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-003419 (BR6_TS2_TC6) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-003420 (BR6_TS2_TC7) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-003425 (BR6_TS2_TC8) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-003426 (BR6_TS2_TC9) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-003427 (BR6_TS2_TC10) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-003428 (BR6_TS2_TC11) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fleet Data Segment sent → approved (to confirm) (support to confirm)<br>• TC-003431 (BR6_TS2_TC12) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-003432 (BR6_TS2_TC13) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-003433 (BR6_TS2_TC14) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-003434 (BR6_TS2_TC15) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-003435 (BR6_TS2_TC16) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-003438 (BR6_TS2_TC17) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-003439 (BR6_TS2_TC18) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-003441 (BR6_TS2_TC19) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-003442 (BR6_TS3_TC1) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-003444 (BR6_TS3_TC2) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-003445 (BR6_TS3_TC3) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-003446 (BR6_TS3_TC4) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-003447 (BR6_TS3_TC5) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-003449 (BR6_TS3_TC6) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-003450 (BR6_TS3_TC7) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-003456 (BR6_TS3_TC8) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-003457 (BR6_TS3_TC9) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-003458 (BR6_TS3_TC10) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-003459 (BR6_TS3_TC11) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Fleet Data Segment sent → approved (to confirm) (support to confirm)<br>• TC-003462 (BR6_TS3_TC12) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with track = 1 → approved (support to confirm)<br>• TC-003463 (BR6_TS3_TC13) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-003464 (BR6_TS3_TC14) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-003465 (BR6_TS3_TC15) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-003466 (BR6_TS3_TC16) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-003467 (BR6_TS3_TC17) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-003470 (BR6_TS3_TC18) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-003471 (BR6_TS3_TC19) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-003473 (BR6_TS3_TC20) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-003474 (BR6_TS4_TC1) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-003476 (BR6_TS4_TC2) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-003477 (BR6_TS4_TC3) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-003478 (BR6_TS4_TC4) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-003479 (BR6_TS4_TC5) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-003481 (BR6_TS4_TC6) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-003482 (BR6_TS4_TC7) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-003487 (BR6_TS4_TC8) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-003488 (BR6_TS4_TC9) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-003489 (BR6_TS4_TC10) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-003490 (BR6_TS4_TC11) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fleet Data Segment sent → approved (to confirm) (support to confirm)<br>• TC-003493 (BR6_TS4_TC12) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)<br>• TC-003494 (BR6_TS4_TC13) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-003495 (BR6_TS4_TC14) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-003496 (BR6_TS4_TC15) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-003497 (BR6_TS4_TC16) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-003498 (BR6_TS4_TC17) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-003501 (BR6_TS4_TC18) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-003502 (BR6_TS4_TC19) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-003504 (BR6_TS4_TC20) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-003505 (BR6_TS5_TC1) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm)<br>• TC-003506 (BR6_TS5_TC2) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only with Fleet Data Segment sent → approved (to confirm)<br>• TC-003507 (BR6_TS5_TC3) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved<br>• TC-003508 (BR6_TS5_TC4) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-003509 (BR6_TS5_TC5) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm)<br>• TC-003510 (BR6_TS5_TC6) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm)<br>• TC-003511 (BR6_TS5_TC7) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-003512 (BR6_TS5_TC8) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-003514 (BR6_TS5_TC9) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-003516 (BR6_TS6_TC2) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) (support to confirm)<br>• TC-003517 (BR6_TS6_TC3) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Fleet Data Segment sent → approved (to confirm) (support to confirm)<br>• TC-003518 (BR6_TS6_TC4) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-003519 (BR6_TS6_TC5) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-003520 (BR6_TS6_TC6) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-003521 (BR6_TS6_TC7) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-003522 (BR6_TS6_TC8) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-003523 (BR6_TS6_TC9) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-003524 (BR6_TS6_TC10) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-003525 (BR6_TS6_TC11) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-003526 (BR6_TS7_TC1) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Manual / Keyed Authorization Only → approved (to confirm) (support to confirm)<br>• TC-003527 (BR6_TS7_TC2) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Manual / Keyed Authorization Only with Fleet Data Segment sent → approved (to confirm) (support to confirm)<br>• TC-003528 (BR6_TS7_TC3) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-003529 (BR6_TS7_TC4) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-003530 (BR6_TS7_TC5) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-003531 (BR6_TS7_TC6) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-003532 (BR6_TS7_TC7) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-003533 (BR6_TS7_TC8) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-003535 (BR6_TS7_TC9) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-003536 (BR6_TS7_TC10) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Manual / Keyed Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-003537 (BR6_TS8_TC1) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (to confirm) (support to confirm)<br>• TC-003538 (BR6_TS8_TC2) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Fleet Data Segment sent → approved (to confirm) (support to confirm)<br>• TC-003539 (BR6_TS8_TC3) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-003540 (BR6_TS8_TC4) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-003541 (BR6_TS8_TC5) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-003542 (BR6_TS8_TC6) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-003543 (BR6_TS8_TC7) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-003544 (BR6_TS8_TC8) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-003545 (BR6_TS8_TC9) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-003546 (BR6_TS8_TC10) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-003547 (BR6_TS9_TC3) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm)<br>• TC-003548 (BR6_TS9_TC4) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved<br>• TC-003549 (BR6_TS9_TC5) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved<br>• TC-003550 (BR6_TS9_TC6) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-003552 (BR6_TS9_TC7) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return (not supported for this card) → declined (to confirm)<br>• TC-003553 (BR6_TS10_TC1) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-003554 (BR6_TS10_TC2) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved (support to confirm)<br>• TC-003555 (BR6_TS10_TC3) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved (support to confirm)<br>• TC-003556 (BR6_TS10_TC4) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-003557 (BR6_TS10_TC5) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-003558 (BR6_TS11_TC1) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-003559 (BR6_TS11_TC2) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved (support to confirm)<br>• TC-003560 (BR6_TS11_TC3) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved (support to confirm)<br>• TC-003561 (BR6_TS11_TC4) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-003562 (BR6_TS11_TC5) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-003563 (BR6_TS12_TC1) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-003564 (BR6_TS12_TC2) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved (support to confirm)<br>• TC-003565 (BR6_TS12_TC3) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved (support to confirm)<br>• TC-003566 (BR6_TS12_TC4) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-003567 (BR6_TS12_TC5) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 102 Product Code data)<br>`D-PRD-009` · Medium

</td>
<td align="left" valign="top">

**Without discount, coupon or other negative product codes, the Product Amounts of the fuel product codes add up to the Fuel Purchase Amount in the Standard Message Data Segment.**<br><br>**Why this is a defect:** ATL105 2026-5 defines Fuel Purchase Amount as the total dollar amount of all fuel sold in the transaction and derives it from the sum of fuel products in Product Amount; Appendix F identifies the fuel codes.<br><br>**Effect:** The two segments disagree about how much fuel was sold, so fuel and nonfuel processing cannot be verified and the product data does not describe the transaction.<br><br>**Fix:** Make the product lines mirror the Standard Message amounts (fuel codes for the fuel amount, other codes for the other amounts) or correct the Fuel Purchase Amount.<br><br>**Review:** ❌ confirmed - The fuel product line carries the whole sale while Segment 100 Fuel Purchase Amount is a token value (Element 41, p.385).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.385 (13-45)**, 13.2 Element 41 Fuel Purchase Amount: "Identifies the total dollar amount of all fuel sold for this transaction." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=385>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.385 (13-45)**, 13.2 Element 41 Fuel Purchase Amount: "For a transaction involving only a fuel purchase and discounts and/or coupons, this amount is the net amount derived by subtracting the discount and/or coupon amount from the sum of fuel products in Product Amount (No. 76)." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=385>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.523 (F-1)**, Appendix F. Valid Payment Systems Product Codes: "Motor fuel codes (Code Nos. 001-099) Automotive product/service codes (Code Nos. 100-149) Aviation fuel codes (Code Nos. 150-174) Aviation product/service codes (Code Nos. 175-224) Marine fuel codes (Code Nos. 225-249) Marine product/service codes (Code Nos. 250-299) Other fuel codes (Code Nos. 300-399)" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=523>)

</td>
<td align="left" valign="top">

**Worked example - TC-003372** (BR6_TS1_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-003372.json](<../../../Full-run-11_Dec/valero_fleet/test_data/TD-TC-003372.json>))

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
        "CardType": "070"
      },
      "AccountNumber": "018016614679819754045276",
      "CardDiscretionaryBlockData": "250197302431169509280362273113051457129085392533097",
      "EncryptedPINBlockData": "E312763B6DB57B7C0035FDED1F65CCF84EC3",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "033721",
      "ApprovalNumber": "LG0R9H",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "3355503751",
      "JobNumber": "2636790753",
      "DriverIdentificationNumber": "7923309466",
      "FleetEmployeeNumber": "3839855842",
      "License": "0705845476",
      "JobID": "135571152319",
      "Department": "484188204717",
      "CustomerData": "294039328833",
      "UserID": "842230231354",
      "VehicleID": "45841042",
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

**What is wrong:** Step 1 **Product Code Data Segment → ProductAmount**<br>• **Actual** = `1503` ❌<br>• **Expected** = 1 ✅<br>• **Note**: fuel product codes 001 total 1503; Segment 100 Fuel Purchase Amount 1; Segment 100 total 1503<br><br>**Check by hand:** [TD-TC-003372.json](<../../../Full-run-11_Dec/valero_fleet/test_data/TD-TC-003372.json>) → `/Financial Transaction Request/Product Code Data Segment/ProductAmount` → [PDF p.385](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=385>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 190 occurrences of D-PRD-009 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Product Code Data Segment/ProductAmount</code></td><td><code>1503</code></td><td>1</td><td>182</td><td>TC-003372, TC-003374, TC-003375, TC-003376, TC-003377, TC-003379, TC-003380, TC-003386, TC-003387, TC-003388, TC-003389, TC-003390, TC-003393, TC-003394, TC-003395, TC-003395 (step 2), TC-003396, TC-003397, TC-003398, TC-003398 (step 2), TC-003399, TC-003403, TC-003405, TC-003406, TC-003407, TC-003408, TC-003409, TC-003410, TC-003411, TC-003412, TC-003414, TC-003415, TC-003416, TC-003417, TC-003419, TC-003420, TC-003425, TC-003426, TC-003427, TC-003428, TC-003431, TC-003431 (step 2), TC-003432, TC-003433, TC-003434, TC-003434 (step 2), TC-003435, TC-003438, TC-003439, TC-003441, TC-003442, TC-003444, TC-003445, TC-003446, TC-003447, TC-003449, TC-003450, TC-003456, TC-003457, TC-003458, TC-003459, TC-003462, TC-003463, TC-003463 (step 2), TC-003464, TC-003465, TC-003466, TC-003466 (step 2), TC-003467, TC-003470, TC-003471, TC-003473, TC-003474, TC-003476, TC-003477, TC-003478, TC-003479, TC-003481, TC-003482, TC-003487, TC-003488, TC-003489, TC-003490, TC-003493, TC-003494, TC-003494 (step 2), TC-003495, TC-003496, TC-003497, TC-003497 (step 2), TC-003498, TC-003501, TC-003502, TC-003504, TC-003505, TC-003506, TC-003507, TC-003507 (step 2), TC-003508, TC-003508 (step 2), TC-003508 (step 3), TC-003509, TC-003510, TC-003511, TC-003511 (step 2), TC-003512, TC-003514, TC-003514 (step 2), TC-003516, TC-003517, TC-003518, TC-003518 (step 2), TC-003519, TC-003519 (step 2), TC-003519 (step 3), TC-003520, TC-003521, TC-003522, TC-003522 (step 2), TC-003523, TC-003524, TC-003524 (step 2), TC-003525, TC-003526, TC-003527, TC-003528, TC-003528 (step 2), TC-003529, TC-003529 (step 2), TC-003529 (step 3), TC-003530, TC-003531, TC-003532, TC-003532 (step 2), TC-003533, TC-003535, TC-003535 (step 2), TC-003536, TC-003537, TC-003538, TC-003539, TC-003539 (step 2), TC-003540, TC-003540 (step 2), TC-003540 (step 3), TC-003541, TC-003542, TC-003543, TC-003543 (step 2), TC-003544, TC-003545, TC-003545 (step 2), TC-003546, TC-003547, TC-003548, TC-003548 (step 2), TC-003549, TC-003549 (step 2), TC-003550, TC-003552, TC-003552 (step 2), TC-003553, TC-003554, TC-003554 (step 2), TC-003555, TC-003555 (step 2), TC-003556, TC-003557, TC-003558, TC-003559, TC-003559 (step 2), TC-003560, TC-003560 (step 2), TC-003561, TC-003562, TC-003563, TC-003564, TC-003564 (step 2), TC-003565, TC-003565 (step 2), TC-003566, TC-003567</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Product Code Data Segment/ProductAmount</code></td><td><code>1803</code></td><td>1</td><td>4</td><td>TC-003509 (step 2), TC-003520 (step 2), TC-003530 (step 2), TC-003541 (step 2)</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Product Code Data Segment/ProductAmount</code></td><td><code>753</code></td><td>1</td><td>4</td><td>TC-003510 (step 2), TC-003521 (step 2), TC-003531 (step 2), TC-003542 (step 2)</td></tr></tbody></table>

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

**76 test cases · 89 test data files** (65 positive / 11 negative)<br>**DEV status of these test cases:** `pending_sme` 76 · `needs_client_input` 76 · `requires_review` 76<br>**Example:** **TC-003505**<br>**Test case IDs:** TC-003395..TC-003396, TC-003398, TC-003406..TC-003407, TC-003409..TC-003411, TC-003431..TC-003432, TC-003434, TC-003463..TC-003464, TC-003466, TC-003494..TC-003495, TC-003497, TC-003505..TC-003512, TC-003514, TC-003516..TC-003533, TC-003535..TC-003550, TC-003552..TC-003567<br>

<details><summary>All 76 test cases (ID - name)</summary>

• TC-003395 (BR6_TS1_TC15) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-003396 (BR6_TS1_TC16) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-003398 (BR6_TS1_TC18) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-003406 (BR6_TS1_TC22) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-003407 (BR6_TS1_TC23) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-003409 (BR6_TS1_TC25) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → outcome awaits SME<br>• TC-003410 (BR6_TS1_TC26) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Balance Inquiry (support to confirm) → outcome awaits SME<br>• TC-003411 (BR6_TS1_TC27) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME<br>• TC-003431 (BR6_TS2_TC12) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-003432 (BR6_TS2_TC13) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-003434 (BR6_TS2_TC15) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-003463 (BR6_TS3_TC13) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-003464 (BR6_TS3_TC14) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-003466 (BR6_TS3_TC16) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-003494 (BR6_TS4_TC13) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-003495 (BR6_TS4_TC14) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-003497 (BR6_TS4_TC16) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• **TC-003505** (BR6_TS5_TC1) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm)<br>• TC-003506 (BR6_TS5_TC2) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only with Fleet Data Segment sent → approved (to confirm)<br>• TC-003507 (BR6_TS5_TC3) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved<br>• TC-003508 (BR6_TS5_TC4) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-003509 (BR6_TS5_TC5) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm)<br>• TC-003510 (BR6_TS5_TC6) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm)<br>• TC-003511 (BR6_TS5_TC7) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-003512 (BR6_TS5_TC8) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-003514 (BR6_TS5_TC9) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-003516 (BR6_TS6_TC2) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) (support to confirm)<br>• TC-003517 (BR6_TS6_TC3) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Fleet Data Segment sent → approved (to confirm) (support to confirm)<br>• TC-003518 (BR6_TS6_TC4) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-003519 (BR6_TS6_TC5) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-003520 (BR6_TS6_TC6) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-003521 (BR6_TS6_TC7) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-003522 (BR6_TS6_TC8) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-003523 (BR6_TS6_TC9) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-003524 (BR6_TS6_TC10) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-003525 (BR6_TS6_TC11) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-003526 (BR6_TS7_TC1) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Manual / Keyed Authorization Only → approved (to confirm) (support to confirm)<br>• TC-003527 (BR6_TS7_TC2) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Manual / Keyed Authorization Only with Fleet Data Segment sent → approved (to confirm) (support to confirm)<br>• TC-003528 (BR6_TS7_TC3) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-003529 (BR6_TS7_TC4) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-003530 (BR6_TS7_TC5) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-003531 (BR6_TS7_TC6) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-003532 (BR6_TS7_TC7) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-003533 (BR6_TS7_TC8) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-003535 (BR6_TS7_TC9) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-003536 (BR6_TS7_TC10) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Manual / Keyed Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-003537 (BR6_TS8_TC1) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (to confirm) (support to confirm)<br>• TC-003538 (BR6_TS8_TC2) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Fleet Data Segment sent → approved (to confirm) (support to confirm)<br>• TC-003539 (BR6_TS8_TC3) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-003540 (BR6_TS8_TC4) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-003541 (BR6_TS8_TC5) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-003542 (BR6_TS8_TC6) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-003543 (BR6_TS8_TC7) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-003544 (BR6_TS8_TC8) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-003545 (BR6_TS8_TC9) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-003546 (BR6_TS8_TC10) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-003547 (BR6_TS9_TC3) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm)<br>• TC-003548 (BR6_TS9_TC4) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved<br>• TC-003549 (BR6_TS9_TC5) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved<br>• TC-003550 (BR6_TS9_TC6) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-003552 (BR6_TS9_TC7) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return (not supported for this card) → declined (to confirm)<br>• TC-003553 (BR6_TS10_TC1) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-003554 (BR6_TS10_TC2) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved (support to confirm)<br>• TC-003555 (BR6_TS10_TC3) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved (support to confirm)<br>• TC-003556 (BR6_TS10_TC4) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-003557 (BR6_TS10_TC5) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-003558 (BR6_TS11_TC1) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-003559 (BR6_TS11_TC2) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved (support to confirm)<br>• TC-003560 (BR6_TS11_TC3) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved (support to confirm)<br>• TC-003561 (BR6_TS11_TC4) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-003562 (BR6_TS11_TC5) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-003563 (BR6_TS12_TC1) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-003564 (BR6_TS12_TC2) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved (support to confirm)<br>• TC-003565 (BR6_TS12_TC3) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved (support to confirm)<br>• TC-003566 (BR6_TS12_TC4) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-003567 (BR6_TS12_TC5) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Follow-on / lifecycle step)<br>`D-LIF-015` · Medium

</td>
<td align="left" valign="top">

**Local Date and Local Time is sent only on POS and customer-activated Capture transactions and on time-out reversals (and debit cancellations); it must be empty on authorizations, returns, reversals, cancellations, inquiries and similar requests.**<br><br>**Why this is a defect:** ATL105 2026-5 Element 49 says the local date and local time is only sent in a POS and CAT Capture transaction, and that merchants should also send it for Debit Cancellation and Time-out Reversal transactions.<br><br>**Effect:** The request carries a preauthorization date and time that does not apply to its transaction type.<br><br>**Fix:** Leave Local Date and Local Time empty on this step.<br><br>**Review:** ❌ confirmed - Local Date and Local Time is sent on a transaction that is not a POS/CAT capture, time-out reversal or debit cancellation (Element 49, p.388); no program section of 2026-5 adds other uses.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.388 (13-48)**, 13.2 Element 49 Local Date and Local Time: "The local date and local time is only sent in a POS and CAT Capture transaction. Merchant should also send terminal local date and time for Debit Cancellation and Time out Reversal transactions." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=388>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.388 (13-48)**, 13.2 Element 49 Local Date and Local Time: "Identifies the local date (MMDDYY) and local time (HHMM) of a preauthorized transaction." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=388>)

</td>
<td align="left" valign="top">

**Worked example - TC-003505** (BR6_TS5_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm)*<br>**Test case design:** AUTH_ONLY / MAGSTRIPE; step 1 auth_only (Transaction Type 3, entry mode 90) → Financial Transaction Request<br>**Step 1 - auth_only - Financial Transaction Request** ([TD-TC-003505.json](<../../../Full-run-11_Dec/valero_fleet/test_data/TD-TC-003505.json>))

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
        "CardType": "070"
      },
      "AccountNumber": "771427609294365076377378",
      "CardDiscretionaryBlockData": "469949277765156331954058909407970733419577928719469",
      "EncryptedPINBlockData": "7437B9CF876A0AE2611829D76089A0167F44",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "035051",
      "ApprovalNumber": "SHYP8R",
      "LocalDateandLocalTime": "0615251430",  // ❌ ACTUAL "0615251430" → ✅ EXPECTED: empty: Local Date and Local Time is sent only in POS/CAT Capture transactions and time-out reversals  [D-LIF-015]
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "3470278720",
      "JobNumber": "8682810946",
      "DriverIdentificationNumber": "6745991410",
      "FleetEmployeeNumber": "8825698514",
      "License": "7254946539",
      "JobID": "214815500395",
      "Department": "975786684179",
      "CustomerData": "131053444929",
      "UserID": "531146799697",
      "VehicleID": "20435509",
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

**What is wrong:** Step 1 **Standard Message Data Segment → LocalDateandLocalTime**<br>• **Actual** = `0615251430` ❌<br>• **Expected** = empty: Local Date and Local Time is sent only in POS/CAT Capture transactions and time-out reversals ✅<br>• **Note**: new transaction at step 1 (3 (POS Authorization Only))<br><br>**Check by hand:** [TD-TC-003505.json](<../../../Full-run-11_Dec/valero_fleet/test_data/TD-TC-003505.json>) → `/Financial Transaction Request/Standard Message Data Segment/LocalDateandLocalTime` → [PDF p.388](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=388>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 89 occurrences of D-LIF-015 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/LocalDateandLocalTime</code></td><td><code>0615251430</code></td><td>empty: Local Date and Local Time is sent only in POS/CAT Capture transactions and time-out reversals</td><td>89</td><td>TC-003395 (step 2), TC-003396 (step 2), TC-003398 (step 2), TC-003406, TC-003407, TC-003409, TC-003410, TC-003411, TC-003431 (step 2), TC-003432 (step 2), TC-003434 (step 2), TC-003463 (step 2), TC-003464 (step 2), TC-003466 (step 2), TC-003494 (step 2), TC-003495 (step 2), TC-003497 (step 2), TC-003505, TC-003506, TC-003507, TC-003508, TC-003508 (step 3), TC-003509, TC-003510, TC-003511, TC-003512, TC-003514, TC-003516, TC-003517, TC-003518, TC-003519, TC-003519 (step 3), TC-003520, TC-003521, TC-003522, TC-003523, TC-003524, TC-003525, TC-003526, TC-003527, TC-003528, TC-003529, TC-003529 (step 3), TC-003530, TC-003531, TC-003532, TC-003533, TC-003535, TC-003536, TC-003537, TC-003538, TC-003539, TC-003540, TC-003540 (step 3), TC-003541, TC-003542, TC-003543, TC-003544, TC-003545, TC-003546, TC-003547, TC-003548, TC-003548 (step 2), TC-003549, TC-003549 (step 2), TC-003550, TC-003552, TC-003552 (step 2), TC-003553, TC-003554, TC-003554 (step 2), TC-003555, TC-003555 (step 2), TC-003556, TC-003557, TC-003558, TC-003559, TC-003559 (step 2), TC-003560, TC-003560 (step 2), TC-003561, TC-003562, TC-003563, TC-003564, TC-003564 (step 2), TC-003565, TC-003565 (step 2), TC-003566, TC-003567</td></tr></tbody></table>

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

**4 test cases · 4 test data files** (4 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 4 · `needs_client_input` 4 · `requires_review` 4<br>**Example:** **TC-003379**<br>**Test case IDs:** TC-003379, TC-003419, TC-003449, TC-003481<br>

<details><summary>All 4 test cases (ID - name)</summary>

• **TC-003379** (BR6_TS1_TC6) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-003419 (BR6_TS2_TC6) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-003449 (BR6_TS3_TC6) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-003481 (BR6_TS4_TC6) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-034` · Medium

</td>
<td align="left" valign="top">

**Table 039 data must be 8 digits forming a real calendar date in DDMMCCYY order.**<br><br>**Why this is a defect:** Appendix I defines Fraud Enhanced Data as an 8-byte field holding the last registered user profile change date and states that it must be in DDMMCCYY format.<br><br>**Effect:** A value that is not a valid date cannot be used for fraud scoring, so the network may reject the field.<br><br>**Fix:** Send a real date in DDMMCCYY form (for example 15012025) and keep Variable Information Length 008.<br><br>**Review:** ❌ confirmed - Table 039 value is not a valid DDMMCCYY date (p.583).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.582 (I-33)**, Appendix I Variable Information Data Layouts - Fraud Enhanced Data (Table 039): "Fixed length of 8 bytes." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=582>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.583 (I-34)**, Appendix I Variable Information Data Layouts - Fraud Enhanced Data (Table 039): "Last registered user profile change date. It must be in DDMMCCYY format." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=583>)

</td>
<td align="left" valign="top">

**Worked example - TC-003379** (BR6_TS1_TC6) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-003379.json](<../../../Full-run-11_Dec/valero_fleet/test_data/TD-TC-003379.json>))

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
        "CardType": "070"
      },
      "AccountNumber": "018016614679819754045276",
      "CardDiscretionaryBlockData": "250197302431169509280362273113051457129085392533097",
      "EncryptedPINBlockData": "E312763B6DB57B7C0035FDED1F65CCF84EC3",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "033791",
      "ApprovalNumber": "LG0R9H",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "3355503751",
      "JobNumber": "2636790753",
      "DriverIdentificationNumber": "7923309466",
      "FleetEmployeeNumber": "3839855842",
      "License": "0705845476",
      "JobID": "135571152319",
      "Department": "484188204717",
      "CustomerData": "294039328833",
      "UserID": "842230231354",
      "VehicleID": "45841042",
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
          "VariableInformation": "23446356"  // ❌ ACTUAL "23446356" → ✅ EXPECTED: valid DDMMCCYY date  [D-VI-034]
        }
      ]
    }
  }
}
```

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformation**<br>• **Actual** = `23446356` ❌<br>• **Expected** = valid DDMMCCYY date ✅<br>• **Note**: Table 039: '23446356' is not a valid DDMMCCYY date<br><br>**Check by hand:** [TD-TC-003379.json](<../../../Full-run-11_Dec/valero_fleet/test_data/TD-TC-003379.json>) → `/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation` → [PDF p.582](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=582>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 4 occurrences of D-VI-034 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>00442444</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-003419</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>23446356</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-003379</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>44657943</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-003449</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>76924169</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-003481</td></tr></tbody></table>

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

**4 test cases · 4 test data files** (4 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 4 · `needs_client_input` 4 · `requires_review` 4<br>**Example:** **TC-003403**<br>**Test case IDs:** TC-003403, TC-003439, TC-003471, TC-003502<br>

<details><summary>All 4 test cases (ID - name)</summary>

• **TC-003403** (BR6_TS1_TC20) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-003439 (BR6_TS2_TC18) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-003471 (BR6_TS3_TC19) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-003502 (BR6_TS4_TC19) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-054` · Medium

</td>
<td align="left" valign="top">

**Table 029 carries the UUID the host returned for the original transaction; it is sent only on subsequent transactions of such an original.**<br><br>**Why this is a defect:** 2026-5 allows Table 029 if, and only if, the original received a UUID, which the host returns only when the merchant sent Table 028 = Y.<br><br>**Effect:** The request quotes a UUID the host never issued (the same value in every BR), so the host cannot match it.<br><br>**Fix:** Remove Table 029 from initial requests; on a follow-up, send it only as a runtime link to the UUID returned for an original that sent Table 028 = Y.<br><br>**Review:** ❌ confirmed - Table 029 carries one constant UUID on initial transactions although p.567 allows it only on subsequent transactions whose original received a UUID (requested with Table 028 = Y).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.567 (I-18)**, Appendix I Universal Unique Identifier (Table 029): "This table must be sent on subsequent transactions if, and only if, the original transaction received a UUID in Segment 112, Table 027." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=567>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.567 (I-18)**, Appendix I Use Unique ID (Table 028): "The Universal Unique Identifier is returned in the response if a merchant sends the Use Unique Identifier with value ‘Y’." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=567>)

</td>
<td align="left" valign="top">

**Worked example - TC-003403** (BR6_TS1_TC20) · Positive · response_check<br>**Name:** *BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-003403.json](<../../../Full-run-11_Dec/valero_fleet/test_data/TD-TC-003403.json>))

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
        "CardType": "070"
      },
      "AccountNumber": "018016614679819754045276",
      "CardDiscretionaryBlockData": "250197302431169509280362273113051457129085392533097",
      "EncryptedPINBlockData": "E312763B6DB57B7C0035FDED1F65CCF84EC3",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "034031",
      "ApprovalNumber": "LG0R9H",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "3355503751",
      "JobNumber": "2636790753",
      "DriverIdentificationNumber": "7923309466",
      "FleetEmployeeNumber": "3839855842",
      "License": "0705845476",
      "JobID": "135571152319",
      "Department": "484188204717",
      "CustomerData": "294039328833",
      "UserID": "842230231354",
      "VehicleID": "45841042",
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

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformation**<br>• **Actual** = `51TRQLSPF7KFX8TM9RTT5WJ2XSMRIT3ASMKCRB0OG` ❌<br>• **Expected** = no Table 029 - only on a subsequent transaction whose original received a UUID (requested with Table 028 = Y) ✅<br>• **Note**: step 1: no earlier step requested a UUID with Table 028<br><br>**Check by hand:** [TD-TC-003403.json](<../../../Full-run-11_Dec/valero_fleet/test_data/TD-TC-003403.json>) → `/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation` → [PDF p.567](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=567>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 4 occurrences of D-VI-054 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>51TRQLSPF7KFX8TM9RTT5WJ2XSMRIT3ASMKCRB0OG</code></td><td>no Table 029 - only on a subsequent transaction whose original received a UUID (requested with Table 028 = Y)</td><td>4</td><td>TC-003403, TC-003439, TC-003471, TC-003502</td></tr></tbody></table>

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

**4 test cases · 4 test data files** (4 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 4 · `needs_client_input` 4 · `requires_review` 4<br>**Example:** **TC-003375**<br>**Test case IDs:** TC-003375, TC-003415, TC-003445, TC-003477<br>

<details><summary>All 4 test cases (ID - name)</summary>

• **TC-003375** (BR6_TS1_TC3) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved<br>• TC-003415 (BR6_TS2_TC3) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-003445 (BR6_TS3_TC3) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-003477 (BR6_TS4_TC3) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-057` · Medium

</td>
<td align="left" valign="top">

**When Table 009 is sent, it states the same partial approval support as Element 121 of Segment 100.**<br><br>**Why this is a defect:** 2026-5 gives Table 009 and Element 121 the same meaning (whether the merchant supports partial approvals); the request says both 0 (not supported) and 1 (supported).<br><br>**Effect:** The host receives contradictory merchant capabilities, so the partial approval outcome of the test is unpredictable.<br><br>**Fix:** Send the same value in Table 009 and Element 121, or omit Table 009.<br><br>**Review:** ❌ confirmed - Table 009 says 0 (not supported) while Element 121 says 1 (supported) in the same request; both state the merchant's partial approval support (p.557, p.440).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.557 (I-8)**, Appendix I Partial Approval Indicator (Table 009): "Indicates whether or not a merchant supports credit/debit/fleet Partial Approvals." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=557>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.440 (13-100)**, 13.2 Element 121 Partial Approval Indicator: "Indicates whether or not a merchant supports credit/debit/fleet Partial Approvals." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=440>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.440 (13-100)**, 13.2 Element 121 Partial Approval Indicator: "Required on all transactions." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=440>)

</td>
<td align="left" valign="top">

**Worked example - TC-003375** (BR6_TS1_TC3) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-003375.json](<../../../Full-run-11_Dec/valero_fleet/test_data/TD-TC-003375.json>))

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
        "CardType": "070"
      },
      "AccountNumber": "018016614679819754045276",
      "CardDiscretionaryBlockData": "250197302431169509280362273113051457129085392533097",
      "EncryptedPINBlockData": "E312763B6DB57B7C0035FDED1F65CCF84EC3",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "033751",
      "ApprovalNumber": "LG0R9H",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "3355503751",
      "JobNumber": "2636790753",
      "DriverIdentificationNumber": "7923309466",
      "FleetEmployeeNumber": "3839855842",
      "License": "0705845476",
      "JobID": "135571152319",
      "Department": "484188204717",
      "CustomerData": "294039328833",
      "UserID": "842230231354",
      "VehicleID": "45841042",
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

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformation**<br>• **Actual** = `0` ❌<br>• **Expected** = 1 - the value of Element 121 in Segment 100 ✅<br>• **Corrected value** = `1`<br>• **Note**: Table 009 = 0, Element 121 = 1<br><br>**Check by hand:** [TD-TC-003375.json](<../../../Full-run-11_Dec/valero_fleet/test_data/TD-TC-003375.json>) → `/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation` → [PDF p.557](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=557>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 4 occurrences of D-VI-057 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>0</code></td><td>1 - the value of Element 121 in Segment 100</td><td>4</td><td>TC-003375, TC-003415, TC-003445, TC-003477</td></tr></tbody></table>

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

**1 test cases · 1 test data files** (1 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 1 · `needs_client_input` 1 · `requires_review` 1<br>**Example:** **TC-003493**<br>**Test case IDs:** TC-003493<br>

<details><summary>All 1 test cases (ID - name)</summary>

• **TC-003493** (BR6_TS4_TC12) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field presence)<br>`D-PRS-006` · Medium

</td>
<td align="left" valign="top">

**Token PAN Suffix is supplied by the issuer/authorizer and returned in the response; a request leaves it empty.**<br><br>**Why this is a defect:** 2026-5 states that the Token PAN suffix is returned in the response if supplied by the authorizer, and only for Visa/MasterCard and Interlink/Maestro tokenized transactions.<br><br>**Effect:** The request carries an invented PAN suffix, so the test does not reflect a real device message and the receipt check is meaningless.<br><br>**Fix:** Leave Token PAN Suffix empty in the request (keep its Field Separator).<br><br>**Review:** ❌ confirmed - Token PAN Suffix is filled in requests although p.267 and p.483 state that the authorizer returns it in the response.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.267 (12-50)**, 12.19 NFC Payment Tokenization Data Segment: "The Token PAN suffix is returned in the response, if supplied by the authorizer." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.483 (13-143)**, 13.2 Element 197 Token PAN Suffix: "This Data Element is returned only for Visa/MasterCard, and Interlink/Maestro tokenized transactions" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=483>)

</td>
<td align="left" valign="top">

**Worked example - TC-003493** (BR6_TS4_TC12) · Positive · decision_table<br>**Name:** *BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)*<br>**Test case design:** PURCHASE / CONTACTLESS_MOBILE; step 1 purchase (Transaction Type 0, entry mode 82) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-003493.json](<../../../Full-run-11_Dec/valero_fleet/test_data/TD-TC-003493.json>))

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
        "CardType": "070"
      },
      "AccountNumber": "285123263233670002755527",
      "CardDiscretionaryBlockData": "327799876226078380011452685200925075064010071855569",
      "EncryptedPINBlockData": "8D3A66C541A29488CF8245E38C9E1C9D2123",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "034931",
      "ApprovalNumber": "JV4DLC",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "8513933425",
      "JobNumber": "9874829516",
      "DriverIdentificationNumber": "2191081531",
      "FleetEmployeeNumber": "4319589643",
      "License": "4290584032",
      "JobID": "042959004808",
      "Department": "074394749208",
      "CustomerData": "826303305650",
      "UserID": "037690731071",
      "VehicleID": "65885584",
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
      "TokenPANSuffix": "5994",  // ❌ ACTUAL "5994" → ✅ EXPECTED: (empty) - the authorizer returns the Token PAN Suffix in the response  [D-PRS-006]
      "CryptogramTokenData": "",
      "SafeKeyData": "",
      "SafeKeyResponse": "",
      "TAVVCryptogram": "",
      "TAVVResultCode": ""
    }
  }
}
```

**What is wrong:** Step 1 **NFC Payment Tokenization Data Segment → TokenPANSuffix**<br>• **Actual** = `5994` ❌<br>• **Expected** = (empty) - the authorizer returns the Token PAN Suffix in the response ✅<br>• **Note**: Element 197 populated in a request<br><br>**Check by hand:** [TD-TC-003493.json](<../../../Full-run-11_Dec/valero_fleet/test_data/TD-TC-003493.json>) → `/Financial Transaction Request/NFC Payment Tokenization Data Segment/TokenPANSuffix` → [PDF p.267](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 1 occurrences of D-PRS-006 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/NFC Payment Tokenization Data Segment/TokenPANSuffix</code></td><td><code>5994</code></td><td>(empty) - the authorizer returns the Token PAN Suffix in the response</td><td>1</td><td>TC-003493</td></tr></tbody></table>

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

**1 test cases · 0 test data files** (0 positive / 1 negative)<br>**DEV status of these test cases:** `pending_sme` 1 · `needs_client_input` 1 · `requires_review` 1<br>**Example:** **TC-003552**<br>**Test case IDs:** TC-003552<br>

<details><summary>All 1 test cases (ID - name)</summary>

• **TC-003552** (BR6_TS9_TC7) - BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return (not supported for this card) → declined (to confirm)

</details>

</td>
<td align="left" valign="top">

**Test design defect**<br>(Test case design)<br>`D-DSN-002` · Low

</td>
<td align="left" valign="top">

**A step's declared message (request name or Appendix G transaction type name) must match the message and Transaction Type code sent for that step.**<br><br>**Why this is a defect:** 2026-5 Appendix G gives each Transaction Type code one name; a step labelled with another code's name misdescribes the request.<br><br>**Effect:** Readers and reports describe the step as a different transaction from the one sent.<br><br>**Fix:** Rename the step's message to the request name or the Appendix G name of the Transaction Type code actually sent.<br><br>**Review:** ❌ confirmed - The step label names a different transaction than the Transaction Type actually sent (Appendix G, pp.545-546).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.545 (G-1)**, Appendix G Valid Transaction Type Codes: "The Transaction Type code (one character) identifies the type of transaction being processed." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=545>)

</td>
<td align="left" valign="top">

**Worked example - TC-003552** (BR6_TS9_TC7) · Negative · single_rule_broken · negative class business_rule<br>**Name:** *BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return (not supported for this card) → declined (to confirm)*<br>**Test case design:** RETURN / MAGSTRIPE; step 1 return (Transaction Type 7, entry mode 90) → Financial Transaction Request; step 2 void_return (Transaction Type U, entry mode 90) → Financial Transaction Request<br>**Test case record (test_cases.jsonl → /tx_legs/1):**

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

<br>**Step 1 - return - Financial Transaction Request** ([TD-TC-003552.step1.return.json](<../../../Full-run-11_Dec/valero_fleet/test_data/TD-TC-003552.step1.return.json>))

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
        "CardType": "070"
      },
      "AccountNumber": "206431546109561621925719",
      "CardDiscretionaryBlockData": "186013915762511420561851345427365463110008860052455",
      "EncryptedPINBlockData": "D332B63FB85FBF870B397FEC290C431B1EB0",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "035521",
      "ApprovalNumber": "3KBXU5",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "0342058178",
      "JobNumber": "8264732314",
      "DriverIdentificationNumber": "4340073385",
      "FleetEmployeeNumber": "6712719428",
      "License": "2627580516",
      "JobID": "210016511586",
      "Department": "970065442835",
      "CustomerData": "673499909090",
      "UserID": "152280721679",
      "VehicleID": "91309775",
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

<br>**Step 2 - void_return - Financial Transaction Request** ([TD-TC-003552.step2.void-return.json](<../../../Full-run-11_Dec/valero_fleet/test_data/TD-TC-003552.step2.void-return.json>))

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
        "CardType": "070"
      },
      "AccountNumber": "206431546109561621925719",
      "CardDiscretionaryBlockData": "186013915762511420561851345427365463110008860052455",
      "EncryptedPINBlockData": "E21A4199B7B6800ABEA42BF66EE0E25C332F",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "035521",
      "ApprovalNumber": "JW4TVH",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "6981013871",
      "JobNumber": "8536423829",
      "DriverIdentificationNumber": "0238962881",
      "FleetEmployeeNumber": "1204444243",
      "License": "6021498644",
      "JobID": "503244369502",
      "Department": "446840180545",
      "CustomerData": "848115607852",
      "UserID": "721194409369",
      "VehicleID": "92664130",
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

**What is wrong:** `/tx_legs/1/message`<br>• **Actual** = `Purchase Reversal` ❌<br>• **Expected** = Void of a Merchandise Return ✅<br>• **Corrected value** = `Void of a Merchandise Return`<br>• **Note**: label names Appendix G code(s) 8 but the request sends U<br><br>**Check by hand:** [test_cases.jsonl](<../../../Full-run-11_Dec/valero_fleet/test_cases/test_cases.jsonl>) → `/tx_legs/1/message` → [PDF p.545](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=545>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 1 occurrences of D-DSN-002 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/tx_legs/1/message</code></td><td><code>Purchase Reversal</code></td><td>Void of a Merchandise Return</td><td>1</td><td>TC-003552 (step 2)</td></tr></tbody></table>

</details>

---

## Not defects (recorded, not counted)

• 2 candidate(s) not reported: declared negative-test target (field)<br>• 8 candidate(s) not reported: stand-in or runtime-linked value judged on format only

Generated by atl105-request-validation 0.1.0 · rule book `EE63F5B207B0` · run `R20261213T011728Z` · 2026-12-13 01:17 UTC
