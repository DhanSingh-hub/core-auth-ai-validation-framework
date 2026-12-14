# Full-run-11_Dec - gascard_fleet (BR79 BUYPASS ATL105 Gascard Fleet): Defect Sheet - confirmed request-level defects (Spec BUYPASS_Platform_ATL105_Message 2026-5)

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

[Full-run-11_Dec/gascard_fleet](<../../../Full-run-11_Dec/gascard_fleet>) - BR `gascard_fleet` (BR79 BUYPASS ATL105 Gascard Fleet, build `full-atl105-b270b74a8a`), validated only from this run's own files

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

**145 test cases · 198 test data files** (130 positive / 15 negative)<br>**DEV status of these test cases:** `pending_sme` 145 · `needs_client_input` 145 · `requires_review` 145<br>**Example:** **TC-021435**<br>**Test case IDs:** TC-021435, TC-021437..TC-021440, TC-021442..TC-021443, TC-021449..TC-021453, TC-021456..TC-021462, TC-021466, TC-021468..TC-021475, TC-021477..TC-021480, TC-021482..TC-021483, TC-021488..TC-021491, TC-021494..TC-021498, TC-021501..TC-021502, TC-021504..TC-021505, TC-021507..TC-021510, TC-021512..TC-021513, TC-021519..TC-021522, TC-021525..TC-021530, TC-021533..TC-021534, TC-021536..TC-021537, TC-021539..TC-021542, TC-021544..TC-021545, TC-021550..TC-021553, TC-021556..TC-021561, TC-021564..TC-021565, TC-021567..TC-021575, TC-021577, TC-021579..TC-021596, TC-021598..TC-021613, TC-021615..TC-021630<br>

<details><summary>All 145 test cases (ID - name)</summary>

• **TC-021435** (BR79_TS1_TC1) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)<br>• TC-021437 (BR79_TS1_TC2) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved<br>• TC-021438 (BR79_TS1_TC3) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved<br>• TC-021439 (BR79_TS1_TC4) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-021440 (BR79_TS1_TC5) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Customer Name → approved<br>• TC-021442 (BR79_TS1_TC6) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-021443 (BR79_TS1_TC7) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Cardholder Language → approved<br>• TC-021449 (BR79_TS1_TC8) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (US / Canada terminal with the table sent (not validated)) → approved (to confirm)<br>• TC-021450 (BR79_TS1_TC9) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm)<br>• TC-021451 (BR79_TS1_TC10) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved<br>• TC-021452 (BR79_TS1_TC11) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = online_pin → approved<br>• TC-021453 (BR79_TS1_TC12) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fleet Data Segment sent → approved (to confirm)<br>• TC-021456 (BR79_TS1_TC13) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 with the table sent) → approved<br>• TC-021457 (BR79_TS1_TC14) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 without the table) → declined (to confirm)<br>• TC-021458 (BR79_TS1_TC15) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-021459 (BR79_TS1_TC16) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-021460 (BR79_TS1_TC17) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-021461 (BR79_TS1_TC18) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-021462 (BR79_TS1_TC19) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-021466 (BR79_TS1_TC20) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-021468 (BR79_TS1_TC21) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-021469 (BR79_TS1_TC22) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-021470 (BR79_TS1_TC23) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-021471 (BR79_TS1_TC24) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Time-out Reversal (support to confirm) → outcome awaits SME<br>• TC-021472 (BR79_TS1_TC25) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → outcome awaits SME<br>• TC-021473 (BR79_TS1_TC26) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Balance Inquiry (support to confirm) → outcome awaits SME<br>• TC-021474 (BR79_TS1_TC27) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME<br>• TC-021475 (BR79_TS2_TC1) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-021477 (BR79_TS2_TC2) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-021478 (BR79_TS2_TC3) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-021479 (BR79_TS2_TC4) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-021480 (BR79_TS2_TC5) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-021482 (BR79_TS2_TC6) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-021483 (BR79_TS2_TC7) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-021488 (BR79_TS2_TC8) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-021489 (BR79_TS2_TC9) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-021490 (BR79_TS2_TC10) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-021491 (BR79_TS2_TC11) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fleet Data Segment sent → approved (to confirm) (support to confirm)<br>• TC-021494 (BR79_TS2_TC12) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-021495 (BR79_TS2_TC13) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-021496 (BR79_TS2_TC14) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-021497 (BR79_TS2_TC15) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021498 (BR79_TS2_TC16) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021501 (BR79_TS2_TC17) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-021502 (BR79_TS2_TC18) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-021504 (BR79_TS2_TC19) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-021505 (BR79_TS3_TC1) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-021507 (BR79_TS3_TC2) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-021508 (BR79_TS3_TC3) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-021509 (BR79_TS3_TC4) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-021510 (BR79_TS3_TC5) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-021512 (BR79_TS3_TC6) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-021513 (BR79_TS3_TC7) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-021519 (BR79_TS3_TC8) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-021520 (BR79_TS3_TC9) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-021521 (BR79_TS3_TC10) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-021522 (BR79_TS3_TC11) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Fleet Data Segment sent → approved (to confirm) (support to confirm)<br>• TC-021525 (BR79_TS3_TC12) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with track = 1 → approved (support to confirm)<br>• TC-021526 (BR79_TS3_TC13) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-021527 (BR79_TS3_TC14) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-021528 (BR79_TS3_TC15) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-021529 (BR79_TS3_TC16) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021530 (BR79_TS3_TC17) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021533 (BR79_TS3_TC18) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-021534 (BR79_TS3_TC19) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-021536 (BR79_TS3_TC20) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-021537 (BR79_TS4_TC1) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-021539 (BR79_TS4_TC2) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-021540 (BR79_TS4_TC3) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-021541 (BR79_TS4_TC4) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-021542 (BR79_TS4_TC5) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-021544 (BR79_TS4_TC6) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-021545 (BR79_TS4_TC7) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-021550 (BR79_TS4_TC8) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-021551 (BR79_TS4_TC9) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-021552 (BR79_TS4_TC10) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-021553 (BR79_TS4_TC11) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fleet Data Segment sent → approved (to confirm) (support to confirm)<br>• TC-021556 (BR79_TS4_TC12) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)<br>• TC-021557 (BR79_TS4_TC13) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-021558 (BR79_TS4_TC14) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-021559 (BR79_TS4_TC15) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-021560 (BR79_TS4_TC16) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021561 (BR79_TS4_TC17) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021564 (BR79_TS4_TC18) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-021565 (BR79_TS4_TC19) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-021567 (BR79_TS4_TC20) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-021568 (BR79_TS5_TC1) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm)<br>• TC-021569 (BR79_TS5_TC2) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only with Fleet Data Segment sent → approved (to confirm)<br>• TC-021570 (BR79_TS5_TC3) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved<br>• TC-021571 (BR79_TS5_TC4) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-021572 (BR79_TS5_TC5) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm)<br>• TC-021573 (BR79_TS5_TC6) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm)<br>• TC-021574 (BR79_TS5_TC7) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-021575 (BR79_TS5_TC8) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-021577 (BR79_TS5_TC9) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-021579 (BR79_TS6_TC2) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) (support to confirm)<br>• TC-021580 (BR79_TS6_TC3) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Fleet Data Segment sent → approved (to confirm) (support to confirm)<br>• TC-021581 (BR79_TS6_TC4) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-021582 (BR79_TS6_TC5) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-021583 (BR79_TS6_TC6) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-021584 (BR79_TS6_TC7) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-021585 (BR79_TS6_TC8) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021586 (BR79_TS6_TC9) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021587 (BR79_TS6_TC10) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-021588 (BR79_TS6_TC11) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-021589 (BR79_TS7_TC1) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Authorization Only → approved (to confirm) (support to confirm)<br>• TC-021590 (BR79_TS7_TC2) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Authorization Only with Fleet Data Segment sent → approved (to confirm) (support to confirm)<br>• TC-021591 (BR79_TS7_TC3) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-021592 (BR79_TS7_TC4) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-021593 (BR79_TS7_TC5) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-021594 (BR79_TS7_TC6) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-021595 (BR79_TS7_TC7) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021596 (BR79_TS7_TC8) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021598 (BR79_TS7_TC9) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-021599 (BR79_TS7_TC10) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-021600 (BR79_TS8_TC1) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (to confirm) (support to confirm)<br>• TC-021601 (BR79_TS8_TC2) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Fleet Data Segment sent → approved (to confirm) (support to confirm)<br>• TC-021602 (BR79_TS8_TC3) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-021603 (BR79_TS8_TC4) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-021604 (BR79_TS8_TC5) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-021605 (BR79_TS8_TC6) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-021606 (BR79_TS8_TC7) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021607 (BR79_TS8_TC8) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021608 (BR79_TS8_TC9) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-021609 (BR79_TS8_TC10) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-021610 (BR79_TS9_TC3) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm)<br>• TC-021611 (BR79_TS9_TC4) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved<br>• TC-021612 (BR79_TS9_TC5) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved<br>• TC-021613 (BR79_TS9_TC6) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-021615 (BR79_TS9_TC7) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return (not supported for this card) → declined (to confirm)<br>• TC-021616 (BR79_TS10_TC1) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-021617 (BR79_TS10_TC2) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved (support to confirm)<br>• TC-021618 (BR79_TS10_TC3) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved (support to confirm)<br>• TC-021619 (BR79_TS10_TC4) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021620 (BR79_TS10_TC5) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-021621 (BR79_TS11_TC1) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-021622 (BR79_TS11_TC2) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved (support to confirm)<br>• TC-021623 (BR79_TS11_TC3) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved (support to confirm)<br>• TC-021624 (BR79_TS11_TC4) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021625 (BR79_TS11_TC5) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-021626 (BR79_TS12_TC1) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-021627 (BR79_TS12_TC2) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved (support to confirm)<br>• TC-021628 (BR79_TS12_TC3) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved (support to confirm)<br>• TC-021629 (BR79_TS12_TC4) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021630 (BR79_TS12_TC5) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Message structure / Segment Length)<br>`D-MSG-007` · High

</td>
<td align="left" valign="top">

**The Segment Length of Segment 100 must equal the length of every transmitted field, including Segment Type and Segment Length, plus one Field Separator after each field; empty fields still count their separator.**<br><br>**Why this is a defect:** 2026-5 defines Segment Length as the length of all data elements plus all Field Separators, including the Segment Type length, and requires a separator even for fields that are not populated.<br><br>**Effect:** The host reads the segment boundary from this value; a wrong length makes the message structurally invalid and the request may be rejected or misparsed.<br><br>**Fix:** Recompute Segment Length from the fields as sent: add each field's length plus one separator per field, including Segment Type, Segment Length and empty fields, and write it as three digits.<br><br>**Review:** ❌ confirmed - Segment 100 Segment Length excludes the Field Separators that Element 84 (p.406) and the Segment 100 table (p.223) count; same generator pattern in every program.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.406 (13-66)**, 13.2 Element 84 Segment Length: "This figure is calculated using the lengths of all data elements in the segment plus all Field Separators/Product Data Field Delimiters related to those elements." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=406>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.223 (12-6)**, 12.1 Standard Message Data Segment: "Identifies the data segment's length, including Segment Type's length and Field Separators." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=223>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.223 (12-6)**, 12.1 Standard Message Data Segment: "only three fields should be transmitted with the third field followed by a Field Separator. The following table illustrates the layout of the Standard Message Data Segment: Note: All fields are separated by a Field Separator. When a field is not populated, still send the Field Separator." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=223>)

</td>
<td align="left" valign="top">

**Worked example - TC-021435** (BR79_TS1_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-021435.json](<../../../Full-run-11_Dec/gascard_fleet/test_data/TD-TC-021435.json>))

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
        "CardType": "081"
      },
      "AccountNumber": "744777852585840966743015",
      "CardDiscretionaryBlockData": "202550909906943097093555455722462308430826010851713",
      "EncryptedPINBlockData": "58972D2DC3A76F5509BDD91CD9BBEB1B6DE5",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "214351",
      "ApprovalNumber": "5ALIKR",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "2746066389",
      "JobNumber": "4894326739",
      "DriverIdentificationNumber": "7293101019",
      "FleetEmployeeNumber": "3360233309",
      "License": "9067427669",
      "JobID": "920575396935",
      "Department": "705066419212",
      "CustomerData": "977901389999",
      "UserID": "133597921188",
      "VehicleID": "89686384",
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

**What is wrong:** Step 1 **Standard Message Data Segment → SegmentLength**<br>• **Actual** = `165` ❌<br>• **Expected** = 183 ✅<br>• **Corrected value** = `183`<br>• **Note**: fields+separators=183; field data only=166<br><br>**Check by hand:** [TD-TC-021435.json](<../../../Full-run-11_Dec/gascard_fleet/test_data/TD-TC-021435.json>) → `/Financial Transaction Request/Standard Message Data Segment/SegmentLength` → [PDF p.406](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=406>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 198 occurrences of D-MSG-007 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>111</code></td><td>129</td><td>1</td><td>TC-021528 (step 2)</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>117</code></td><td>135</td><td>1</td><td>TC-021527 (step 2)</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>118</code></td><td>136</td><td>46</td><td>TC-021505, TC-021507, TC-021508, TC-021509, TC-021510, TC-021512, TC-021513, TC-021519, TC-021520, TC-021521, TC-021522, TC-021525, TC-021526, TC-021526 (step 2), TC-021527, TC-021528, TC-021529, TC-021529 (step 2), TC-021530, TC-021533, TC-021534, TC-021536, TC-021589, TC-021590, TC-021591, TC-021591 (step 2), TC-021592, TC-021592 (step 2), TC-021592 (step 3), TC-021593, TC-021593 (step 2), TC-021594, TC-021594 (step 2), TC-021595, TC-021595 (step 2), TC-021596, TC-021598, TC-021598 (step 2), TC-021599, TC-021621, TC-021622, TC-021622 (step 2), TC-021623, TC-021623 (step 2), TC-021624, TC-021625</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>158</code></td><td>176</td><td>3</td><td>TC-021460 (step 2), TC-021496 (step 2), TC-021559 (step 2)</td></tr><tr><td>5</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>164</code></td><td>182</td><td>3</td><td>TC-021459 (step 2), TC-021495 (step 2), TC-021558 (step 2)</td></tr><tr><td>6</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>165</code></td><td>183</td><td>144</td><td>TC-021435, TC-021437, TC-021438, TC-021439, TC-021440, TC-021442, TC-021443, TC-021449, TC-021450, TC-021451, TC-021452, TC-021453, TC-021456, TC-021457, TC-021458, TC-021458 (step 2), TC-021459, TC-021460, TC-021461, TC-021461 (step 2), TC-021462, TC-021466, TC-021468, TC-021469, TC-021470, TC-021471, TC-021472, TC-021473, TC-021474, TC-021475, TC-021477, TC-021478, TC-021479, TC-021480, TC-021482, TC-021483, TC-021488, TC-021489, TC-021490, TC-021491, TC-021494, TC-021494 (step 2), TC-021495, TC-021496, TC-021497, TC-021497 (step 2), TC-021498, TC-021501, TC-021502, TC-021504, TC-021537, TC-021539, TC-021540, TC-021541, TC-021542, TC-021544, TC-021545, TC-021550, TC-021551, TC-021552, TC-021553, TC-021556, TC-021557, TC-021557 (step 2), TC-021558, TC-021559, TC-021560, TC-021560 (step 2), TC-021561, TC-021564, TC-021565, TC-021567, TC-021568, TC-021569, TC-021570, TC-021570 (step 2), TC-021571, TC-021571 (step 2), TC-021571 (step 3), TC-021572, TC-021572 (step 2), TC-021573, TC-021573 (step 2), TC-021574, TC-021574 (step 2), TC-021575, TC-021577, TC-021577 (step 2), TC-021579, TC-021580, TC-021581, TC-021581 (step 2), TC-021582, TC-021582 (step 2), TC-021582 (step 3), TC-021583, TC-021583 (step 2), TC-021584, TC-021584 (step 2), TC-021585, TC-021585 (step 2), TC-021586, TC-021587, TC-021587 (step 2), TC-021588, TC-021600, TC-021601, TC-021602, TC-021602 (step 2), TC-021603, TC-021603 (step 2), TC-021603 (step 3), TC-021604, TC-021604 (step 2), TC-021605, TC-021605 (step 2), TC-021606, TC-021606 (step 2), TC-021607, TC-021608, TC-021608 (step 2), TC-021609, TC-021610, TC-021611, TC-021611 (step 2), TC-021612, TC-021612 (step 2), TC-021613, TC-021615, TC-021615 (step 2), TC-021616, TC-021617, TC-021617 (step 2), TC-021618, TC-021618 (step 2), TC-021619, TC-021620, TC-021626, TC-021627, TC-021627 (step 2), TC-021628, TC-021628 (step 2), TC-021629, TC-021630</td></tr></tbody></table>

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

**79 test cases · 106 test data files** (68 positive / 11 negative)<br>**DEV status of these test cases:** `pending_sme` 79 · `needs_client_input` 79 · `requires_review` 75<br>**Example:** **TC-021435**<br>**Test case IDs:** TC-021435, TC-021437..TC-021440, TC-021442..TC-021443, TC-021449..TC-021453, TC-021456..TC-021462, TC-021466, TC-021468..TC-021475, TC-021477..TC-021480, TC-021482..TC-021483, TC-021488..TC-021491, TC-021494..TC-021498, TC-021501..TC-021502, TC-021504, TC-021568..TC-021575, TC-021577, TC-021579..TC-021588, TC-021610..TC-021613, TC-021615..TC-021620, TC-021631..TC-021632, TC-021634..TC-021635<br>

<details><summary>All 79 test cases (ID - name)</summary>

• **TC-021435** (BR79_TS1_TC1) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)<br>• TC-021437 (BR79_TS1_TC2) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved<br>• TC-021438 (BR79_TS1_TC3) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved<br>• TC-021439 (BR79_TS1_TC4) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-021440 (BR79_TS1_TC5) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Customer Name → approved<br>• TC-021442 (BR79_TS1_TC6) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-021443 (BR79_TS1_TC7) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Cardholder Language → approved<br>• TC-021449 (BR79_TS1_TC8) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (US / Canada terminal with the table sent (not validated)) → approved (to confirm)<br>• TC-021450 (BR79_TS1_TC9) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm)<br>• TC-021451 (BR79_TS1_TC10) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved<br>• TC-021452 (BR79_TS1_TC11) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = online_pin → approved<br>• TC-021453 (BR79_TS1_TC12) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fleet Data Segment sent → approved (to confirm)<br>• TC-021456 (BR79_TS1_TC13) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 with the table sent) → approved<br>• TC-021457 (BR79_TS1_TC14) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 without the table) → declined (to confirm)<br>• TC-021458 (BR79_TS1_TC15) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-021459 (BR79_TS1_TC16) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-021460 (BR79_TS1_TC17) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-021461 (BR79_TS1_TC18) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-021462 (BR79_TS1_TC19) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-021466 (BR79_TS1_TC20) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-021468 (BR79_TS1_TC21) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-021469 (BR79_TS1_TC22) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-021470 (BR79_TS1_TC23) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-021471 (BR79_TS1_TC24) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Time-out Reversal (support to confirm) → outcome awaits SME<br>• TC-021472 (BR79_TS1_TC25) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → outcome awaits SME<br>• TC-021473 (BR79_TS1_TC26) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Balance Inquiry (support to confirm) → outcome awaits SME<br>• TC-021474 (BR79_TS1_TC27) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME<br>• TC-021475 (BR79_TS2_TC1) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-021477 (BR79_TS2_TC2) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-021478 (BR79_TS2_TC3) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-021479 (BR79_TS2_TC4) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-021480 (BR79_TS2_TC5) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-021482 (BR79_TS2_TC6) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-021483 (BR79_TS2_TC7) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-021488 (BR79_TS2_TC8) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-021489 (BR79_TS2_TC9) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-021490 (BR79_TS2_TC10) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-021491 (BR79_TS2_TC11) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fleet Data Segment sent → approved (to confirm) (support to confirm)<br>• TC-021494 (BR79_TS2_TC12) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-021495 (BR79_TS2_TC13) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-021496 (BR79_TS2_TC14) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-021497 (BR79_TS2_TC15) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021498 (BR79_TS2_TC16) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021501 (BR79_TS2_TC17) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-021502 (BR79_TS2_TC18) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-021504 (BR79_TS2_TC19) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-021568 (BR79_TS5_TC1) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm)<br>• TC-021569 (BR79_TS5_TC2) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only with Fleet Data Segment sent → approved (to confirm)<br>• TC-021570 (BR79_TS5_TC3) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved<br>• TC-021571 (BR79_TS5_TC4) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-021572 (BR79_TS5_TC5) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm)<br>• TC-021573 (BR79_TS5_TC6) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm)<br>• TC-021574 (BR79_TS5_TC7) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-021575 (BR79_TS5_TC8) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-021577 (BR79_TS5_TC9) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-021579 (BR79_TS6_TC2) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) (support to confirm)<br>• TC-021580 (BR79_TS6_TC3) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Fleet Data Segment sent → approved (to confirm) (support to confirm)<br>• TC-021581 (BR79_TS6_TC4) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-021582 (BR79_TS6_TC5) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-021583 (BR79_TS6_TC6) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-021584 (BR79_TS6_TC7) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-021585 (BR79_TS6_TC8) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021586 (BR79_TS6_TC9) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021587 (BR79_TS6_TC10) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-021588 (BR79_TS6_TC11) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-021610 (BR79_TS9_TC3) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm)<br>• TC-021611 (BR79_TS9_TC4) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved<br>• TC-021612 (BR79_TS9_TC5) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved<br>• TC-021613 (BR79_TS9_TC6) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-021615 (BR79_TS9_TC7) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return (not supported for this card) → declined (to confirm)<br>• TC-021616 (BR79_TS10_TC1) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-021617 (BR79_TS10_TC2) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved (support to confirm)<br>• TC-021618 (BR79_TS10_TC3) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved (support to confirm)<br>• TC-021619 (BR79_TS10_TC4) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021620 (BR79_TS10_TC5) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-021631 (BR79_TS6_TC1) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only Product Code one byte over its documented maximum length (3) → declined (support to confirm)<br>• TC-021632 (BR79_TS9_TC1) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return Required field Account Number omitted → declined<br>• TC-021634 (BR79_TS57_TC1) - BUYPASS ATL105 Gascard Fleet SAMPLE Petroleum POS Magnetic Stripe Authorization Only Driver/Identification Number one byte over its documented maximum length (10) → declined<br>• TC-021635 (BR79_TS9_TC2) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return Required field Terminal Identifier omitted → declined

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field format)<br>`D-FLD-013` · High

</td>
<td align="left" valign="top">

**For a Track 2 read, Account Number plus Card Discretionary Block Data is at most 37 characters.**<br><br>**Why this is a defect:** 2026-5 limits the combined Account Number and Card Discretionary Block Data to 37 characters for Track 2 data.<br><br>**Effect:** The track data cannot come from a real card; the host rejects or truncates it, so card-present swipe tests use impossible data.<br><br>**Fix:** Use a realistic Track 2: account number + = + YYMM + service code + discretionary data, 37 characters at most.<br><br>**Review:** ❌ confirmed - Account Number (24) plus Card Discretionary Block Data (51) exceed the 37-character Track 2 limit (p.371) on magnetic-stripe track reads (PAN Entry Mode 90/91/80/02, p.638).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.371 (13-31)**, 13.2 Element 12 Card Discretionary Block Data: "Account Number and Card Discretionary Block Data combined do not exceed 76 characters for Track 1 or 37 characters for Track 2." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=371>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.638 (J-1)**, Appendix J Valid Point-of-Service Entry Mode Codes: "Magnetic stripe read with full track data1 sent to the host" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=638>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.638 (J-1)**, Appendix J Valid Point-of-Service Entry Mode Codes: "Full contactless magnetic stripe read with track data1 sent to the host" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=638>)

</td>
<td align="left" valign="top">

**Worked example - TC-021435** (BR79_TS1_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-021435.json](<../../../Full-run-11_Dec/gascard_fleet/test_data/TD-TC-021435.json>))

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
        "CardType": "081"
      },
      "AccountNumber": "744777852585840966743015",
      "CardDiscretionaryBlockData": "202550909906943097093555455722462308430826010851713",  // ❌ ACTUAL "202550909906943097093555455722462308430826010851713" → ✅ EXPECTED: Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)  [D-FLD-013]
      "EncryptedPINBlockData": "58972D2DC3A76F5509BDD91CD9BBEB1B6DE5",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "214351",
      "ApprovalNumber": "5ALIKR",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "2746066389",
      "JobNumber": "4894326739",
      "DriverIdentificationNumber": "7293101019",
      "FleetEmployeeNumber": "3360233309",
      "License": "9067427669",
      "JobID": "920575396935",
      "Department": "705066419212",
      "CustomerData": "977901389999",
      "UserID": "133597921188",
      "VehicleID": "89686384",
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

**What is wrong:** Step 1 **Standard Message Data Segment → CardDiscretionaryBlockData**<br>• **Actual** = `202550909906943097093555455722462308430826010851713` ❌<br>• **Expected** = Account Number + Card Discretionary Block Data of at most 37 characters (Track 2) ✅<br>• **Note**: PAN Entry Mode 90: Account Number 24 + Card Discretionary Block Data 51 = 75 characters<br><br>**Check by hand:** [TD-TC-021435.json](<../../../Full-run-11_Dec/gascard_fleet/test_data/TD-TC-021435.json>) → `/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData` → [PDF p.371](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=371>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 106 occurrences of D-FLD-013 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>012696217551287273944888266702122261772150726323111</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-021572, TC-021572 (step 2)</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>029695918891590423740803955790880749570593499700631</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-021496 (step 2)</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>031935925798326731565275767074913847344668140435645</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-021473</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>055715022743093240808282287628616741517202750695791</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-021585, TC-021585 (step 2)</td></tr><tr><td>5</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>057537339439951177478511937281739317088150710820572</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-021612, TC-021612 (step 2)</td></tr><tr><td>6</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>059207287509027347441794700858366920798915927435849</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-021583, TC-021583 (step 2)</td></tr><tr><td>7</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>080166020181914781716391970635439549879527267639521</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-021582, TC-021582 (step 2), TC-021582 (step 3)</td></tr><tr><td>8</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>087422581559652996629742553228965627263757791022681</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>13</td><td>TC-021475, TC-021477, TC-021478, TC-021479, TC-021480, TC-021482, TC-021483, TC-021488, TC-021489, TC-021490, TC-021501, TC-021502, TC-021504</td></tr><tr><td>9</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>089179626222958547131599958063955272519121360299598</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-021460</td></tr><tr><td>10</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>098778452512746100225593605640175680382666887927085</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-021579, TC-021588</td></tr><tr><td>11</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>103850684332148302603680938042952280328276412627030</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-021494, TC-021494 (step 2)</td></tr><tr><td>12</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>110914811299176910627408362754051594148259556369195</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-021460 (step 2)</td></tr><tr><td>13</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>115063472408962512413005502234142453779625703428492</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-021458, TC-021458 (step 2)</td></tr><tr><td>14</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>144372664524447401815443880757467699750308574469677</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-021580</td></tr><tr><td>15</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>144391993311057398445658606078791191490962763699743</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-021616, TC-021620</td></tr><tr><td>16</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>150143788103549171811274529272388418194406579980568</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-021587, TC-021587 (step 2)</td></tr><tr><td>17</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>162523070705627566269378757642410035290434528096711</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-021611, TC-021611 (step 2)</td></tr><tr><td>18</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>193361495538820729377568784081077198654166767822365</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-021586</td></tr><tr><td>19</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>202550909906943097093555455722462308430826010851713</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>15</td><td>TC-021435, TC-021437, TC-021438, TC-021439, TC-021440, TC-021442, TC-021443, TC-021449, TC-021450, TC-021451, TC-021452, TC-021456, TC-021457, TC-021466, TC-021468</td></tr><tr><td>20</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>218728933366145563602885062756873731023977691456005</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-021491</td></tr><tr><td>21</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>244930271501756174175020636143786728351196438734047</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-021610</td></tr><tr><td>22</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>247107380475865467157482577875758802892564435978406</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-021496</td></tr><tr><td>23</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>253372762994095925620015817434910452458621518295579</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-021498</td></tr><tr><td>24</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>257177041127166598732842558688884258469160731152826</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-021495, TC-021495 (step 2)</td></tr><tr><td>25</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>257901270928106729377936066827165887515490210135882</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-021618, TC-021618 (step 2)</td></tr><tr><td>26</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>276495599006618027691062902128949365069582080758524</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-021462</td></tr><tr><td>27</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>303825751459276158981912747029984250900830246875883</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-021574, TC-021574 (step 2)</td></tr><tr><td>28</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>316567883427676115357398344497605017623702577141830</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-021632</td></tr><tr><td>29</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>321559138748956728360638787510411039331969832982056</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-021497, TC-021497 (step 2)</td></tr><tr><td>30</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>327272299677354296296590513837250915795788370359042</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-021584, TC-021584 (step 2)</td></tr><tr><td>31</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>345966736196709582196627311603368974166550511252870</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-021634</td></tr><tr><td>32</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>361701686907921053914822338192836662642044730893712</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-021459, TC-021459 (step 2)</td></tr><tr><td>33</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>461800562633111554699089542546180153377281784688610</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-021568</td></tr><tr><td>34</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>479202275900989848476821141896990186570376530229882</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-021469</td></tr><tr><td>35</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>481330057364517215612569411564118485373911970448112</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-021461, TC-021461 (step 2)</td></tr><tr><td>36</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>484430606884521165444137399578054582396070133449895</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-021613</td></tr><tr><td>37</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>529633988296819408283691599502077228513879975263904</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-021474</td></tr><tr><td>38</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>556471372313046190978659602542801565107549894694459</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-021581, TC-021581 (step 2)</td></tr><tr><td>39</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>570154316127001684697097994488880982978350819313679</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-021471</td></tr><tr><td>40</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>573235559837682988979878528691821632667222989223132</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-021571, TC-021571 (step 2), TC-021571 (step 3)</td></tr><tr><td>41</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>681428142014202124593811663467599054338075331154761</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-021577, TC-021577 (step 2)</td></tr><tr><td>42</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>691225070934580866701359239781714872920795720992299</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-021615, TC-021615 (step 2)</td></tr><tr><td>43</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>730221501176525785129144253594119488388712732308680</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-021631</td></tr><tr><td>44</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>734093760926005643126307758059577689065085896671663</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-021619</td></tr><tr><td>45</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>814668902839171515833838498671365438297069940712565</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-021470</td></tr><tr><td>46</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>819522017418682353310964585733828053577289828037255</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-021617, TC-021617 (step 2)</td></tr><tr><td>47</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>819924496036356518348441162887148890362273268778870</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-021472</td></tr><tr><td>48</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>852534528451313095091923393709061664005698411922429</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-021569</td></tr><tr><td>49</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>858074331495920305940898802897505201650701341510625</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-021570, TC-021570 (step 2)</td></tr><tr><td>50</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>898886257220838942051169397371437372892591407240270</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-021575</td></tr><tr><td>51</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>902944028752430989226361942299044340830419803911482</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-021635</td></tr><tr><td>52</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>950998647540468753841902514538303950590926999785730</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-021573, TC-021573 (step 2)</td></tr><tr><td>53</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>967014461716177621519347245571761017977296922315693</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-021453</td></tr></tbody></table>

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

**81 test cases · 81 test data files** (77 positive / 4 negative)<br>**DEV status of these test cases:** `pending_sme` 81 · `needs_client_input` 81 · `requires_review` 81<br>**Example:** **TC-021435**<br>**Test case IDs:** TC-021435, TC-021437..TC-021440, TC-021442..TC-021443, TC-021449..TC-021453, TC-021456..TC-021462, TC-021466, TC-021468..TC-021469, TC-021475, TC-021477..TC-021480, TC-021482..TC-021483, TC-021488..TC-021491, TC-021494..TC-021498, TC-021501..TC-021502, TC-021504..TC-021505, TC-021507..TC-021510, TC-021512..TC-021513, TC-021519..TC-021522, TC-021525..TC-021530, TC-021533..TC-021534, TC-021536..TC-021537, TC-021539..TC-021542, TC-021544..TC-021545, TC-021550..TC-021553, TC-021556..TC-021561, TC-021564..TC-021565, TC-021567<br>

<details><summary>All 81 test cases (ID - name)</summary>

• **TC-021435** (BR79_TS1_TC1) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)<br>• TC-021437 (BR79_TS1_TC2) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved<br>• TC-021438 (BR79_TS1_TC3) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved<br>• TC-021439 (BR79_TS1_TC4) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-021440 (BR79_TS1_TC5) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Customer Name → approved<br>• TC-021442 (BR79_TS1_TC6) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-021443 (BR79_TS1_TC7) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Cardholder Language → approved<br>• TC-021449 (BR79_TS1_TC8) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (US / Canada terminal with the table sent (not validated)) → approved (to confirm)<br>• TC-021450 (BR79_TS1_TC9) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm)<br>• TC-021451 (BR79_TS1_TC10) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved<br>• TC-021452 (BR79_TS1_TC11) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = online_pin → approved<br>• TC-021453 (BR79_TS1_TC12) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fleet Data Segment sent → approved (to confirm)<br>• TC-021456 (BR79_TS1_TC13) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 with the table sent) → approved<br>• TC-021457 (BR79_TS1_TC14) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 without the table) → declined (to confirm)<br>• TC-021458 (BR79_TS1_TC15) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-021459 (BR79_TS1_TC16) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-021460 (BR79_TS1_TC17) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-021461 (BR79_TS1_TC18) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-021462 (BR79_TS1_TC19) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-021466 (BR79_TS1_TC20) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-021468 (BR79_TS1_TC21) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-021469 (BR79_TS1_TC22) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-021475 (BR79_TS2_TC1) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-021477 (BR79_TS2_TC2) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-021478 (BR79_TS2_TC3) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-021479 (BR79_TS2_TC4) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-021480 (BR79_TS2_TC5) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-021482 (BR79_TS2_TC6) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-021483 (BR79_TS2_TC7) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-021488 (BR79_TS2_TC8) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-021489 (BR79_TS2_TC9) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-021490 (BR79_TS2_TC10) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-021491 (BR79_TS2_TC11) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fleet Data Segment sent → approved (to confirm) (support to confirm)<br>• TC-021494 (BR79_TS2_TC12) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-021495 (BR79_TS2_TC13) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-021496 (BR79_TS2_TC14) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-021497 (BR79_TS2_TC15) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021498 (BR79_TS2_TC16) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021501 (BR79_TS2_TC17) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-021502 (BR79_TS2_TC18) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-021504 (BR79_TS2_TC19) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-021505 (BR79_TS3_TC1) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-021507 (BR79_TS3_TC2) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-021508 (BR79_TS3_TC3) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-021509 (BR79_TS3_TC4) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-021510 (BR79_TS3_TC5) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-021512 (BR79_TS3_TC6) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-021513 (BR79_TS3_TC7) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-021519 (BR79_TS3_TC8) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-021520 (BR79_TS3_TC9) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-021521 (BR79_TS3_TC10) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-021522 (BR79_TS3_TC11) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Fleet Data Segment sent → approved (to confirm) (support to confirm)<br>• TC-021525 (BR79_TS3_TC12) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with track = 1 → approved (support to confirm)<br>• TC-021526 (BR79_TS3_TC13) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-021527 (BR79_TS3_TC14) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-021528 (BR79_TS3_TC15) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-021529 (BR79_TS3_TC16) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021530 (BR79_TS3_TC17) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021533 (BR79_TS3_TC18) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-021534 (BR79_TS3_TC19) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-021536 (BR79_TS3_TC20) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-021537 (BR79_TS4_TC1) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-021539 (BR79_TS4_TC2) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-021540 (BR79_TS4_TC3) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-021541 (BR79_TS4_TC4) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-021542 (BR79_TS4_TC5) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-021544 (BR79_TS4_TC6) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-021545 (BR79_TS4_TC7) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-021550 (BR79_TS4_TC8) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-021551 (BR79_TS4_TC9) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-021552 (BR79_TS4_TC10) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-021553 (BR79_TS4_TC11) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fleet Data Segment sent → approved (to confirm) (support to confirm)<br>• TC-021556 (BR79_TS4_TC12) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)<br>• TC-021557 (BR79_TS4_TC13) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-021558 (BR79_TS4_TC14) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-021559 (BR79_TS4_TC15) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-021560 (BR79_TS4_TC16) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021561 (BR79_TS4_TC17) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021564 (BR79_TS4_TC18) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-021565 (BR79_TS4_TC19) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-021567 (BR79_TS4_TC20) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field presence)<br>`D-PRS-002` · High

</td>
<td align="left" valign="top">

**An original purchase request (not a completion of a prior authorization) must not carry an Approval Number.**<br><br>**Why this is a defect:** 2026-5 states that a Purchase Request that includes an Approval Number is considered preauthorized and BUYPASS does not go out for authorization.<br><br>**Effect:** The host treats the purchase as an already-approved completion, so the issuer authorization the test intends to exercise never happens.<br><br>**Fix:** Leave Approval Number empty (keep its Field Separator) on original purchase requests; populate it only on completions and reversals that reference a prior approval.<br><br>**Review:** ❌ confirmed - A new purchase carries an Approval Number, so per Element 5 (p.368) the Purchase Request is treated as preauthorized and is not authorized online.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.368 (13-28)**, 13.2 Element 5 Approval Number: "If it is included in a Purchase Request, then the Purchase Request is considered preauthorized, and BUYPASS does not go out for authorization." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=368>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.545 (G-1)**, Appendix G Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=545>)

</td>
<td align="left" valign="top">

**Worked example - TC-021435** (BR79_TS1_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-021435.json](<../../../Full-run-11_Dec/gascard_fleet/test_data/TD-TC-021435.json>))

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
        "CardType": "081"
      },
      "AccountNumber": "744777852585840966743015",
      "CardDiscretionaryBlockData": "202550909906943097093555455722462308430826010851713",
      "EncryptedPINBlockData": "58972D2DC3A76F5509BDD91CD9BBEB1B6DE5",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "214351",
      "ApprovalNumber": "5ALIKR",  // ❌ ACTUAL "5ALIKR" → ✅ EXPECTED: (not populated on an original Purchase request)  [D-PRS-002]
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "2746066389",
      "JobNumber": "4894326739",
      "DriverIdentificationNumber": "7293101019",
      "FleetEmployeeNumber": "3360233309",
      "License": "9067427669",
      "JobID": "920575396935",
      "Department": "705066419212",
      "CustomerData": "977901389999",
      "UserID": "133597921188",
      "VehicleID": "89686384",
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

**What is wrong:** Step 1 **Standard Message Data Segment → ApprovalNumber**<br>• **Actual** = `5ALIKR` ❌<br>• **Expected** = (not populated on an original Purchase request) ✅<br><br>**Check by hand:** [TD-TC-021435.json](<../../../Full-run-11_Dec/gascard_fleet/test_data/TD-TC-021435.json>) → `/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber` → [PDF p.368](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=368>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 81 occurrences of D-PRS-002 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>0EMO5G</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-021528</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>13A215</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-021459</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>1OSDFT</code></td><td>(not populated on an original Purchase request)</td><td>15</td><td>TC-021505, TC-021507, TC-021508, TC-021509, TC-021510, TC-021512, TC-021513, TC-021519, TC-021520, TC-021521, TC-021522, TC-021525, TC-021533, TC-021534, TC-021536</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>255N2K</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-021560</td></tr><tr><td>5</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>25LKT8</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-021557</td></tr><tr><td>6</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>3AQELK</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-021458</td></tr><tr><td>7</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>4E1I4B</code></td><td>(not populated on an original Purchase request)</td><td>15</td><td>TC-021537, TC-021539, TC-021540, TC-021541, TC-021542, TC-021544, TC-021545, TC-021550, TC-021551, TC-021552, TC-021553, TC-021556, TC-021564, TC-021565, TC-021567</td></tr><tr><td>8</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>5ALIKR</code></td><td>(not populated on an original Purchase request)</td><td>17</td><td>TC-021435, TC-021437, TC-021438, TC-021439, TC-021440, TC-021442, TC-021443, TC-021449, TC-021450, TC-021451, TC-021452, TC-021453, TC-021456, TC-021457, TC-021466, TC-021468, TC-021469</td></tr><tr><td>9</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>9P94AY</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-021497</td></tr><tr><td>10</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>B37KO3</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-021495</td></tr><tr><td>11</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>BDPSIB</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-021494</td></tr><tr><td>12</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>CIPP3Y</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-021527</td></tr><tr><td>13</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>H6XXCE</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-021561</td></tr><tr><td>14</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>NS105N</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-021461</td></tr><tr><td>15</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>PJCS61</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-021558</td></tr><tr><td>16</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>QJTCE5</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-021496</td></tr><tr><td>17</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>U2XM6K</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-021559</td></tr><tr><td>18</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>UCJRRE</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-021526</td></tr><tr><td>19</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>VDYGXS</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-021529</td></tr><tr><td>20</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>VHWPJQ</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-021530</td></tr><tr><td>21</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>X1ZQ7P</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-021462</td></tr><tr><td>22</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>XEH978</code></td><td>(not populated on an original Purchase request)</td><td>14</td><td>TC-021475, TC-021477, TC-021478, TC-021479, TC-021480, TC-021482, TC-021483, TC-021488, TC-021489, TC-021490, TC-021491, TC-021501, TC-021502, TC-021504</td></tr><tr><td>23</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>XOKTU2</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-021460</td></tr><tr><td>24</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>ZY66FC</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-021498</td></tr></tbody></table>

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

**20 test cases · 20 test data files** (20 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 20 · `needs_client_input` 20 · `requires_review` 20<br>**Example:** **TC-021461**<br>**Test case IDs:** TC-021461..TC-021462, TC-021497..TC-021498, TC-021529..TC-021530, TC-021560..TC-021561, TC-021574..TC-021575, TC-021585..TC-021586, TC-021595..TC-021596, TC-021606..TC-021607, TC-021613, TC-021619, TC-021624, TC-021629<br>

<details><summary>All 20 test cases (ID - name)</summary>

• **TC-021461** (BR79_TS1_TC18) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-021462 (BR79_TS1_TC19) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-021497 (BR79_TS2_TC15) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021498 (BR79_TS2_TC16) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021529 (BR79_TS3_TC16) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021530 (BR79_TS3_TC17) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021560 (BR79_TS4_TC16) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021561 (BR79_TS4_TC17) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021574 (BR79_TS5_TC7) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-021575 (BR79_TS5_TC8) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-021585 (BR79_TS6_TC8) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021586 (BR79_TS6_TC9) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021595 (BR79_TS7_TC7) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021596 (BR79_TS7_TC8) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021606 (BR79_TS8_TC7) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021607 (BR79_TS8_TC8) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021613 (BR79_TS9_TC6) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-021619 (BR79_TS10_TC4) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021624 (BR79_TS11_TC4) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021629 (BR79_TS12_TC4) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 105 Totals data)<br>`D-TOT-010` · High

</td>
<td align="left" valign="top">

**Every Totals Request carries the merchant's totals password: up to six digits, right-aligned with spaces when shorter.**<br><br>**Why this is a defect:** ATL105 2026-5 states that the password is required for a totals request and is matched against the password in the merchant profile at BUYPASS.<br><br>**Effect:** Without the password the host cannot match the merchant profile, so the approved totals the test expects cannot be returned.<br><br>**Fix:** Populate Password with the merchant profile password, right-aligned with spaces to six characters.<br><br>**Review:** ❌ confirmed - The Totals Request has no Password although Element 65 (p.396) requires it for a totals request.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.396 (13-56)**, 13.2 Element 65 Password: "Password required for totals request or electronic mail request. This is matched against the password defined in the merchant's profile at BUYPASS. If entry is less than six characters long, right-align the entry using spaces." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=396>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.77 (9-13)**, 9.3 Host Totals: "When requesting host totals, the device displays a prompt for entering a password and date. The password must match the data in the BUYPASS merchant profile that is obtained via a Table Load." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=77>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.235 (12-18)**, 12.6 Totals Data Segment: "7 65 Password 6 C Identifies the end-of-day function's password." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=235>)

</td>
<td align="left" valign="top">

**Worked example - TC-021461** (BR79_TS1_TC18) · Positive · running_total<br>**Name:** *BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request; step 2 reversal (Transaction Type 8, entry mode 90) → Financial Transaction Request; step 3 totals (Transaction Type None, entry mode None) → Totals Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-021461.step1.purchase.json](<../../../Full-run-11_Dec/gascard_fleet/test_data/TD-TC-021461.step1.purchase.json>))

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
        "CardType": "081"
      },
      "AccountNumber": "157561836315155852319492",
      "CardDiscretionaryBlockData": "481330057364517215612569411564118485373911970448112",
      "EncryptedPINBlockData": "0A823D291AE1C12899B57895268FA9720B5B",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "214611",
      "ApprovalNumber": "NS105N",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "3767017240",
      "JobNumber": "6316495280",
      "DriverIdentificationNumber": "0546689748",
      "FleetEmployeeNumber": "0877106085",
      "License": "2529511620",
      "JobID": "503532621174",
      "Department": "536423560327",
      "CustomerData": "093889866265",
      "UserID": "284186021527",
      "VehicleID": "19795424",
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

<br>**Step 2 - reversal - Financial Transaction Request** ([TD-TC-021461.step2.reversal.json](<../../../Full-run-11_Dec/gascard_fleet/test_data/TD-TC-021461.step2.reversal.json>))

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
        "CardType": "081"
      },
      "AccountNumber": "157561836315155852319492",
      "CardDiscretionaryBlockData": "481330057364517215612569411564118485373911970448112",
      "EncryptedPINBlockData": "1F144C91731071F6C5B5525FAD18AF37C07B",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "214611",
      "ApprovalNumber": "8NO6QL",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "8752738593",
      "JobNumber": "8106668715",
      "DriverIdentificationNumber": "6511397573",
      "FleetEmployeeNumber": "4560401837",
      "License": "6979140244",
      "JobID": "737897299877",
      "Department": "768719875767",
      "CustomerData": "110282019714",
      "UserID": "853611704928",
      "VehicleID": "14912607",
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

<br>**Step 3 - totals - Totals Request** ([TD-TC-021461.step3.totals.json](<../../../Full-run-11_Dec/gascard_fleet/test_data/TD-TC-021461.step3.totals.json>))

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
      "HardwareVersion": "Y23T72J2",
      "SoftwareVersion": "XM656X1P",
      "FirmwareVersion": "MM0WN2MJ",
      "SequenceNumber": "214612",
      "CurrencyCode": "840",
      "GrandTotal": "00000000"
    }
  }
}
```

**What is wrong:** Step 3 **Totals Data Segment → Password**<br>• **Actual** = `(empty)` ❌<br>• **Expected** = merchant password: up to 6 digits, right-aligned with spaces to 6 ✅<br>• **Note**: Password is required for a Totals Request<br><br>**Check by hand:** [TD-TC-021461.step3.totals.json](<../../../Full-run-11_Dec/gascard_fleet/test_data/TD-TC-021461.step3.totals.json>) → `/Totals Request/Totals Data Segment/Password` → [PDF p.396](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=396>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 20 occurrences of D-TOT-010 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Totals Request/Totals Data Segment/Password</code></td><td><code>(empty)</code></td><td>merchant password: up to 6 digits, right-aligned with spaces to 6</td><td>20</td><td>TC-021461 (step 3), TC-021462 (step 2), TC-021497 (step 3), TC-021498 (step 2), TC-021529 (step 3), TC-021530 (step 2), TC-021560 (step 3), TC-021561 (step 2), TC-021574 (step 3), TC-021575 (step 2), TC-021585 (step 3), TC-021586 (step 2), TC-021595 (step 3), TC-021596 (step 2), TC-021606 (step 3), TC-021607 (step 2), TC-021613 (step 2), TC-021619 (step 2), TC-021624 (step 2), TC-021629 (step 2)</td></tr></tbody></table>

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

**8 test cases · 8 test data files** (8 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 8 · `needs_client_input` 8 · `requires_review` 8<br>**Example:** **TC-021459**<br>**Test case IDs:** TC-021459..TC-021460, TC-021495..TC-021496, TC-021527..TC-021528, TC-021558..TC-021559<br>

<details><summary>All 8 test cases (ID - name)</summary>

• **TC-021459** (BR79_TS1_TC16) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-021460 (BR79_TS1_TC17) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-021495 (BR79_TS2_TC13) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-021496 (BR79_TS2_TC14) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-021527 (BR79_TS3_TC14) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-021528 (BR79_TS3_TC15) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-021558 (BR79_TS4_TC14) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-021559 (BR79_TS4_TC15) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 102 Product Code data)<br>`D-PRD-008` · High

</td>
<td align="left" valign="top">

**The Product Amounts in the Product Code Data Segment, with negative codes subtracted, add up to the sum of Fuel Purchase Amount, Nonfuel Amount, Tax Amount and Cash Amount in the Standard Message Data Segment.**<br><br>**Why this is a defect:** ATL105 2026-5 requires the total of product amounts in the segment to equal the total of the fuel, nonfuel, tax and cash amounts in the Standard Message Data Segment.<br><br>**Effect:** The request contradicts itself, so the host can reject it and the transaction amount under test is not the one described by the product data.<br><br>**Fix:** Align the product lines with the Standard Message amounts so that both totals are equal.<br><br>**Review:** ❌ confirmed - On follow-up steps the DEV fills Nonfuel Amount and the single Product Amount from the same response value (runtime link, provisional) but keeps Fuel Purchase, Tax and Cash Amount at the literal value 1, so the product total is 3 short of the Segment 100 total whatever the response value is (p.229).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.229 (12-12)**, 12.3 Product Code Data Segment: "The total of product amounts in the segment must equal the total of the amounts [Element No. 41 (Fuel Purchase Amount), Element No. 58 (Nonfuel Amount), Element No. 99 (Tax Amount) and Element No. 17 (Cash Amount)] in the Standard Message Data Segment (Data Segment No. 100)." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=229>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.230 (12-13)**, 12.3 Product Code Data Segment: "5 77 Product Code 3 R Identifies the type of product sold or applicable discounts and/or coupons (negative Product Codes)." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=230>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.543 (F-21)**, Appendix F. Valid Payment Systems Product Codes: "Negative Codes (Code Nos. 900-949)" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=543>)

</td>
<td align="left" valign="top">

**Worked example - TC-021459** (BR79_TS1_TC16) · Positive · valid_flow<br>**Name:** *BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request; step 2 void (Transaction Type 8, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-021459.step1.purchase.json](<../../../Full-run-11_Dec/gascard_fleet/test_data/TD-TC-021459.step1.purchase.json>))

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
        "CardType": "081"
      },
      "AccountNumber": "524288205116889541244468",
      "CardDiscretionaryBlockData": "361701686907921053914822338192836662642044730893712",
      "EncryptedPINBlockData": "DAFFC85E254F6B509534653B30F65608A4EB",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "214591",
      "ApprovalNumber": "13A215",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "2651861052",
      "JobNumber": "9602627262",
      "DriverIdentificationNumber": "1128472278",
      "FleetEmployeeNumber": "9250633407",
      "License": "1986658724",
      "JobID": "802159990902",
      "Department": "780339570990",
      "CustomerData": "766563772201",
      "UserID": "954319962260",
      "VehicleID": "19321524",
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

<br>**Step 2 - void - Financial Transaction Request** ([TD-TC-021459.step2.void.json](<../../../Full-run-11_Dec/gascard_fleet/test_data/TD-TC-021459.step2.void.json>))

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
        "CardType": "081"
      },
      "AccountNumber": "524288205116889541244468",
      "CardDiscretionaryBlockData": "361701686907921053914822338192836662642044730893712",
      "EncryptedPINBlockData": "5A632A4F5B218A35C90A63005220DBF6C346",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "750",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "214591",
      "ApprovalNumber": "444NG4",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "1873679834",
      "JobNumber": "1963051557",
      "DriverIdentificationNumber": "9437307140",
      "FleetEmployeeNumber": "4114992968",
      "License": "5372955028",
      "JobID": "211990295397",
      "Department": "017544832550",
      "CustomerData": "399006095117",
      "UserID": "883721508139",
      "VehicleID": "66742808",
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

**What is wrong:** Step 2 **Product Code Data Segment → ProductAmount**<br>• **Actual** = `750` ❌<br>• **Expected** = 753 ✅<br>• **Note**: sum of product amounts 750 vs Segment 100 FuelPurchaseAmount=1 + NonfuelAmount=750 + TaxAmount=1 + CashAmount=1 = 753; the runtime-linked amounts are filled from the same response value on both sides and cancel out, so the request is off by -3 whatever that value is<br><br>**Check by hand:** [TD-TC-021459.step2.void.json](<../../../Full-run-11_Dec/gascard_fleet/test_data/TD-TC-021459.step2.void.json>) → `/Financial Transaction Request/Product Code Data Segment/ProductAmount` → [PDF p.229](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=229>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 8 occurrences of D-PRD-008 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Product Code Data Segment/ProductAmount</code></td><td><code>750</code></td><td>753</td><td>8</td><td>TC-021459 (step 2), TC-021460 (step 2), TC-021495 (step 2), TC-021496 (step 2), TC-021527 (step 2), TC-021528 (step 2), TC-021558 (step 2), TC-021559 (step 2)</td></tr></tbody></table>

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

**4 test cases · 4 test data files** (4 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 4 · `needs_client_input` 4 · `requires_review` 4<br>**Example:** **TC-021468**<br>**Test case IDs:** TC-021468, TC-021504, TC-021536, TC-021567<br>

<details><summary>All 4 test cases (ID - name)</summary>

• **TC-021468** (BR79_TS1_TC21) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-021504 (BR79_TS2_TC19) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-021536 (BR79_TS3_TC20) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-021567 (BR79_TS4_TC20) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-002` · High

</td>
<td align="left" valign="top">

**Each repetition's Variable Information Length must be exactly three digits equal to the number of characters of the Variable Information that follows it (for example 003 for a 3-character value).**<br><br>**Why this is a defect:** 2026-5 defines Element 112 as a fixed 3-byte field identifying the length of Variable Information (Element 113), and Segment 111 has no Field Separators between elements or repetitions, so the host finds each table's end only through this length.<br><br>**Effect:** A wrong or non-numeric length makes the host read too many or too few characters, so this table and every following table are misparsed and the request is rejected or processed with corrupted data.<br><br>**Fix:** Set Variable Information Length to the zero-padded character count of the Variable Information in the same repetition; never leave a placeholder there, because the length follows from the data. Then recompute the Segment Length.<br><br>**Review:** ❌ confirmed - Variable Information Length differs from the length of its own Variable Information (e.g. 002 for 4 characters).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.425 (13-85)**, 13.2 Element 112 Variable Information Length: "Identifies the length of Variable Information (Element No. 113) in the Variable Information Data Segment." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=425>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.425 (13-85)**, 13.2 Element 112 Variable Information Length: "Fixed length of 3 bytes" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=425>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.246 (12-29)**, 12.10 Variable Information Data Segment: "There is a Field Separator between Field Nos. 1 and 2 and between Field No. 2 and Variable Information Section.  Field Separators are not between the elements in Variable Information Section.  Field Separators are not between repetitions of Variable Information Section.  A Field Separator follows the final Variable Information Section." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=246>)

</td>
<td align="left" valign="top">

**Worked example - TC-021468** (BR79_TS1_TC21) · Positive · response_check<br>**Name:** *BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-021468.json](<../../../Full-run-11_Dec/gascard_fleet/test_data/TD-TC-021468.json>))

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
        "CardType": "081"
      },
      "AccountNumber": "744777852585840966743015",
      "CardDiscretionaryBlockData": "202550909906943097093555455722462308430826010851713",
      "EncryptedPINBlockData": "58972D2DC3A76F5509BDD91CD9BBEB1B6DE5",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "214681",
      "ApprovalNumber": "5ALIKR",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "2746066389",
      "JobNumber": "4894326739",
      "DriverIdentificationNumber": "7293101019",
      "FleetEmployeeNumber": "3360233309",
      "License": "9067427669",
      "JobID": "920575396935",
      "Department": "705066419212",
      "CustomerData": "977901389999",
      "UserID": "133597921188",
      "VehicleID": "89686384",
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
          "VariableInformation": "4323"
        }
      ]
    }
  }
}
```

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformationLength**<br>• **Actual** = `002` ❌<br>• **Expected** = 004 ✅<br>• **Corrected value** = `004`<br>• **Note**: Table 004: Variable Information has 4 character(s)<br><br>**Check by hand:** [TD-TC-021468.json](<../../../Full-run-11_Dec/gascard_fleet/test_data/TD-TC-021468.json>) → `/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformationLength` → [PDF p.425](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=425>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 4 occurrences of D-VI-002 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformationLength</code></td><td><code>002</code></td><td>004</td><td>4</td><td>TC-021468, TC-021504, TC-021536, TC-021567</td></tr></tbody></table>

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

**1 test cases · 1 test data files** (1 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 1 · `needs_client_input` 1 · `requires_review` 1<br>**Example:** **TC-021556**<br>**Test case IDs:** TC-021556<br>

<details><summary>All 1 test cases (ID - name)</summary>

• **TC-021556** (BR79_TS4_TC12) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Message structure / Segment Length)<br>`D-MSG-008` · High

</td>
<td align="left" valign="top">

**Field 1 of Data Segment No. 123 is the required Segment Type with the fixed value 123.**<br><br>**Why this is a defect:** 2026-5 defines Segment Type as required (R) with the fixed value 123 for the NFC Payment Tokenization Data Segment; an empty Segment Type does not identify the segment.<br><br>**Effect:** The host cannot recognise the segment, so the tokenization data is ignored or the request is rejected as malformed.<br><br>**Fix:** Set Segment Type to 123 and recompute the Segment Length.<br><br>**Review:** ❌ confirmed - The NFC Payment Tokenization Data Segment is sent with an empty Segment Type; p.267 defines Segment Type as required with the fixed value 123.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.267 (12-50)**, 12.19 NFC Payment Tokenization Data Segment: "This section describes Data Segment No. 123, NFC Payment Tokenization Data Segment" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.267 (12-50)**, 12.19 NFC Payment Tokenization Data Segment: "Identifies the type of data segment being formatted." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.267 (12-50)**, 12.19 NFC Payment Tokenization Data Segment: "Fixed value:  123" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)

</td>
<td align="left" valign="top">

**Worked example - TC-021556** (BR79_TS4_TC12) · Positive · decision_table<br>**Name:** *BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)*<br>**Test case design:** PURCHASE / CONTACTLESS_MOBILE; step 1 purchase (Transaction Type 0, entry mode 82) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-021556.json](<../../../Full-run-11_Dec/gascard_fleet/test_data/TD-TC-021556.json>))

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
        "CardType": "081"
      },
      "AccountNumber": "205257506053308805459221",
      "CardDiscretionaryBlockData": "262684792701565502742486851591531402675540288603547",
      "EncryptedPINBlockData": "A27141B8DE0A13EB43881ED43DAC2C3BBF1A",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "215561",
      "ApprovalNumber": "4E1I4B",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "7536381836",
      "JobNumber": "7429204406",
      "DriverIdentificationNumber": "1854611660",
      "FleetEmployeeNumber": "0703089528",
      "License": "3938185779",
      "JobID": "303584972739",
      "Department": "264476031217",
      "CustomerData": "343236906548",
      "UserID": "150293720274",
      "VehicleID": "60830875",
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
      "TokenPANSuffix": "4615",
      "CryptogramTokenData": "",
      "SafeKeyData": "",
      "SafeKeyResponse": "",
      "TAVVCryptogram": "",
      "TAVVResultCode": ""
    }
  }
}
```

**What is wrong:** Step 1 **NFC Payment Tokenization Data Segment → SegmentType**<br>• **Actual** = `(empty)` ❌<br>• **Expected** = 123 ✅<br>• **Corrected value** = `123`<br>• **Note**: NFC Payment Tokenization Data Segment (Data Segment No. 123)<br><br>**Check by hand:** [TD-TC-021556.json](<../../../Full-run-11_Dec/gascard_fleet/test_data/TD-TC-021556.json>) → `/Financial Transaction Request/NFC Payment Tokenization Data Segment/SegmentType` → [PDF p.267](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 1 occurrences of D-MSG-008 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/NFC Payment Tokenization Data Segment/SegmentType</code></td><td><code>(empty)</code></td><td>123</td><td>1</td><td>TC-021556</td></tr></tbody></table>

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

**8 test cases · 0 test data files** (8 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 8 · `needs_client_input` 8 · `requires_review` 8<br>**Example:** **TC-021611**<br>**Test case IDs:** TC-021611..TC-021612, TC-021617..TC-021618, TC-021622..TC-021623, TC-021627..TC-021628<br>

<details><summary>All 8 test cases (ID - name)</summary>

• **TC-021611** (BR79_TS9_TC4) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved<br>• TC-021612 (BR79_TS9_TC5) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved<br>• TC-021617 (BR79_TS10_TC2) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved (support to confirm)<br>• TC-021618 (BR79_TS10_TC3) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved (support to confirm)<br>• TC-021622 (BR79_TS11_TC2) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved (support to confirm)<br>• TC-021623 (BR79_TS11_TC3) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved (support to confirm)<br>• TC-021627 (BR79_TS12_TC2) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved (support to confirm)<br>• TC-021628 (BR79_TS12_TC3) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test design defect**<br>(Follow-on / lifecycle step)<br>`D-LIF-013` · High

</td>
<td align="left" valign="top">

**A Cancellation (S) and a preauthorized completion must follow an Authorization Only (3, 5 or B); a purchase reversal or void (8) a purchase or completion; a mail/phone reversal (C) a mail/phone purchase; a void of merchandise return (U) a merchandise return.**<br><br>**Why this is a defect:** ATL105 2026-5 Appendix G and the Authorization Only Reversal rules define which original each follow-up type cancels, reverses or completes.<br><br>**Effect:** The host cannot apply the follow-up to the original, so the flow is not a valid lifecycle.<br><br>**Fix:** Use the follow-up transaction type that matches the original (S for authorizations, 8 for purchases, C for mail/phone purchases, U for returns).<br><br>**Review:** ❌ confirmed - A follow-up references an original of the wrong type (e.g. Purchase Reversal 8 after a Merchandise Return 7, whose void is type U per Appendix G).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.546 (G-2)**, Appendix G Valid Transaction Type Codes: "Cancels a stored value card, credit Authorization Only transaction, and debit Authorization Only transaction." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=546>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.409 (13-69)**, 13.2 Element 86 Sequence Number: "The Authorization Only Reversal transaction enables a merchant to reverse the following credit card transactions within required timeframes: POS Authorization Only [Transaction Type code “3”]); POS Mail/Phone Authorization Only [Transaction Type code “B”]); and CAT Authorization Only [Transaction Type code “5”])." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=409>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.409 (13-69)**, 13.2 Element 86 Sequence Number: "In the case of a preauthorized transaction, the Sequence Number in the Purchase/Capture is the same Sequence Number as in the transaction’s Authorization Only request." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=409>)

</td>
<td align="left" valign="top">

**Worked example - TC-021611** (BR79_TS9_TC4) · Positive · valid_flow<br>**Name:** *BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved*<br>**Test case design:** RETURN / MAGSTRIPE; step 1 return (Transaction Type 7, entry mode 90) → Financial Transaction Request; step 2 reversal (Transaction Type 8, entry mode 90) → Financial Transaction Request<br>**Test case record (test_cases.jsonl → /tx_legs/1):**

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

<br>**Step 1 - return - Financial Transaction Request** ([TD-TC-021611.step1.return.json](<../../../Full-run-11_Dec/gascard_fleet/test_data/TD-TC-021611.step1.return.json>))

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
        "CardType": "081"
      },
      "AccountNumber": "666316010434002060598422",
      "CardDiscretionaryBlockData": "162523070705627566269378757642410035290434528096711",
      "EncryptedPINBlockData": "B173E50DB80BF0B61B793D4FF3F7204051A5",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "216111",
      "ApprovalNumber": "VH8I41",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "6047835622",
      "JobNumber": "5318904575",
      "DriverIdentificationNumber": "2134615591",
      "FleetEmployeeNumber": "4682454042",
      "License": "2450444877",
      "JobID": "659084785633",
      "Department": "847475661640",
      "CustomerData": "618810624691",
      "UserID": "661777437170",
      "VehicleID": "03595782",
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

<br>**Step 2 - reversal - Financial Transaction Request** ([TD-TC-021611.step2.reversal.json](<../../../Full-run-11_Dec/gascard_fleet/test_data/TD-TC-021611.step2.reversal.json>))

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
        "CardType": "081"
      },
      "AccountNumber": "666316010434002060598422",
      "CardDiscretionaryBlockData": "162523070705627566269378757642410035290434528096711",
      "EncryptedPINBlockData": "B222FD1CD2A055F062A34EAAC026633A1102",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "216111",
      "ApprovalNumber": "8Z9ZVE",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "5252688310",
      "JobNumber": "7049737584",
      "DriverIdentificationNumber": "8978036987",
      "FleetEmployeeNumber": "1893062076",
      "License": "1302670550",
      "JobID": "217553726209",
      "Department": "776097083469",
      "CustomerData": "354654797424",
      "UserID": "443284312321",
      "VehicleID": "72700086",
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

**What is wrong:** `/tx_legs/1/code`<br>• **Actual** = `reversal/void 8 (Purchase reversal) at step 2 follows step 1 7 (Merchandise return)` ❌<br>• **Expected** = reversal/void of a Purchase/Capture (0, 4 or 6) or a preauthorized completion ✅<br>• **Note**: follow-up type does not match its original<br><br>**Check by hand:** [test_cases.jsonl](<../../../Full-run-11_Dec/gascard_fleet/test_cases/test_cases.jsonl>) → `/tx_legs/1/code` → [PDF p.546](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=546>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 8 occurrences of D-LIF-013 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/tx_legs/1/code</code></td><td><code>reversal/void 8 (Purchase reversal) at step 2 follows step 1 7 (Merchandise return)</code></td><td>reversal/void of a Purchase/Capture (0, 4 or 6) or a preauthorized completion</td><td>8</td><td>TC-021611 (step 2), TC-021612 (step 2), TC-021617 (step 2), TC-021618 (step 2), TC-021622 (step 2), TC-021623 (step 2), TC-021627 (step 2), TC-021628 (step 2)</td></tr></tbody></table>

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

**145 test cases · 190 test data files** (130 positive / 15 negative)<br>**DEV status of these test cases:** `pending_sme` 145 · `needs_client_input` 145 · `requires_review` 145<br>**Example:** **TC-021435**<br>**Test case IDs:** TC-021435, TC-021437..TC-021440, TC-021442..TC-021443, TC-021449..TC-021453, TC-021456..TC-021462, TC-021466, TC-021468..TC-021475, TC-021477..TC-021480, TC-021482..TC-021483, TC-021488..TC-021491, TC-021494..TC-021498, TC-021501..TC-021502, TC-021504..TC-021505, TC-021507..TC-021510, TC-021512..TC-021513, TC-021519..TC-021522, TC-021525..TC-021530, TC-021533..TC-021534, TC-021536..TC-021537, TC-021539..TC-021542, TC-021544..TC-021545, TC-021550..TC-021553, TC-021556..TC-021561, TC-021564..TC-021565, TC-021567..TC-021575, TC-021577, TC-021579..TC-021596, TC-021598..TC-021613, TC-021615..TC-021630<br>

<details><summary>All 145 test cases (ID - name)</summary>

• **TC-021435** (BR79_TS1_TC1) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)<br>• TC-021437 (BR79_TS1_TC2) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved<br>• TC-021438 (BR79_TS1_TC3) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved<br>• TC-021439 (BR79_TS1_TC4) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-021440 (BR79_TS1_TC5) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Customer Name → approved<br>• TC-021442 (BR79_TS1_TC6) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-021443 (BR79_TS1_TC7) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Cardholder Language → approved<br>• TC-021449 (BR79_TS1_TC8) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (US / Canada terminal with the table sent (not validated)) → approved (to confirm)<br>• TC-021450 (BR79_TS1_TC9) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm)<br>• TC-021451 (BR79_TS1_TC10) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved<br>• TC-021452 (BR79_TS1_TC11) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = online_pin → approved<br>• TC-021453 (BR79_TS1_TC12) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fleet Data Segment sent → approved (to confirm)<br>• TC-021456 (BR79_TS1_TC13) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 with the table sent) → approved<br>• TC-021457 (BR79_TS1_TC14) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 without the table) → declined (to confirm)<br>• TC-021458 (BR79_TS1_TC15) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-021459 (BR79_TS1_TC16) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-021460 (BR79_TS1_TC17) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-021461 (BR79_TS1_TC18) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-021462 (BR79_TS1_TC19) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-021466 (BR79_TS1_TC20) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-021468 (BR79_TS1_TC21) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-021469 (BR79_TS1_TC22) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-021470 (BR79_TS1_TC23) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-021471 (BR79_TS1_TC24) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Time-out Reversal (support to confirm) → outcome awaits SME<br>• TC-021472 (BR79_TS1_TC25) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → outcome awaits SME<br>• TC-021473 (BR79_TS1_TC26) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Balance Inquiry (support to confirm) → outcome awaits SME<br>• TC-021474 (BR79_TS1_TC27) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME<br>• TC-021475 (BR79_TS2_TC1) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-021477 (BR79_TS2_TC2) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-021478 (BR79_TS2_TC3) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-021479 (BR79_TS2_TC4) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-021480 (BR79_TS2_TC5) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-021482 (BR79_TS2_TC6) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-021483 (BR79_TS2_TC7) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-021488 (BR79_TS2_TC8) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-021489 (BR79_TS2_TC9) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-021490 (BR79_TS2_TC10) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-021491 (BR79_TS2_TC11) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fleet Data Segment sent → approved (to confirm) (support to confirm)<br>• TC-021494 (BR79_TS2_TC12) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-021495 (BR79_TS2_TC13) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-021496 (BR79_TS2_TC14) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-021497 (BR79_TS2_TC15) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021498 (BR79_TS2_TC16) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021501 (BR79_TS2_TC17) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-021502 (BR79_TS2_TC18) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-021504 (BR79_TS2_TC19) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-021505 (BR79_TS3_TC1) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-021507 (BR79_TS3_TC2) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-021508 (BR79_TS3_TC3) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-021509 (BR79_TS3_TC4) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-021510 (BR79_TS3_TC5) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-021512 (BR79_TS3_TC6) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-021513 (BR79_TS3_TC7) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-021519 (BR79_TS3_TC8) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-021520 (BR79_TS3_TC9) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-021521 (BR79_TS3_TC10) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-021522 (BR79_TS3_TC11) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Fleet Data Segment sent → approved (to confirm) (support to confirm)<br>• TC-021525 (BR79_TS3_TC12) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with track = 1 → approved (support to confirm)<br>• TC-021526 (BR79_TS3_TC13) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-021527 (BR79_TS3_TC14) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-021528 (BR79_TS3_TC15) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-021529 (BR79_TS3_TC16) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021530 (BR79_TS3_TC17) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021533 (BR79_TS3_TC18) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-021534 (BR79_TS3_TC19) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-021536 (BR79_TS3_TC20) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-021537 (BR79_TS4_TC1) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-021539 (BR79_TS4_TC2) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-021540 (BR79_TS4_TC3) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-021541 (BR79_TS4_TC4) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-021542 (BR79_TS4_TC5) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-021544 (BR79_TS4_TC6) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-021545 (BR79_TS4_TC7) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-021550 (BR79_TS4_TC8) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-021551 (BR79_TS4_TC9) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-021552 (BR79_TS4_TC10) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-021553 (BR79_TS4_TC11) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fleet Data Segment sent → approved (to confirm) (support to confirm)<br>• TC-021556 (BR79_TS4_TC12) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)<br>• TC-021557 (BR79_TS4_TC13) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-021558 (BR79_TS4_TC14) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-021559 (BR79_TS4_TC15) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-021560 (BR79_TS4_TC16) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021561 (BR79_TS4_TC17) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021564 (BR79_TS4_TC18) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-021565 (BR79_TS4_TC19) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-021567 (BR79_TS4_TC20) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-021568 (BR79_TS5_TC1) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm)<br>• TC-021569 (BR79_TS5_TC2) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only with Fleet Data Segment sent → approved (to confirm)<br>• TC-021570 (BR79_TS5_TC3) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved<br>• TC-021571 (BR79_TS5_TC4) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-021572 (BR79_TS5_TC5) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm)<br>• TC-021573 (BR79_TS5_TC6) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm)<br>• TC-021574 (BR79_TS5_TC7) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-021575 (BR79_TS5_TC8) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-021577 (BR79_TS5_TC9) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-021579 (BR79_TS6_TC2) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) (support to confirm)<br>• TC-021580 (BR79_TS6_TC3) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Fleet Data Segment sent → approved (to confirm) (support to confirm)<br>• TC-021581 (BR79_TS6_TC4) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-021582 (BR79_TS6_TC5) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-021583 (BR79_TS6_TC6) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-021584 (BR79_TS6_TC7) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-021585 (BR79_TS6_TC8) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021586 (BR79_TS6_TC9) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021587 (BR79_TS6_TC10) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-021588 (BR79_TS6_TC11) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-021589 (BR79_TS7_TC1) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Authorization Only → approved (to confirm) (support to confirm)<br>• TC-021590 (BR79_TS7_TC2) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Authorization Only with Fleet Data Segment sent → approved (to confirm) (support to confirm)<br>• TC-021591 (BR79_TS7_TC3) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-021592 (BR79_TS7_TC4) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-021593 (BR79_TS7_TC5) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-021594 (BR79_TS7_TC6) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-021595 (BR79_TS7_TC7) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021596 (BR79_TS7_TC8) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021598 (BR79_TS7_TC9) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-021599 (BR79_TS7_TC10) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-021600 (BR79_TS8_TC1) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (to confirm) (support to confirm)<br>• TC-021601 (BR79_TS8_TC2) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Fleet Data Segment sent → approved (to confirm) (support to confirm)<br>• TC-021602 (BR79_TS8_TC3) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-021603 (BR79_TS8_TC4) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-021604 (BR79_TS8_TC5) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-021605 (BR79_TS8_TC6) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-021606 (BR79_TS8_TC7) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021607 (BR79_TS8_TC8) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021608 (BR79_TS8_TC9) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-021609 (BR79_TS8_TC10) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-021610 (BR79_TS9_TC3) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm)<br>• TC-021611 (BR79_TS9_TC4) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved<br>• TC-021612 (BR79_TS9_TC5) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved<br>• TC-021613 (BR79_TS9_TC6) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-021615 (BR79_TS9_TC7) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return (not supported for this card) → declined (to confirm)<br>• TC-021616 (BR79_TS10_TC1) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-021617 (BR79_TS10_TC2) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved (support to confirm)<br>• TC-021618 (BR79_TS10_TC3) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved (support to confirm)<br>• TC-021619 (BR79_TS10_TC4) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021620 (BR79_TS10_TC5) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-021621 (BR79_TS11_TC1) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-021622 (BR79_TS11_TC2) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved (support to confirm)<br>• TC-021623 (BR79_TS11_TC3) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved (support to confirm)<br>• TC-021624 (BR79_TS11_TC4) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021625 (BR79_TS11_TC5) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-021626 (BR79_TS12_TC1) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-021627 (BR79_TS12_TC2) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved (support to confirm)<br>• TC-021628 (BR79_TS12_TC3) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved (support to confirm)<br>• TC-021629 (BR79_TS12_TC4) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021630 (BR79_TS12_TC5) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 102 Product Code data)<br>`D-PRD-009` · Medium

</td>
<td align="left" valign="top">

**Without discount, coupon or other negative product codes, the Product Amounts of the fuel product codes add up to the Fuel Purchase Amount in the Standard Message Data Segment.**<br><br>**Why this is a defect:** ATL105 2026-5 defines Fuel Purchase Amount as the total dollar amount of all fuel sold in the transaction and derives it from the sum of fuel products in Product Amount; Appendix F identifies the fuel codes.<br><br>**Effect:** The two segments disagree about how much fuel was sold, so fuel and nonfuel processing cannot be verified and the product data does not describe the transaction.<br><br>**Fix:** Make the product lines mirror the Standard Message amounts (fuel codes for the fuel amount, other codes for the other amounts) or correct the Fuel Purchase Amount.<br><br>**Review:** ❌ confirmed - The fuel product line carries the whole sale while Segment 100 Fuel Purchase Amount is a token value (Element 41, p.385).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.385 (13-45)**, 13.2 Element 41 Fuel Purchase Amount: "Identifies the total dollar amount of all fuel sold for this transaction." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=385>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.385 (13-45)**, 13.2 Element 41 Fuel Purchase Amount: "For a transaction involving only a fuel purchase and discounts and/or coupons, this amount is the net amount derived by subtracting the discount and/or coupon amount from the sum of fuel products in Product Amount (No. 76)." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=385>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.523 (F-1)**, Appendix F. Valid Payment Systems Product Codes: "Motor fuel codes (Code Nos. 001-099) Automotive product/service codes (Code Nos. 100-149) Aviation fuel codes (Code Nos. 150-174) Aviation product/service codes (Code Nos. 175-224) Marine fuel codes (Code Nos. 225-249) Marine product/service codes (Code Nos. 250-299) Other fuel codes (Code Nos. 300-399)" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=523>)

</td>
<td align="left" valign="top">

**Worked example - TC-021435** (BR79_TS1_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-021435.json](<../../../Full-run-11_Dec/gascard_fleet/test_data/TD-TC-021435.json>))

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
        "CardType": "081"
      },
      "AccountNumber": "744777852585840966743015",
      "CardDiscretionaryBlockData": "202550909906943097093555455722462308430826010851713",
      "EncryptedPINBlockData": "58972D2DC3A76F5509BDD91CD9BBEB1B6DE5",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "214351",
      "ApprovalNumber": "5ALIKR",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "2746066389",
      "JobNumber": "4894326739",
      "DriverIdentificationNumber": "7293101019",
      "FleetEmployeeNumber": "3360233309",
      "License": "9067427669",
      "JobID": "920575396935",
      "Department": "705066419212",
      "CustomerData": "977901389999",
      "UserID": "133597921188",
      "VehicleID": "89686384",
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

**What is wrong:** Step 1 **Product Code Data Segment → ProductAmount**<br>• **Actual** = `1503` ❌<br>• **Expected** = 1 ✅<br>• **Note**: fuel product codes 001 total 1503; Segment 100 Fuel Purchase Amount 1; Segment 100 total 1503<br><br>**Check by hand:** [TD-TC-021435.json](<../../../Full-run-11_Dec/gascard_fleet/test_data/TD-TC-021435.json>) → `/Financial Transaction Request/Product Code Data Segment/ProductAmount` → [PDF p.385](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=385>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 190 occurrences of D-PRD-009 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Product Code Data Segment/ProductAmount</code></td><td><code>1503</code></td><td>1</td><td>182</td><td>TC-021435, TC-021437, TC-021438, TC-021439, TC-021440, TC-021442, TC-021443, TC-021449, TC-021450, TC-021451, TC-021452, TC-021453, TC-021456, TC-021457, TC-021458, TC-021458 (step 2), TC-021459, TC-021460, TC-021461, TC-021461 (step 2), TC-021462, TC-021466, TC-021468, TC-021469, TC-021470, TC-021471, TC-021472, TC-021473, TC-021474, TC-021475, TC-021477, TC-021478, TC-021479, TC-021480, TC-021482, TC-021483, TC-021488, TC-021489, TC-021490, TC-021491, TC-021494, TC-021494 (step 2), TC-021495, TC-021496, TC-021497, TC-021497 (step 2), TC-021498, TC-021501, TC-021502, TC-021504, TC-021505, TC-021507, TC-021508, TC-021509, TC-021510, TC-021512, TC-021513, TC-021519, TC-021520, TC-021521, TC-021522, TC-021525, TC-021526, TC-021526 (step 2), TC-021527, TC-021528, TC-021529, TC-021529 (step 2), TC-021530, TC-021533, TC-021534, TC-021536, TC-021537, TC-021539, TC-021540, TC-021541, TC-021542, TC-021544, TC-021545, TC-021550, TC-021551, TC-021552, TC-021553, TC-021556, TC-021557, TC-021557 (step 2), TC-021558, TC-021559, TC-021560, TC-021560 (step 2), TC-021561, TC-021564, TC-021565, TC-021567, TC-021568, TC-021569, TC-021570, TC-021570 (step 2), TC-021571, TC-021571 (step 2), TC-021571 (step 3), TC-021572, TC-021573, TC-021574, TC-021574 (step 2), TC-021575, TC-021577, TC-021577 (step 2), TC-021579, TC-021580, TC-021581, TC-021581 (step 2), TC-021582, TC-021582 (step 2), TC-021582 (step 3), TC-021583, TC-021584, TC-021585, TC-021585 (step 2), TC-021586, TC-021587, TC-021587 (step 2), TC-021588, TC-021589, TC-021590, TC-021591, TC-021591 (step 2), TC-021592, TC-021592 (step 2), TC-021592 (step 3), TC-021593, TC-021594, TC-021595, TC-021595 (step 2), TC-021596, TC-021598, TC-021598 (step 2), TC-021599, TC-021600, TC-021601, TC-021602, TC-021602 (step 2), TC-021603, TC-021603 (step 2), TC-021603 (step 3), TC-021604, TC-021605, TC-021606, TC-021606 (step 2), TC-021607, TC-021608, TC-021608 (step 2), TC-021609, TC-021610, TC-021611, TC-021611 (step 2), TC-021612, TC-021612 (step 2), TC-021613, TC-021615, TC-021615 (step 2), TC-021616, TC-021617, TC-021617 (step 2), TC-021618, TC-021618 (step 2), TC-021619, TC-021620, TC-021621, TC-021622, TC-021622 (step 2), TC-021623, TC-021623 (step 2), TC-021624, TC-021625, TC-021626, TC-021627, TC-021627 (step 2), TC-021628, TC-021628 (step 2), TC-021629, TC-021630</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Product Code Data Segment/ProductAmount</code></td><td><code>1803</code></td><td>1</td><td>4</td><td>TC-021572 (step 2), TC-021583 (step 2), TC-021593 (step 2), TC-021604 (step 2)</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Product Code Data Segment/ProductAmount</code></td><td><code>753</code></td><td>1</td><td>4</td><td>TC-021573 (step 2), TC-021584 (step 2), TC-021594 (step 2), TC-021605 (step 2)</td></tr></tbody></table>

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

**76 test cases · 89 test data files** (65 positive / 11 negative)<br>**DEV status of these test cases:** `pending_sme` 76 · `needs_client_input` 76 · `requires_review` 76<br>**Example:** **TC-021568**<br>**Test case IDs:** TC-021458..TC-021459, TC-021461, TC-021469..TC-021470, TC-021472..TC-021474, TC-021494..TC-021495, TC-021497, TC-021526..TC-021527, TC-021529, TC-021557..TC-021558, TC-021560, TC-021568..TC-021575, TC-021577, TC-021579..TC-021596, TC-021598..TC-021613, TC-021615..TC-021630<br>

<details><summary>All 76 test cases (ID - name)</summary>

• TC-021458 (BR79_TS1_TC15) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-021459 (BR79_TS1_TC16) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-021461 (BR79_TS1_TC18) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-021469 (BR79_TS1_TC22) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-021470 (BR79_TS1_TC23) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-021472 (BR79_TS1_TC25) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → outcome awaits SME<br>• TC-021473 (BR79_TS1_TC26) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Balance Inquiry (support to confirm) → outcome awaits SME<br>• TC-021474 (BR79_TS1_TC27) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME<br>• TC-021494 (BR79_TS2_TC12) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-021495 (BR79_TS2_TC13) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-021497 (BR79_TS2_TC15) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021526 (BR79_TS3_TC13) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-021527 (BR79_TS3_TC14) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-021529 (BR79_TS3_TC16) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021557 (BR79_TS4_TC13) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-021558 (BR79_TS4_TC14) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-021560 (BR79_TS4_TC16) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• **TC-021568** (BR79_TS5_TC1) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm)<br>• TC-021569 (BR79_TS5_TC2) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only with Fleet Data Segment sent → approved (to confirm)<br>• TC-021570 (BR79_TS5_TC3) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved<br>• TC-021571 (BR79_TS5_TC4) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-021572 (BR79_TS5_TC5) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm)<br>• TC-021573 (BR79_TS5_TC6) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm)<br>• TC-021574 (BR79_TS5_TC7) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-021575 (BR79_TS5_TC8) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-021577 (BR79_TS5_TC9) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-021579 (BR79_TS6_TC2) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) (support to confirm)<br>• TC-021580 (BR79_TS6_TC3) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Fleet Data Segment sent → approved (to confirm) (support to confirm)<br>• TC-021581 (BR79_TS6_TC4) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-021582 (BR79_TS6_TC5) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-021583 (BR79_TS6_TC6) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-021584 (BR79_TS6_TC7) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-021585 (BR79_TS6_TC8) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021586 (BR79_TS6_TC9) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021587 (BR79_TS6_TC10) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-021588 (BR79_TS6_TC11) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-021589 (BR79_TS7_TC1) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Authorization Only → approved (to confirm) (support to confirm)<br>• TC-021590 (BR79_TS7_TC2) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Authorization Only with Fleet Data Segment sent → approved (to confirm) (support to confirm)<br>• TC-021591 (BR79_TS7_TC3) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-021592 (BR79_TS7_TC4) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-021593 (BR79_TS7_TC5) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-021594 (BR79_TS7_TC6) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-021595 (BR79_TS7_TC7) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021596 (BR79_TS7_TC8) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021598 (BR79_TS7_TC9) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-021599 (BR79_TS7_TC10) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-021600 (BR79_TS8_TC1) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (to confirm) (support to confirm)<br>• TC-021601 (BR79_TS8_TC2) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Fleet Data Segment sent → approved (to confirm) (support to confirm)<br>• TC-021602 (BR79_TS8_TC3) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-021603 (BR79_TS8_TC4) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-021604 (BR79_TS8_TC5) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-021605 (BR79_TS8_TC6) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-021606 (BR79_TS8_TC7) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021607 (BR79_TS8_TC8) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021608 (BR79_TS8_TC9) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-021609 (BR79_TS8_TC10) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-021610 (BR79_TS9_TC3) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm)<br>• TC-021611 (BR79_TS9_TC4) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved<br>• TC-021612 (BR79_TS9_TC5) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved<br>• TC-021613 (BR79_TS9_TC6) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-021615 (BR79_TS9_TC7) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return (not supported for this card) → declined (to confirm)<br>• TC-021616 (BR79_TS10_TC1) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-021617 (BR79_TS10_TC2) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved (support to confirm)<br>• TC-021618 (BR79_TS10_TC3) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved (support to confirm)<br>• TC-021619 (BR79_TS10_TC4) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021620 (BR79_TS10_TC5) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-021621 (BR79_TS11_TC1) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-021622 (BR79_TS11_TC2) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved (support to confirm)<br>• TC-021623 (BR79_TS11_TC3) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved (support to confirm)<br>• TC-021624 (BR79_TS11_TC4) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021625 (BR79_TS11_TC5) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-021626 (BR79_TS12_TC1) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-021627 (BR79_TS12_TC2) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved (support to confirm)<br>• TC-021628 (BR79_TS12_TC3) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved (support to confirm)<br>• TC-021629 (BR79_TS12_TC4) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021630 (BR79_TS12_TC5) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Follow-on / lifecycle step)<br>`D-LIF-015` · Medium

</td>
<td align="left" valign="top">

**Local Date and Local Time is sent only on POS and customer-activated Capture transactions and on time-out reversals (and debit cancellations); it must be empty on authorizations, returns, reversals, cancellations, inquiries and similar requests.**<br><br>**Why this is a defect:** ATL105 2026-5 Element 49 says the local date and local time is only sent in a POS and CAT Capture transaction, and that merchants should also send it for Debit Cancellation and Time-out Reversal transactions.<br><br>**Effect:** The request carries a preauthorization date and time that does not apply to its transaction type.<br><br>**Fix:** Leave Local Date and Local Time empty on this step.<br><br>**Review:** ❌ confirmed - Local Date and Local Time is sent on a transaction that is not a POS/CAT capture, time-out reversal or debit cancellation (Element 49, p.388); no program section of 2026-5 adds other uses.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.388 (13-48)**, 13.2 Element 49 Local Date and Local Time: "The local date and local time is only sent in a POS and CAT Capture transaction. Merchant should also send terminal local date and time for Debit Cancellation and Time out Reversal transactions." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=388>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.388 (13-48)**, 13.2 Element 49 Local Date and Local Time: "Identifies the local date (MMDDYY) and local time (HHMM) of a preauthorized transaction." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=388>)

</td>
<td align="left" valign="top">

**Worked example - TC-021568** (BR79_TS5_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm)*<br>**Test case design:** AUTH_ONLY / MAGSTRIPE; step 1 auth_only (Transaction Type 3, entry mode 90) → Financial Transaction Request<br>**Step 1 - auth_only - Financial Transaction Request** ([TD-TC-021568.json](<../../../Full-run-11_Dec/gascard_fleet/test_data/TD-TC-021568.json>))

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
        "CardType": "081"
      },
      "AccountNumber": "379180229998561816574316",
      "CardDiscretionaryBlockData": "461800562633111554699089542546180153377281784688610",
      "EncryptedPINBlockData": "8E19C58444B0CE55A72C712212EED251F4F0",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "215681",
      "ApprovalNumber": "30GEQH",
      "LocalDateandLocalTime": "0615251430",  // ❌ ACTUAL "0615251430" → ✅ EXPECTED: empty: Local Date and Local Time is sent only in POS/CAT Capture transactions and time-out reversals  [D-LIF-015]
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "1897837100",
      "JobNumber": "3167595590",
      "DriverIdentificationNumber": "8994568679",
      "FleetEmployeeNumber": "9719751810",
      "License": "6957181092",
      "JobID": "940938365937",
      "Department": "374743936723",
      "CustomerData": "418498835533",
      "UserID": "545649594548",
      "VehicleID": "70535681",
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

**What is wrong:** Step 1 **Standard Message Data Segment → LocalDateandLocalTime**<br>• **Actual** = `0615251430` ❌<br>• **Expected** = empty: Local Date and Local Time is sent only in POS/CAT Capture transactions and time-out reversals ✅<br>• **Note**: new transaction at step 1 (3 (POS Authorization Only))<br><br>**Check by hand:** [TD-TC-021568.json](<../../../Full-run-11_Dec/gascard_fleet/test_data/TD-TC-021568.json>) → `/Financial Transaction Request/Standard Message Data Segment/LocalDateandLocalTime` → [PDF p.388](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=388>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 89 occurrences of D-LIF-015 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/LocalDateandLocalTime</code></td><td><code>0615251430</code></td><td>empty: Local Date and Local Time is sent only in POS/CAT Capture transactions and time-out reversals</td><td>89</td><td>TC-021458 (step 2), TC-021459 (step 2), TC-021461 (step 2), TC-021469, TC-021470, TC-021472, TC-021473, TC-021474, TC-021494 (step 2), TC-021495 (step 2), TC-021497 (step 2), TC-021526 (step 2), TC-021527 (step 2), TC-021529 (step 2), TC-021557 (step 2), TC-021558 (step 2), TC-021560 (step 2), TC-021568, TC-021569, TC-021570, TC-021571, TC-021571 (step 3), TC-021572, TC-021573, TC-021574, TC-021575, TC-021577, TC-021579, TC-021580, TC-021581, TC-021582, TC-021582 (step 3), TC-021583, TC-021584, TC-021585, TC-021586, TC-021587, TC-021588, TC-021589, TC-021590, TC-021591, TC-021592, TC-021592 (step 3), TC-021593, TC-021594, TC-021595, TC-021596, TC-021598, TC-021599, TC-021600, TC-021601, TC-021602, TC-021603, TC-021603 (step 3), TC-021604, TC-021605, TC-021606, TC-021607, TC-021608, TC-021609, TC-021610, TC-021611, TC-021611 (step 2), TC-021612, TC-021612 (step 2), TC-021613, TC-021615, TC-021615 (step 2), TC-021616, TC-021617, TC-021617 (step 2), TC-021618, TC-021618 (step 2), TC-021619, TC-021620, TC-021621, TC-021622, TC-021622 (step 2), TC-021623, TC-021623 (step 2), TC-021624, TC-021625, TC-021626, TC-021627, TC-021627 (step 2), TC-021628, TC-021628 (step 2), TC-021629, TC-021630</td></tr></tbody></table>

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

**4 test cases · 4 test data files** (4 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 4 · `needs_client_input` 4 · `requires_review` 4<br>**Example:** **TC-021442**<br>**Test case IDs:** TC-021442, TC-021482, TC-021512, TC-021544<br>

<details><summary>All 4 test cases (ID - name)</summary>

• **TC-021442** (BR79_TS1_TC6) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-021482 (BR79_TS2_TC6) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-021512 (BR79_TS3_TC6) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-021544 (BR79_TS4_TC6) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-034` · Medium

</td>
<td align="left" valign="top">

**Table 039 data must be 8 digits forming a real calendar date in DDMMCCYY order.**<br><br>**Why this is a defect:** Appendix I defines Fraud Enhanced Data as an 8-byte field holding the last registered user profile change date and states that it must be in DDMMCCYY format.<br><br>**Effect:** A value that is not a valid date cannot be used for fraud scoring, so the network may reject the field.<br><br>**Fix:** Send a real date in DDMMCCYY form (for example 15012025) and keep Variable Information Length 008.<br><br>**Review:** ❌ confirmed - Table 039 value is not a valid DDMMCCYY date (p.583).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.582 (I-33)**, Appendix I Variable Information Data Layouts - Fraud Enhanced Data (Table 039): "Fixed length of 8 bytes." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=582>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.583 (I-34)**, Appendix I Variable Information Data Layouts - Fraud Enhanced Data (Table 039): "Last registered user profile change date. It must be in DDMMCCYY format." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=583>)

</td>
<td align="left" valign="top">

**Worked example - TC-021442** (BR79_TS1_TC6) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-021442.json](<../../../Full-run-11_Dec/gascard_fleet/test_data/TD-TC-021442.json>))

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
        "CardType": "081"
      },
      "AccountNumber": "744777852585840966743015",
      "CardDiscretionaryBlockData": "202550909906943097093555455722462308430826010851713",
      "EncryptedPINBlockData": "58972D2DC3A76F5509BDD91CD9BBEB1B6DE5",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "214421",
      "ApprovalNumber": "5ALIKR",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "2746066389",
      "JobNumber": "4894326739",
      "DriverIdentificationNumber": "7293101019",
      "FleetEmployeeNumber": "3360233309",
      "License": "9067427669",
      "JobID": "920575396935",
      "Department": "705066419212",
      "CustomerData": "977901389999",
      "UserID": "133597921188",
      "VehicleID": "89686384",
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
          "VariableInformation": "02636350"  // ❌ ACTUAL "02636350" → ✅ EXPECTED: valid DDMMCCYY date  [D-VI-034]
        }
      ]
    }
  }
}
```

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformation**<br>• **Actual** = `02636350` ❌<br>• **Expected** = valid DDMMCCYY date ✅<br>• **Note**: Table 039: '02636350' is not a valid DDMMCCYY date<br><br>**Check by hand:** [TD-TC-021442.json](<../../../Full-run-11_Dec/gascard_fleet/test_data/TD-TC-021442.json>) → `/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation` → [PDF p.582](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=582>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 4 occurrences of D-VI-034 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>02636350</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-021442</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>57271995</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-021512</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>60955666</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-021544</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>65420060</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-021482</td></tr></tbody></table>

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

**4 test cases · 4 test data files** (4 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 4 · `needs_client_input` 4 · `requires_review` 4<br>**Example:** **TC-021466**<br>**Test case IDs:** TC-021466, TC-021502, TC-021534, TC-021565<br>

<details><summary>All 4 test cases (ID - name)</summary>

• **TC-021466** (BR79_TS1_TC20) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-021502 (BR79_TS2_TC18) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-021534 (BR79_TS3_TC19) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-021565 (BR79_TS4_TC19) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-054` · Medium

</td>
<td align="left" valign="top">

**Table 029 carries the UUID the host returned for the original transaction; it is sent only on subsequent transactions of such an original.**<br><br>**Why this is a defect:** 2026-5 allows Table 029 if, and only if, the original received a UUID, which the host returns only when the merchant sent Table 028 = Y.<br><br>**Effect:** The request quotes a UUID the host never issued (the same value in every BR), so the host cannot match it.<br><br>**Fix:** Remove Table 029 from initial requests; on a follow-up, send it only as a runtime link to the UUID returned for an original that sent Table 028 = Y.<br><br>**Review:** ❌ confirmed - Table 029 carries one constant UUID on initial transactions although p.567 allows it only on subsequent transactions whose original received a UUID (requested with Table 028 = Y).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.567 (I-18)**, Appendix I Universal Unique Identifier (Table 029): "This table must be sent on subsequent transactions if, and only if, the original transaction received a UUID in Segment 112, Table 027." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=567>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.567 (I-18)**, Appendix I Use Unique ID (Table 028): "The Universal Unique Identifier is returned in the response if a merchant sends the Use Unique Identifier with value ‘Y’." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=567>)

</td>
<td align="left" valign="top">

**Worked example - TC-021466** (BR79_TS1_TC20) · Positive · response_check<br>**Name:** *BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-021466.json](<../../../Full-run-11_Dec/gascard_fleet/test_data/TD-TC-021466.json>))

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
        "CardType": "081"
      },
      "AccountNumber": "744777852585840966743015",
      "CardDiscretionaryBlockData": "202550909906943097093555455722462308430826010851713",
      "EncryptedPINBlockData": "58972D2DC3A76F5509BDD91CD9BBEB1B6DE5",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "214661",
      "ApprovalNumber": "5ALIKR",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "2746066389",
      "JobNumber": "4894326739",
      "DriverIdentificationNumber": "7293101019",
      "FleetEmployeeNumber": "3360233309",
      "License": "9067427669",
      "JobID": "920575396935",
      "Department": "705066419212",
      "CustomerData": "977901389999",
      "UserID": "133597921188",
      "VehicleID": "89686384",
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

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformation**<br>• **Actual** = `51TRQLSPF7KFX8TM9RTT5WJ2XSMRIT3ASMKCRB0OG` ❌<br>• **Expected** = no Table 029 - only on a subsequent transaction whose original received a UUID (requested with Table 028 = Y) ✅<br>• **Note**: step 1: no earlier step requested a UUID with Table 028<br><br>**Check by hand:** [TD-TC-021466.json](<../../../Full-run-11_Dec/gascard_fleet/test_data/TD-TC-021466.json>) → `/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation` → [PDF p.567](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=567>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 4 occurrences of D-VI-054 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>51TRQLSPF7KFX8TM9RTT5WJ2XSMRIT3ASMKCRB0OG</code></td><td>no Table 029 - only on a subsequent transaction whose original received a UUID (requested with Table 028 = Y)</td><td>4</td><td>TC-021466, TC-021502, TC-021534, TC-021565</td></tr></tbody></table>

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

**4 test cases · 4 test data files** (4 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 4 · `needs_client_input` 4 · `requires_review` 4<br>**Example:** **TC-021438**<br>**Test case IDs:** TC-021438, TC-021478, TC-021508, TC-021540<br>

<details><summary>All 4 test cases (ID - name)</summary>

• **TC-021438** (BR79_TS1_TC3) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved<br>• TC-021478 (BR79_TS2_TC3) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-021508 (BR79_TS3_TC3) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-021540 (BR79_TS4_TC3) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-057` · Medium

</td>
<td align="left" valign="top">

**When Table 009 is sent, it states the same partial approval support as Element 121 of Segment 100.**<br><br>**Why this is a defect:** 2026-5 gives Table 009 and Element 121 the same meaning (whether the merchant supports partial approvals); the request says both 0 (not supported) and 1 (supported).<br><br>**Effect:** The host receives contradictory merchant capabilities, so the partial approval outcome of the test is unpredictable.<br><br>**Fix:** Send the same value in Table 009 and Element 121, or omit Table 009.<br><br>**Review:** ❌ confirmed - Table 009 says 0 (not supported) while Element 121 says 1 (supported) in the same request; both state the merchant's partial approval support (p.557, p.440).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.557 (I-8)**, Appendix I Partial Approval Indicator (Table 009): "Indicates whether or not a merchant supports credit/debit/fleet Partial Approvals." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=557>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.440 (13-100)**, 13.2 Element 121 Partial Approval Indicator: "Indicates whether or not a merchant supports credit/debit/fleet Partial Approvals." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=440>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.440 (13-100)**, 13.2 Element 121 Partial Approval Indicator: "Required on all transactions." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=440>)

</td>
<td align="left" valign="top">

**Worked example - TC-021438** (BR79_TS1_TC3) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-021438.json](<../../../Full-run-11_Dec/gascard_fleet/test_data/TD-TC-021438.json>))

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
        "CardType": "081"
      },
      "AccountNumber": "744777852585840966743015",
      "CardDiscretionaryBlockData": "202550909906943097093555455722462308430826010851713",
      "EncryptedPINBlockData": "58972D2DC3A76F5509BDD91CD9BBEB1B6DE5",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "214381",
      "ApprovalNumber": "5ALIKR",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "2746066389",
      "JobNumber": "4894326739",
      "DriverIdentificationNumber": "7293101019",
      "FleetEmployeeNumber": "3360233309",
      "License": "9067427669",
      "JobID": "920575396935",
      "Department": "705066419212",
      "CustomerData": "977901389999",
      "UserID": "133597921188",
      "VehicleID": "89686384",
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

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformation**<br>• **Actual** = `0` ❌<br>• **Expected** = 1 - the value of Element 121 in Segment 100 ✅<br>• **Corrected value** = `1`<br>• **Note**: Table 009 = 0, Element 121 = 1<br><br>**Check by hand:** [TD-TC-021438.json](<../../../Full-run-11_Dec/gascard_fleet/test_data/TD-TC-021438.json>) → `/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation` → [PDF p.557](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=557>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 4 occurrences of D-VI-057 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>0</code></td><td>1 - the value of Element 121 in Segment 100</td><td>4</td><td>TC-021438, TC-021478, TC-021508, TC-021540</td></tr></tbody></table>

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

**1 test cases · 1 test data files** (1 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 1 · `needs_client_input` 1 · `requires_review` 1<br>**Example:** **TC-021556**<br>**Test case IDs:** TC-021556<br>

<details><summary>All 1 test cases (ID - name)</summary>

• **TC-021556** (BR79_TS4_TC12) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field presence)<br>`D-PRS-006` · Medium

</td>
<td align="left" valign="top">

**Token PAN Suffix is supplied by the issuer/authorizer and returned in the response; a request leaves it empty.**<br><br>**Why this is a defect:** 2026-5 states that the Token PAN suffix is returned in the response if supplied by the authorizer, and only for Visa/MasterCard and Interlink/Maestro tokenized transactions.<br><br>**Effect:** The request carries an invented PAN suffix, so the test does not reflect a real device message and the receipt check is meaningless.<br><br>**Fix:** Leave Token PAN Suffix empty in the request (keep its Field Separator).<br><br>**Review:** ❌ confirmed - Token PAN Suffix is filled in requests although p.267 and p.483 state that the authorizer returns it in the response.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.267 (12-50)**, 12.19 NFC Payment Tokenization Data Segment: "The Token PAN suffix is returned in the response, if supplied by the authorizer." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.483 (13-143)**, 13.2 Element 197 Token PAN Suffix: "This Data Element is returned only for Visa/MasterCard, and Interlink/Maestro tokenized transactions" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=483>)

</td>
<td align="left" valign="top">

**Worked example - TC-021556** (BR79_TS4_TC12) · Positive · decision_table<br>**Name:** *BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)*<br>**Test case design:** PURCHASE / CONTACTLESS_MOBILE; step 1 purchase (Transaction Type 0, entry mode 82) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-021556.json](<../../../Full-run-11_Dec/gascard_fleet/test_data/TD-TC-021556.json>))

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
        "CardType": "081"
      },
      "AccountNumber": "205257506053308805459221",
      "CardDiscretionaryBlockData": "262684792701565502742486851591531402675540288603547",
      "EncryptedPINBlockData": "A27141B8DE0A13EB43881ED43DAC2C3BBF1A",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "215561",
      "ApprovalNumber": "4E1I4B",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "7536381836",
      "JobNumber": "7429204406",
      "DriverIdentificationNumber": "1854611660",
      "FleetEmployeeNumber": "0703089528",
      "License": "3938185779",
      "JobID": "303584972739",
      "Department": "264476031217",
      "CustomerData": "343236906548",
      "UserID": "150293720274",
      "VehicleID": "60830875",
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
      "TokenPANSuffix": "4615",  // ❌ ACTUAL "4615" → ✅ EXPECTED: (empty) - the authorizer returns the Token PAN Suffix in the response  [D-PRS-006]
      "CryptogramTokenData": "",
      "SafeKeyData": "",
      "SafeKeyResponse": "",
      "TAVVCryptogram": "",
      "TAVVResultCode": ""
    }
  }
}
```

**What is wrong:** Step 1 **NFC Payment Tokenization Data Segment → TokenPANSuffix**<br>• **Actual** = `4615` ❌<br>• **Expected** = (empty) - the authorizer returns the Token PAN Suffix in the response ✅<br>• **Note**: Element 197 populated in a request<br><br>**Check by hand:** [TD-TC-021556.json](<../../../Full-run-11_Dec/gascard_fleet/test_data/TD-TC-021556.json>) → `/Financial Transaction Request/NFC Payment Tokenization Data Segment/TokenPANSuffix` → [PDF p.267](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 1 occurrences of D-PRS-006 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/NFC Payment Tokenization Data Segment/TokenPANSuffix</code></td><td><code>4615</code></td><td>(empty) - the authorizer returns the Token PAN Suffix in the response</td><td>1</td><td>TC-021556</td></tr></tbody></table>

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

**1 test cases · 0 test data files** (0 positive / 1 negative)<br>**DEV status of these test cases:** `pending_sme` 1 · `needs_client_input` 1 · `requires_review` 1<br>**Example:** **TC-021615**<br>**Test case IDs:** TC-021615<br>

<details><summary>All 1 test cases (ID - name)</summary>

• **TC-021615** (BR79_TS9_TC7) - BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return (not supported for this card) → declined (to confirm)

</details>

</td>
<td align="left" valign="top">

**Test design defect**<br>(Test case design)<br>`D-DSN-002` · Low

</td>
<td align="left" valign="top">

**A step's declared message (request name or Appendix G transaction type name) must match the message and Transaction Type code sent for that step.**<br><br>**Why this is a defect:** 2026-5 Appendix G gives each Transaction Type code one name; a step labelled with another code's name misdescribes the request.<br><br>**Effect:** Readers and reports describe the step as a different transaction from the one sent.<br><br>**Fix:** Rename the step's message to the request name or the Appendix G name of the Transaction Type code actually sent.<br><br>**Review:** ❌ confirmed - The step label names a different transaction than the Transaction Type actually sent (Appendix G, pp.545-546).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.545 (G-1)**, Appendix G Valid Transaction Type Codes: "The Transaction Type code (one character) identifies the type of transaction being processed." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=545>)

</td>
<td align="left" valign="top">

**Worked example - TC-021615** (BR79_TS9_TC7) · Negative · single_rule_broken · negative class business_rule<br>**Name:** *BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return (not supported for this card) → declined (to confirm)*<br>**Test case design:** RETURN / MAGSTRIPE; step 1 return (Transaction Type 7, entry mode 90) → Financial Transaction Request; step 2 void_return (Transaction Type U, entry mode 90) → Financial Transaction Request<br>**Test case record (test_cases.jsonl → /tx_legs/1):**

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

<br>**Step 1 - return - Financial Transaction Request** ([TD-TC-021615.step1.return.json](<../../../Full-run-11_Dec/gascard_fleet/test_data/TD-TC-021615.step1.return.json>))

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
        "CardType": "081"
      },
      "AccountNumber": "697576034009032851842232",
      "CardDiscretionaryBlockData": "691225070934580866701359239781714872920795720992299",
      "EncryptedPINBlockData": "419DCD1AE6FF1EDBA18EDE7AC760087C3ED8",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "216151",
      "ApprovalNumber": "TK2R02",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "7343243401",
      "JobNumber": "5143440676",
      "DriverIdentificationNumber": "4450147464",
      "FleetEmployeeNumber": "4596644450",
      "License": "6175628594",
      "JobID": "794125097895",
      "Department": "815712216032",
      "CustomerData": "192897646779",
      "UserID": "449955632582",
      "VehicleID": "56550855",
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

<br>**Step 2 - void_return - Financial Transaction Request** ([TD-TC-021615.step2.void-return.json](<../../../Full-run-11_Dec/gascard_fleet/test_data/TD-TC-021615.step2.void-return.json>))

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
        "CardType": "081"
      },
      "AccountNumber": "697576034009032851842232",
      "CardDiscretionaryBlockData": "691225070934580866701359239781714872920795720992299",
      "EncryptedPINBlockData": "9BE66FE23E97ACE86B977CCC4728D1898C10",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "216151",
      "ApprovalNumber": "YBW3WQ",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "7497317660",
      "JobNumber": "2652703091",
      "DriverIdentificationNumber": "9865663575",
      "FleetEmployeeNumber": "3260012206",
      "License": "7153228152",
      "JobID": "402694902999",
      "Department": "014950851905",
      "CustomerData": "912715378147",
      "UserID": "521642953663",
      "VehicleID": "78534851",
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

**What is wrong:** `/tx_legs/1/message`<br>• **Actual** = `Purchase Reversal` ❌<br>• **Expected** = Void of a Merchandise Return ✅<br>• **Corrected value** = `Void of a Merchandise Return`<br>• **Note**: label names Appendix G code(s) 8 but the request sends U<br><br>**Check by hand:** [test_cases.jsonl](<../../../Full-run-11_Dec/gascard_fleet/test_cases/test_cases.jsonl>) → `/tx_legs/1/message` → [PDF p.545](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=545>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 1 occurrences of D-DSN-002 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/tx_legs/1/message</code></td><td><code>Purchase Reversal</code></td><td>Void of a Merchandise Return</td><td>1</td><td>TC-021615 (step 2)</td></tr></tbody></table>

</details>

---

## Not defects (recorded, not counted)

• 2 candidate(s) not reported: declared negative-test target (field)<br>• 8 candidate(s) not reported: stand-in or runtime-linked value judged on format only

Generated by atl105-request-validation 0.1.0 · rule book `EE63F5B207B0` · run `R20261213T011514Z` · 2026-12-13 01:15 UTC
